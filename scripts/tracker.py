# /// script
# requires-python = ">=3.11"
# dependencies = []
# ///
"""
tracker.py — MinidoracatModLangFor42 雙上游追蹤器（PZ B42 如一模組翻譯繁中版）

用途：排程（每日）偵測兩層上游變更，確有文本 diff 才開/更新 GitHub issue，跨 cron 保存去重狀態。
  layer-B（主力）：As1 包 3556540080 新 CN 樹（版本樹釘於 sources/snapshot.json）vs 本 repo sources/ → 有 diff 開「待同步」issue。
  layer-A（品保）：原始 mod 全語料 kind|相對路徑|鍵|英文值 hash vs baseline → 分類新增/刪除/修改，開「可能過時」issue。

設計要點：
  * 純標準函式庫（urllib / subprocess / hashlib）→ 供 `uv run scripts/tracker.py` 直接執行，CI 免裝依賴。
  * API client 免 key 為主（研究實證端點無 key 參數）；STEAM_API_KEY 為設定選項、非 429 解藥（附加而已）。
  * 交易順序：取數 → diff → 開/更 issue → 最後 commit 成功子集 state；--dry-run 保證零 issue 零 commit。
  * 核心邏輯（diff / issue 冪等 / git 重試）皆以可注入依賴實作，供內建 self-test 二十六情境 mock 驗證。

命令（uv run scripts/tracker.py <命令>）：
  as1-list       擷取 As1 網站模組清單 → sources/as1_modlist.json（參考快照），並把標「正常」與 split 已歸屬、
                 名冊還沒有的 wid 補登進 sources/mod_registry.json（只增不減；As1 改標或移除只列出供裁決）
                 API 形狀不符、條目壞形或「正常」少於下限一律中止，快照與名冊都不改寫
  gen-watchlist  由 sources/mods/*/metadata.json ∪ sources/mod_registry.json active 生成
                 tracker-state/watchlist.json（固定含 As1；名冊或 split 歸屬變動後重跑）
                 名冊缺檔或壞形即中止且不改寫 watchlist——缺檔當空集合放行會讓追蹤面靜默縮水
  run            預設：check → diff → issue → commit 全流程（--dry-run 只印計畫）
  check          僅打 API 查時間戳，寫 changed 清單 artifact（workflow check job；無寫權限）
  diff           讀 changed，下載+裁剪+抽取+diff，寫 diffs artifact（workflow download job；無 GitHub 權限）
  issue          讀 diffs，列 open issue 冪等開/更，commit 成功子集 state（workflow issue+state job）
  fetch-en       只存雜湊的模組（名冊 `en_hash_only`）：抓現行英文到本機忽略目錄，列出該補翻的鍵
  check-leak     提交或外送前查有沒有夾帶那個模組的英文原句（只印位置）
  self-test      內建二十六情境 mock 測試
"""
from __future__ import annotations

import argparse
import bisect
import hashlib
import html
import json
import os
import random
import re
import shutil
import subprocess
import sys
import tempfile
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Callable
from urllib.parse import urlencode

sys.path.insert(0, str(Path(__file__).resolve().parent))
from mod_registry import (  # noqa: E402
    AS1_MODLIST_URL,
    AS1_MOD_TYPES,
    HASH_ONLY,
    REGISTRY_JSON,
    as1_supported,
    hash_only_wids,
    load_mod_registry,
    parse_as1_api,
    write_mod_registry,
)

# ============================================================
# 路徑與常數配置
# ============================================================
PROJECT_ROOT = Path(__file__).resolve().parent.parent

TRACKER_STATE = PROJECT_ROOT / "tracker-state"
WATCHLIST_JSON = TRACKER_STATE / "watchlist.json"
TIMESTAMPS_JSON = TRACKER_STATE / "timestamps.json"
# 每 wid 一檔：`_meta.json`（schema_version／extractor_schema）＋ `<wid>.json`（該 mod state）。
# 單檔時代 50 MB＋、每次 backfill 都全檔重寫；拆檔後只有變動的 mod 進 diff，且避開 GitHub 單檔上限。
EN_CORPUS_HASHES_DIR = TRACKER_STATE / "en_corpus_hashes"
EN_CORPUS_META = "_meta.json"
EN_TEXT_DIR = PROJECT_ROOT / "sources" / "en"  # EN 全文落地（大同步翻譯對照；rid 與 hash 檔一致）
BACKFILL_PLANS_JSON = PROJECT_ROOT / ".omc" / "tmp" / "backfill_plans.json"
EN_PRIVATE_DIR = PROJECT_ROOT / ".omc" / "tmp" / "en_private"  # fetch-en 抓的英文，不進版控

SOURCES = PROJECT_ROOT / "sources"
ATTRIBUTION_INDEX_JSON = SOURCES / "attribution_index.json"
SNAPSHOT_JSON = SOURCES / "snapshot.json"  # As1 釘定版本樹（issue 內文用；勿在本檔寫死版本號）

# schema 版本（狀態格式演進時 bump；讀取時可據此遷移）
SCHEMA_VERSION = 1
# layer-A 抽取器 schema（media/scripts item/recipe 名為 basic 正則版，改抽取規則時 bump）
# =2：record identity 由 basename 改為相對路徑（同 basename 不同目錄不再互撞）
# =3：script 區塊改行首＋須接 "{" 判定（排除 craftRecipe 內文數量指令）；名稱允許空白全取
# =4：Translate 抽取新增 B41 .txt 格式（Key = "value" 行式）——約 30 個模組僅以 .txt 帶英文文本
# =5：script 抽取改掃「全部」media/scripts 目錄（先前只取第一個，多版本目錄 mod 會漏其一）、
#     relpath 改 mod_dir 相對（跨版本目錄同名檔不互撞）、item 區塊另抽 DisplayName 獨立
#     record（script_item_dn，捕捉上游顯示名漂移——先前 value=區塊 id，DisplayName 改動無感）
# =6：新增 Lua 文本抽取（lua_gettext / lua_literal）——Translate/scripts 之外的第三個文本來源。
#     mod 的玩家可見字串未必都走 Translate 檔：getText("KEY") 的鍵若我方未收＝遊戲顯示英文，
#     而直接寫死在 Lua 的字面英文連鍵都沒有，只能靠 sources/lua/ 覆寫。兩者原先完全不可見。
# =7：Lua 抽取由 regex 改為最小 lexical scan（跳註解／長字串、identifier 邊界、平衡括號）。
#     **擷取行為一變就必須 bump**——否則舊基準 schema 相符但語料 hash 不同，下一次 run
#     會對每個含 Lua 的 mod 開一張假「可能過時」issue（實測 110 張）。schema 不符則走
#     靜默重建，這正是該機制存在的理由。
#     schema 8（2026-08-12）：上游 Translate JSON 改用 `load_upstream_json` 容錯解析
#     結尾多餘逗號——先前整檔跳過，等於該檔的鍵對追蹤器與覆蓋率永久不存在。
#     schema 9（2026-08-19）：`script_item`／`script_item_dn` 的 key 由裸區塊名改為完整
#     fullType `Module.Item`（module 邊界見 `_module_spans`）。B42 查物品名走
#     Item.OnScriptsLoaded() → Translator.getItemNameFromFullType() → itemName.get(fullType)，
#     對應出貨鍵是 ItemName.json 的裸鍵 `Module.Item`；record 少了 module 就無法把「上游有
#     這個物品」對上「我方出貨了這個鍵」，coverage 因此完全看不到 script 物品顯示名缺口
#     （#221，粗篩下限 6,758 鍵／108 個 mod 隱形；#184 是玩家附截圖才發現的個案）。
#     拿 suffix 猜會把「別的 module 同名鍵已出貨」誤判為已覆蓋，違反「module 名不可猜」
#     硬規則，故只有把 module 記進 record 這一條精確路徑。
#     schema 10：停止把 MOD Lua 納入 layer-A。專案只維護 JSON 翻譯；Lua 寫死文字或
#     consumer 行為交由 issue 提交者向 MOD 作者回報。schema bump 讓既有 Lua records
#     靜默重建 baseline，不因大量 removed records 開「可能過時」issue。
#     schema 11（2026-12-06）：module 邊界改照引擎的 token 切法（`_module_spans`）。逐行版
#     認不出「標頭同一行 `{` 後還有內容」（`module Base { imports { Base }`、整個 module 壓成
#     一行）與「`module` 單獨一行、名字在下一行」，物品落 `?.`（5 個 wid、113 筆 item）。新舊
#     兩版在 9,753 個 workshop script 檔只差這 113 筆、已解出的 fullType 0 筆改變，故遷移是
#     離線把全庫 state 標成 11、只重抽輸出會變的 wid（tracker.md「改動前後必做」1）。
#     schema 12（2026-12-10）：新增 kind `script_key`——item 宣告裡由引擎拼成翻譯鍵查表的
#     參數（`_SCRIPT_KEY_PARAMS`：DisplayCategory、clothingExtraSubmenu、clothingItemExtraOption、
#     CustomContextMenu、Tooltip）。這些鍵上游常只寫在 script、`Translate/EN/*.json` 沒定義，
#     玩家看到鍵名（例 `IGUI_ItemCat_Bulldog`），先前 tracker 與 coverage 完全看不到。
#     record 是 `(script_key, relpath, 鍵, 同一個鍵)`、不進鏡像；只新增 kind、既有 record
#     逐筆不變，故遷移走 `build_layer_a_plan` 的 11→12 可比分支（扣掉新 kind 再比），
#     不靜默重建，同輪真正的上游變更照常開 issue。
#     schema 13（2026-12-10）：rid 的 relpath 正規化（`canon_relpath`）——`mods/<root>/` 之後、
#     檔名之前，名字不分大小寫等於 media／scripts／lua／shared 的目錄段一律小寫。引擎以
#     equalsIgnoreCase 找這四段（ZomboidFileSystem.getCanonicalFile），下載環境不同時同一份內容
#     會以 `media/scripts`／`media/Scripts` 出現（成因推測是 Windows 沿用既有目錄的大小寫），
#     backfill-en 把它報成一增一刪（3307376332、3798149669；排程在 Linux 上推測也會）。值不變、只有 rid 改名，
#     遷移走離線改名＋`build_layer_a_plan` 的 12→13 可比分支（舊 rid 過 `canon_rid` 再比）。
EXTRACTOR_SCHEMA = 13

# `script_item`／`script_item_dn` 的 key 自此 schema 起帶 module（＝可與 ItemName 出貨鍵
# 精確比對）。低於此值的 per-mod 基準一律判「不可判定」，不得當成零缺口。
ITEM_MODULE_SCHEMA = 9

# `script_key` 自此 schema 起才抽；低於此值且有 item 的 per-mod 基準，script 引用鍵不可判定。
SCRIPT_KEY_SCHEMA = 12

# schema 10 起的抽取面（11 只改 module 邊界；12 加 `script_key`）；Lua kinds 只保留在歷史 schema 9 讀取白名單。
TEXT_BEARING_KINDS = frozenset({"translate_en", "script_item_dn"})
CURRENT_EXTRACTOR_KINDS = frozenset({
    "translate_en", "script_item_dn", "script_item", "script_recipe",
    "script_vehicle", "script_fixing", "script_craftRecipe", "script_key",
})
LEGACY_LUA_KINDS = frozenset({"lua_gettext", "lua_literal"})
EXTRACTOR_KINDS = CURRENT_EXTRACTOR_KINDS | LEGACY_LUA_KINDS

# --- B42 有效分支解析 ------------------------------------------------------- #
# 抽取器忠實記錄 mod 內**所有**分支，但引擎只載入其中兩個。拿非有效分支的鍵去補譯
# ＝死資料：2026-08-06 那批 899 鍵有 385 筆（43%）因此白做，且其中 2 筆的 EN 取自
# 已改名／已作廢的舊分支，直接譯錯。
#
# 規則出處＝反編譯的 42.20.2 遊戲碼（jar sha256 09a80a46…f416，與安裝檔相符）：
#   * ZomboidFileSystem.loadMod():648/:665 全文只有兩次 searchFolders——`common/`
#     與唯一一個「最佳版本夾」，後者疊在前者之上。**mod 根目錄的 media/ 不載入**
#     （B41 遺留）；:486 的可見性門檻也只認 common/mod.info 或 <版本夾>/mod.info。
#   * getModVersionDirName():460 取「換算整數 ≥ 42000 且 ≤ 遊戲版本」的**最大者**。
#   * getGameVersionIntFromName():557 只取前兩段（major*1000+minor），第三段丟棄，
#     所以 42.20.2 與 42.20 同值。
#   * Translator.tryFillMapFromFile():353 路徑寫死 `.json`——legacy `_EN.txt` 在 B42
#     **完全不被讀取**（全庫僅 IsoWorld.java:1333 一句 debug 訊息提及）。故 `.txt`
#     裡的 EN 定義在執行期並不存在，不能拿來當補譯依據。
# 42.21.0 重驗（2026-09-29）：上述語意未變，只有行號位移（loadMod():660/:677、
# getModVersionDirName():463、getGameVersionIntFromName():569）。
# 42.22.2 重驗（2026-11-09，快照 42.22.2-20261109）：ZomboidFileSystem 只改 GameMode 寫法，
# 上述方法與行號同 42.21.0；Translator 整檔未變。
# 42.23.0 重驗（2026-12-14，快照 42.23.0-20261214，build 27379912）：loadMod():671-699 仍只有
# common 與版本夾兩次 searchFolders；getModVersionDirName():485 下限改取
# Core.getBreakModGameVersion()＝GameVersion(42,0,0)，逐一走 File.list() 的夾名、`>=` 所以同值時
# 後列者勝；getGameVersionIntFromName():591 刻度改成 major*1_000_000＋minor*1000（第三段仍丟棄、
# minor 夾在 0..999、非數字段當 0）；遊戲端 GameVersion.getInt():55＝major*1e6＋minor*1000＋patch。
# Translator.tryFillMapFromFile():356 仍寫死 `.json`，只改了 dev 模式 strict 的對象。
# 預設值＝玩家實跑版本（Core.gameVersion＝GameVersion(42, 23, 0) → 42023000），不是本包
# versionMin；PZ 每出一個 minor 版就要跟著改——漏改不會有任何 gate 變紅，新版本夾只會被靜默當成死分支。
GAME_VERSION_INT = int(os.environ.get("PZ_GAME_VERSION_INT", "42023000"))
MIN_REQUIRED_INT = 42_000_000  # Core.getBreakModGameVersion() = GameVersion(42, 0, 0)
# 舊刻度（42022 這種 major*1000+minor）的覆寫值會讓所有版本夾落選，直接擋下。
if GAME_VERSION_INT < MIN_REQUIRED_INT:
    raise SystemExit(f"PZ_GAME_VERSION_INT={GAME_VERSION_INT} 不是 42.23 起的刻度（例 42.23.0＝42023000）")


def _parse_int(s: str) -> int:
    """PZMath.tryParseInt(s, 0)＝Integer.parseInt(s.trim())，解析不了或超出 int 範圍當 0。"""
    s = s.strip()
    # Python int() 也吃 "15_1" 這種底線分隔，Integer.parseInt 不吃
    if not re.fullmatch(r"[+-]?\d+", s):
        return 0
    v = int(s)
    return v if -2**31 <= v < 2**31 else 0


def _version_int(name: str) -> int:
    """版本夾名 → 引擎整數；同 getGameVersionIntFromName（第三段丟棄、minor 夾在 0..999）。"""
    parts = name.split(".")
    if len(parts) == 1:
        return _parse_int(parts[0]) * 1_000_000
    return _parse_int(parts[0]) * 1_000_000 + min(max(_parse_int(parts[1]), 0), 999) * 1000


def resolve_effective_branches(record_ids) -> dict[str, set[str]]:
    """{sub_mod: {遊戲會載入的 tag}}——`common` 恆載入，加上唯一一個最佳版本夾。

    record id 的 relpath 形如 ``mods/<sub_mod>/<tag>/media/...``。tag 為 ``media``
    者代表 mod 根（B41 遺留），永遠不會入選。無合格版本夾時只剩 ``common``。
    """
    tags: dict[str, set[str]] = {}
    for rid in record_ids:
        _, _, rest = rid.partition("|")
        relpath, _, _ = rest.partition("|")
        parts = relpath.split("/")
        if len(parts) >= 3 and parts[0] == "mods":
            tags.setdefault(parts[1], set()).add(parts[2])
    out: dict[str, set[str]] = {}
    for sub, ts in tags.items():
        best = None
        # 照 getModVersionDirName 走名稱順序（NTFS 的 File.list() 依大寫化名稱排序）、`>=`：同值時後列者勝
        for t in sorted(ts, key=lambda s: (s.upper(), s)):
            v = _version_int(t)
            if t != "common" and MIN_REQUIRED_INT <= v <= GAME_VERSION_INT and (
                    best is None or v >= _version_int(best)):
                best = t
        out[sub] = {"common"} | ({best} if best else set())
    return out


def is_effective(rid: str, eff: dict[str, set[str]]) -> bool:
    """該 record 在執行期是否真的存在。

    路徑不符 ``mods/<sub>/<tag>/…`` 形狀者，非翻譯 record 一律放行（少數 mod
    的語料路徑不帶分支層，寧可高估也不要靜默丟棄）。``translate_en`` 無論路徑形狀，
    都只接受 B42 會載入的 ``.json``。
    """
    kind, _, rest = rid.partition("|")
    relpath, _, _ = rest.partition("|")
    if kind == "translate_en" and not relpath.endswith(".json"):
        return False
    parts = relpath.split("/")
    if len(parts) < 3 or parts[0] != "mods":
        return True
    return parts[2] in eff.get(parts[1], set())


def _branch_tag(rid: str) -> str:
    """record id 的分支 tag（``mods/<sub_mod>/<tag>/…`` 的 tag；不符該形狀回空字串）。

    用於「同一鍵在 common 與版本夾都定義」時決定誰勝出——引擎是 common 恆載入、
    最佳版本夾疊在其上，故版本夾的值才是實際顯示值。
    """
    parts = rid.partition("|")[2].partition("|")[0].split("/")
    return parts[2] if len(parts) >= 3 and parts[0] == "mods" else ""

# As1「[B42]統一模組漢化」包（layer-B 主力上游）；固定納入 watch-list
AS1_WORKSHOP_ID = "3556540080"
AS1_MOD_ID = "B42ModTrans_CN"

# Steam Workshop / API
STEAM_APPID = "108600"  # Project Zomboid
STEAM_API_URL = "https://api.steampowered.com/ISteamRemoteStorage/GetPublishedFileDetails/v1/"
RESULT_OK = 1
RESULT_NOT_FOUND = 9  # 已下架 / 無效 ID：標記 removed、不重試下載（不公開項目也回 9，見 probe_unlisted）
CHANGELOG_URL = "https://steamcommunity.com/sharedfiles/filedetails/changelog/{}"
_CHANGELOG_TS_RE = re.compile(r'<p id="(\d{9,})"')
_ITEM_TITLE_RE = re.compile(r'<div class="workshopItemTitle">([^<]*)</div>')

# issue 冪等：單一共通 label + body HTML marker
ISSUE_LABEL = "tracker"
ISSUE_TYPE_SYNC = "sync"  # 待同步（layer-B）
ISSUE_TYPE_STALE = "stale"  # 可能過時（layer-A）
ISSUE_TYPE_REMOVED = "removed"  # 已下架（Workshop 項目不可存取，需人工確認處置）
# owner 衝突裁決過時：全庫單張、id 固定，依每輪 owner 報告現況開／更／關（`sync_decision_issue`）
ISSUE_TYPE_DECISION = "decision"
DECISION_ISSUE_ID = "owner-conflicts"
_MARKER_RE = re.compile(
    r"<!--\s*tracker:type=(?P<type>[^;]+);id=(?P<id>[^;]+);hash=(?P<hash>[^;\s]+)\s*-->"
)


def make_marker(issue_type: str, workshop_id: str, content_hash: str) -> str:
    """生成藏於 issue body 的身分/內容 marker。"""
    return f"<!-- tracker:type={issue_type};id={workshop_id};hash={content_hash} -->"


def parse_markers(body: str) -> list[tuple[str, str, str]]:
    """由 issue body 解析出 marker。只認第一個（工具自置於首行）→ 防上游注入偽 marker 竄改身分。"""
    m = _MARKER_RE.search(body)
    return [(m["type"], m["id"], m["hash"])] if m else []


def _neutralize_markers(text: str) -> str:
    """中和上游字串（record id、mod 名等）中的 HTML comment 邊界，防偽造 tracker marker 注入 body。"""
    return text.replace("<!--", "<!ˍ--").replace("-->", "--ˍ>")


def now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


# ============================================================
# 通用 JSON I/O（確定性寫出：UTF-8 無 BOM、sort_keys、LF、尾端換行）
# ============================================================
def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8-sig"))


# 容錯上限：每輪刪一個逗號且字串必然變短，故必定收斂；上限只是病態輸入的保險絲
_TRAILING_COMMA_LIMIT = 500


def _next_nonspace(text: str, i: int) -> str:
    while i < len(text) and text[i] in " \t\r\n":
        i += 1
    return text[i : i + 1]


def _drop_trailing_comma(text: str, pos: int) -> str | None:
    """把解析器停在 ``pos`` 的那個多餘逗號刪掉；不是這個情形則回 ``None``。

    **只認真正的尾逗號**——刪掉後緊接的非空白字元必須是 ``}`` 或 ``]``。少了這道
    確認就會把「壞掉但不是尾逗號」的 JSON 靜默改成另一份合法資料
    （2026-08-12 codex review 的反例：``[1,,2]`` → ``[1,2]``、``{,"a":1}`` → ``{"a":1}``），
    那等於偽造上游原文，比整檔跳過更糟。

    兩種停點都要處理，**因為訊息與位置隨行尾格式而異**（實測 CPython 3.13）：
    LF 檔停在逗號本身（``Illegal trailing comma``），CRLF 檔停在後面的 ``}``
    （``Expecting property name enclosed in double quotes``）。只認前者會讓
    CRLF 的上游檔案全部落回「整檔跳過」——而上游 mod 用 CRLF 是常態。

    安全性：``pos`` 是解析器**在結構位置**停下的地方，故其字元與往回略過的空白
    都在字串字面之外，刪掉的逗號必然是結構性的，不會動到值裡的 ``"[x,] "``。
    """
    # 先定位候選逗號：停在逗號上就是它；停在收尾括號上則往回略過空白找。
    if text[pos : pos + 1] == ",":
        i = pos
    elif text[pos : pos + 1] in ("}", "]"):
        i = pos - 1
        while i >= 0 and text[i] in " \t\r\n":
            i -= 1
        if i < 0 or text[i] != ",":
            return None
    else:
        return None
    # 真尾逗號的定義：**後面接收尾括號、前面接一個完整的值**。
    # 少了任一邊就會把壞檔改成另一份合法資料：後面沒檢查 → `[1,,2]`→`[1,2]`；
    # 前面沒檢查 → `{,"a":1}`→`{"a":1}`、`{"a":1,,}`→`{"a":1}`。
    if _next_nonspace(text, i + 1) not in ("}", "]"):
        return None
    j = i - 1
    while j >= 0 and text[j] in " \t\r\n":
        j -= 1
    if j < 0 or text[j] in (",", "{", "[", ":"):
        return None
    return text[:i] + text[i + 1 :]


def load_upstream_json(path: Path) -> tuple[dict, bool]:
    """讀**上游**模組的 JSON，回傳 (資料, 是否走了容錯路徑)。

    上游翻譯檔常帶結尾多餘逗號——遊戲照樣載入、`json.loads` 直接拋。原本的做法是
    印一行 stderr 就跳過整檔，等於**該檔的每一個鍵對追蹤器、`sources/en/` 鏡像、
    coverage 全部不存在，而所有 gate 都是綠的**。2026-08-12 實測 PompsItems
    （2752664795）四個 EN 檔皆如此，1,766 個鍵長期隱形，其中 104 個是玩家看得到、
    我方沒出貨的文字（issue #111 表面上只有 7 筆 id-only record，就是這樣藏起來的）。

    **只刪解析器自己停下的那一個逗號**（見 `_drop_trailing_comma`），逐次重試。
    不可改用 `re.sub(r",(\\s*[}\\]])", ...)` 之類的全文替換——那會連字串值裡的
    `"list is [x,] here"` 一起改成 `[x]`，靜默竄改上游原文（＝我方 EN 錨點失真）。
    解析器停下的位置在文法上必然落在字串外，這是本作法唯一安全的理由。

    只對「上游來源」容錯：`sources/` 底下是我方人工真相，壞 JSON 應該炸給人看。
    """
    text = path.read_text(encoding="utf-8-sig")
    lenient = False
    for _ in range(_TRAILING_COMMA_LIMIT + 1):   # +1：最後一次修完仍要有機會 parse
        try:
            return json.loads(text), lenient
        except json.JSONDecodeError as exc:
            fixed = _drop_trailing_comma(text, exc.pos)
            if fixed is None:
                raise
            text = fixed
            lenient = True
    raise ValueError(f"{path}：多餘逗號超過 {_TRAILING_COMMA_LIMIT} 個，判定為壞檔而非可容錯的小瑕疵")


def write_json(path: Path, data: dict) -> None:
    """原子寫出：先寫同目錄暫存檔再 os.replace。

    tracker state 是受版控真相，backfill 期間**每個 mod** 的 state 檔都會重寫
    （state-first 落盤是關住「非鏡像 kind record 永久遺失」的唯一防線，見 `cmd_backfill_en`）；
    直接覆寫時若中途中斷會留下截斷的 JSON＝該 mod 基準毀損。同目錄暫存確保 replace
    是同一檔案系統上的原子操作。
    """
    path.parent.mkdir(parents=True, exist_ok=True)
    text = json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True) + "\n"
    tmp = path.with_name(path.name + ".tmp")
    try:
        tmp.write_text(text, encoding="utf-8", newline="\n")
        # Windows：目標若正被其他行程開啟讀取（例：backfill 執行中同時跑 coverage），
        # os.replace 會拋 PermissionError——舊的直接覆寫不會。原子性不能換來新的當機，
        # 故短重試；POSIX 無此限制，重試不會執行到。
        for attempt in range(3):
            try:
                os.replace(tmp, path)
                break
            except PermissionError:
                if attempt == 2:
                    raise
                time.sleep(0.3)
    finally:
        tmp.unlink(missing_ok=True)


# ============================================================
# API client（GetPublishedFileDetails v1；免 key 為主、批次、退避、缺漏重試）
# ============================================================
def _post_form(url: str, params: list[tuple[str, str]], timeout: float = 30.0) -> dict:
    """POST x-www-form-urlencoded，回傳解析後 JSON。HTTPError/URLError 交由呼叫端退避。"""
    data = urlencode(params).encode("utf-8")
    req = urllib.request.Request(
        url,
        data=data,
        headers={"Content-Type": "application/x-www-form-urlencoded", "User-Agent": "modlangfor42-tracker/1"},
        method="POST",
    )
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def _with_retry(
    call: Callable[[], object],
    *,
    max_retries: int = 5,
    base_delay: float = 1.0,
    jitter: float = 0.5,
    sleep: Callable[[float], None] = time.sleep,
):
    """429/5xx 用 Retry-After + 指數退避 + jitter 重試；其他錯誤直接拋。"""
    for attempt in range(max_retries + 1):
        try:
            return call()
        except urllib.error.HTTPError as exc:
            retryable = exc.code == 429 or 500 <= exc.code < 600
            if not retryable or attempt >= max_retries:
                raise
            retry_after = exc.headers.get("Retry-After") if exc.headers else None
            if retry_after and retry_after.strip().isdigit():
                delay = float(retry_after.strip())
            else:
                delay = base_delay * (2 ** attempt)
            sleep(delay + random.uniform(0.0, jitter))
        except OSError:  # URLError 之外還有裸 TimeoutError/ConnectionResetError（皆 OSError）
            if attempt >= max_retries:
                raise
            sleep(base_delay * (2 ** attempt) + random.uniform(0.0, jitter))
    raise RuntimeError("unreachable")  # pragma: no cover


def _details_from_response(resp: dict) -> dict[str, dict]:
    """由 API 回應抽出 {publishedfileid: detail}。"""
    out: dict[str, dict] = {}
    for detail in resp.get("response", {}).get("publishedfiledetails", []):
        pid = str(detail.get("publishedfileid", ""))
        if pid:
            out[pid] = detail
    return out


def _fetch_batch(ids: list[str], api_key: str | None) -> dict[str, dict]:
    """單批查詢（itemcount + publishedfileids[N] 原生批次）。"""
    params: list[tuple[str, str]] = [("itemcount", str(len(ids)))]
    for i, wid in enumerate(ids):
        params.append((f"publishedfileids[{i}]", wid))
    if api_key:  # 設定選項、非解藥：存在才附加
        params.append(("key", api_key))
    return _details_from_response(_with_retry(lambda: _post_form(STEAM_API_URL, params)))


def fetch_details(
    ids: list[str], *, batch: int = 18, api_key: str | None = None
) -> dict[str, dict]:
    """批次查全部 ID → 逐 ID 驗證回傳 → 缺漏 ID 逐項重試一次。回傳 {id: detail}。"""
    result: dict[str, dict] = {}
    for start in range(0, len(ids), batch):
        chunk = ids[start : start + batch]
        result.update(_fetch_batch(chunk, api_key))
    # 缺漏 ID（批次未回）逐項重試一次，壓低批次偶發丟項
    missing = [wid for wid in ids if wid not in result]
    for wid in missing:
        try:
            result.update(_fetch_batch([wid], api_key))
        except (urllib.error.HTTPError, urllib.error.URLError) as exc:
            print(f"  ⚠️ 缺漏重試失敗 {wid}: {exc}", file=sys.stderr)
    return result


def _get_text(url: str, timeout: float = 30.0) -> str:
    """GET 一頁（steamcommunity 常回 429，走同一套退避重試）。"""
    def call() -> str:
        req = urllib.request.Request(url, headers={"User-Agent": "modlangfor42-tracker/1"})
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read().decode("utf-8", errors="replace")
    return _with_retry(call)


def probe_unlisted(
    details: dict[str, dict], *, get: Callable[[str], str] = _get_text
) -> dict[str, dict]:
    """API result=9 不一定是下架：不公開（unlisted）的項目 GetPublishedFileDetails 也回 9，
    但頁面、更新紀錄與匿名 steamcmd 下載都照常（2026-10-28 實測 JM3 archery 3518662691、
    Vanilla Firearms Expansion 3611718925；MiniMapModMaps #62 同一件事）。
    對 result=9 的項目讀更新紀錄頁：有紀錄＝還拿得到，換成 result=1＋最新一筆的時間
    （公開項目的這個值等於 API 的 time_updated）照常追蹤；錯誤頁或認不出的頁面維持 9。
    讀取失敗（429、逾時）＝本輪不判，從 details 拿掉（classify 只記 last_attempt），
    避免一次 429 就開「已下架」issue。"""
    out = dict(details)
    for wid, detail in details.items():
        if int(detail.get("result", 0)) != RESULT_NOT_FOUND:
            continue
        try:
            text = get(CHANGELOG_URL.format(wid))
        except OSError as exc:  # 含 HTTPError（429）/URLError/TimeoutError
            print(f"  ⚠️ id={wid} API result=9，更新紀錄頁讀不到（{exc}），本輪不判", file=sys.stderr)
            del out[wid]
            continue
        stamps = [int(s) for s in _CHANGELOG_TS_RE.findall(text)]
        title = _ITEM_TITLE_RE.search(text)
        if stamps and title:
            out[wid] = {"publishedfileid": wid, "result": RESULT_OK, "time_updated": max(stamps),
                        "title": html.unescape(title.group(1)).strip()}
            print(f"  ℹ️ {wid} 不公開（API result=9、更新紀錄頁可讀），照常追蹤")
    return out


def coverage_guard(ids: list[str], details: dict[str, dict]) -> None:
    """API 回應覆蓋率檢查並印「查得 X/Y」；全空或缺項 >50% 視為 API 異常 → 非零退出。
    （避免把 API 故障誤判為『全數無變更/全下架』而污染 state。）"""
    total = len(ids)
    if total == 0:
        return
    got = len(details)
    print(f"  查得 {got}/{total} 筆 API 回應")
    if got == 0:
        print("❌ ids 非空但 API 回應全空，中止（疑似 API 故障/封鎖）。", file=sys.stderr)
        sys.exit(1)
    miss_ratio = (total - got) / total
    if miss_ratio > 0.5:
        print(f"❌ API 缺項比例 {miss_ratio:.0%} > 50%，中止（疑似 API 異常）。", file=sys.stderr)
        sys.exit(1)


def ci_baseline_guard(bootstrap: bool) -> None:
    """CI 缺 baseline fail-fast：TRACKER_CI=1 且非 --bootstrap 時，baseline 檔缺失即非零退出。
    （本機首建 baseline 走顯式 --bootstrap 允許空 state 起跑。）"""
    if bootstrap:
        return
    if os.environ.get("TRACKER_CI") != "1":
        return
    missing = [p for p in (TIMESTAMPS_JSON, EN_CORPUS_HASHES_DIR / EN_CORPUS_META) if not p.exists()]
    if missing:
        names = "、".join(p.relative_to(PROJECT_ROOT).as_posix() for p in missing)
        print(
            f"❌ CI baseline 缺失（{names}）。"
            "須先於本機執行 `uv run scripts/tracker.py run --bootstrap ...` 建立 baseline 並 commit 後，再跑 CI。",
            file=sys.stderr,
        )
        sys.exit(1)


# ============================================================
# 狀態讀寫（timestamps.json / en_corpus_hashes/<wid>.json）
# ============================================================
def load_timestamps() -> dict:
    if TIMESTAMPS_JSON.exists():
        data = load_json(TIMESTAMPS_JSON)
        data.setdefault("schema_version", SCHEMA_VERSION)
        data.setdefault("items", {})
        return data
    return {"schema_version": SCHEMA_VERSION, "items": {}}


def load_corpus_hashes(state_dir: Path | None = None, *, missing_ok: bool = True) -> dict:
    """組回 `{schema_version, extractor_schema, mods}`（記憶體形狀與單檔時代相同）。

    目錄不存在＝首跑無基準（`missing_ok=False` 時改擲 FileNotFoundError，供 verify／prep／
    coverage 這類「基準缺席不得以零缺口放行」的 consumer）。目錄存在但缺 `_meta.json`、
    或有非 `<數字>.json` 的檔，一律擲 ValueError——那是半套 state，不得靜默當成部分基準。
    """
    d = state_dir or EN_CORPUS_HASHES_DIR
    if not d.is_dir():
        if not missing_ok:
            raise FileNotFoundError(f"tracker state 目錄不存在：{d}")
        return {"schema_version": SCHEMA_VERSION, "extractor_schema": EXTRACTOR_SCHEMA, "mods": {}}
    meta_path = d / EN_CORPUS_META
    if not meta_path.is_file():
        raise ValueError(f"{d} 缺 {EN_CORPUS_META}（state 目錄不完整）")
    meta = load_json(meta_path)
    if not isinstance(meta, dict):
        raise ValueError(f"{meta_path} 頂層須為物件")
    mods: dict[str, dict] = {}
    for p in sorted(d.glob("*.json")):
        if p.name == EN_CORPUS_META:
            continue
        if not p.stem.isdigit():
            raise ValueError(f"{p} 不是 <workshop_id>.json（state 目錄混入未知檔）")
        # mod 級壞形狀不在這裡擋：backfill 要能把壞 state 重抽修好、prep 要列 `_unchecked`，
        # 各 consumer 對它已有自己的 fail-closed 路徑。
        mods[p.stem] = load_json(p)
    return {
        "schema_version": meta.get("schema_version", SCHEMA_VERSION),
        "extractor_schema": meta.get("extractor_schema", EXTRACTOR_SCHEMA),
        "mods": mods,
    }


def write_corpus_hashes(state: dict, state_dir: Path | None = None,
                        wids: list[str] | None = None) -> None:
    """落盤 `_meta.json` ＋ per-wid 檔。

    `wids=None`＝全量同步（另刪 state 中已不存在的 wid 檔）；指定 `wids` 只寫那幾個
    （backfill 逐 mod state-first 落盤用，避免每個 mod 都重寫全庫 668 檔）。每檔仍走
    `write_json` 原子 replace；`_meta.json` 先寫，中斷時最多缺幾個 wid 檔、不會留半截 JSON。
    """
    # 拆檔佈局表達不了「mods 是 list／None」這種壞形狀，寫檔端就要拒絕——否則壞 state 會被
    # 靜默寫成「零 mod」的合法目錄，下游以空基準放行。訊息沿用 verify 的措辭。
    # mod 級壞形狀刻意放行：backfill 要能把壞 state 重抽修好、prep 要列 `_unchecked`。
    if not isinstance(state, dict):
        raise ValueError(f"tracker state 頂層形狀壞損（須為 dict，實得 {type(state).__name__}）")
    if not isinstance(state.get("mods"), dict):
        raise ValueError("en_corpus_hashes 的 mods 形狀壞損（須為非空 dict）")
    d = state_dir or EN_CORPUS_HASHES_DIR
    d.mkdir(parents=True, exist_ok=True)
    # 只寫 state 真的帶的欄位：頂層 extractor_schema 是「本輪有 mod 以新 schema 重抽過」的
    # 標記，寫檔時補預設值會把「全部失敗、零推進」偽裝成已推進（test_backfill_writeorder 4）。
    write_json(d / EN_CORPUS_META, {k: state[k] for k in ("schema_version", "extractor_schema")
                                    if k in state})
    mods = state["mods"]
    for wid in (mods.keys() if wids is None else wids):
        if wid in mods:
            write_json(d / f"{wid}.json", mods[wid])
        else:
            (d / f"{wid}.json").unlink(missing_ok=True)
    if wids is None:
        for p in d.glob("*.json"):
            if p.name != EN_CORPUS_META and p.stem not in mods:
                p.unlink()


def expected_watchlist_items(
    mods_root: Path, registry_path: Path
) -> tuple[dict[str, dict], dict[str, list[str]]]:
    """計算 canonical watchlist universe；不寫檔。回 (items, 來源分組)。

    universe＝(metadata − retired) ∪ registry active ∪ As1。identity 一律取數字目錄名；
    metadata 若帶 `workshop_id` 必須逐字一致。`retired` 明示否決殘留 metadata；active
    registry 能在零 metadata 時 bootstrap。mod_ids 依 metadata → registry 補值。
    As1 名單不直接參與：它只經 `as1-list` 補登進名冊（名冊才是我方的支援名單）。
    """
    if not mods_root.is_dir():
        raise ValueError(f"metadata 目錄不存在：{mods_root}")
    registry = load_mod_registry(registry_path)
    active = {wid: spec for wid, spec in registry.items() if spec["status"] == "active"}
    retired = {wid for wid, spec in registry.items() if spec["status"] == "retired"}
    mod_dirs = sorted(path for path in mods_root.iterdir() if path.is_dir())
    items: dict[str, dict] = {}
    for mod_dir in mod_dirs:
        meta_path = mod_dir / "metadata.json"
        if not meta_path.is_file():
            raise ValueError(f"{mod_dir} 缺 metadata.json（partial source tree）")
        wid = mod_dir.name
        if not wid.isdigit():
            raise ValueError(f"{meta_path} 的目錄名須為純數字 workshop id")
        meta = load_json(meta_path)
        if not isinstance(meta, dict):
            raise ValueError(f"{meta_path} 頂層須為物件")
        declared = meta.get("workshop_id")
        if declared is not None and (
            not isinstance(declared, str) or declared != wid
        ):
            raise ValueError(
                f"{meta_path} 的 workshop_id {declared!r} 與目錄名 {wid!r} 不一致"
            )
        mod_ids = meta.get("mod_ids", [])
        if not isinstance(mod_ids, list) or not all(
            isinstance(mod_id, str) and mod_id for mod_id in mod_ids
        ):
            raise ValueError(f"{meta_path} 的 mod_ids 須為字串陣列（元素不得空白，陣列可空）")
        if wid not in retired:
            items[wid] = {"mod_ids": list(mod_ids), "role": "mod"}

    metadata_wids = set(items)
    for wid in sorted(active):
        if wid == AS1_WORKSHOP_ID:
            continue
        reg_ids = list(active[wid].get("mod_ids") or [])
        current = items.get(wid)
        if current is None:
            items[wid] = {"mod_ids": reg_ids, "role": "mod"}
        elif not current["mod_ids"] and reg_ids:
            current["mod_ids"] = reg_ids
    items[AS1_WORKSHOP_ID] = {"mod_ids": [AS1_MOD_ID], "role": "as1"}
    groups = {
        "metadata": sorted(metadata_wids),
        "registry_only": sorted(set(active) - metadata_wids - {AS1_WORKSHOP_ID}),
    }
    return items, groups


def load_watchlist(
    watchlist_path: Path | None = None,
    mods_root: Path | None = None,
    registry_path: Path | None = None,
) -> dict:
    """讀取並驗證 watchlist freshness；consumer 唯讀，絕不隱式重生。"""
    path = watchlist_path or WATCHLIST_JSON
    mods = mods_root or (SOURCES / "mods")
    registry = registry_path or (SOURCES / "mod_registry.json")
    if not path.exists():
        print(f"❌ 找不到 {path}。請先執行：uv run scripts/tracker.py gen-watchlist",
              file=sys.stderr)
        sys.exit(1)
    try:
        current = load_json(path)
        expected, _ = expected_watchlist_items(mods, registry)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(f"❌ watchlist 來源不可用：{exc}", file=sys.stderr)
        sys.exit(1)
    if not isinstance(current, dict) or not isinstance(current.get("items"), dict):
        print(f"❌ {path} schema 壞損：頂層與 items 均須為物件", file=sys.stderr)
        sys.exit(1)
    items = current["items"]
    if (
        current.get("schema_version") != SCHEMA_VERSION
        or current.get("count") != len(items)
        or items != expected
    ):
        added = sorted(set(expected) - set(items))
        removed = sorted(set(items) - set(expected))
        changed = sorted(wid for wid in set(items) & set(expected)
                         if items[wid] != expected[wid])
        print(
            "❌ tracker-state/watchlist.json 與 metadata／registry 已不同步"
            f"（應新增 {len(added)}、移除 {len(removed)}、更新 {len(changed)}）；"
            "請先執行：uv run scripts/tracker.py gen-watchlist",
            file=sys.stderr,
        )
        sys.exit(1)
    return current


def load_attribution_keys() -> set[str]:
    """載入 sources/attribution_index.json 的鍵集（若存在）；用於標註『As1 是否已翻譯』。"""
    if not ATTRIBUTION_INDEX_JSON.exists():
        return set()
    try:
        idx = load_json(ATTRIBUTION_INDEX_JSON)
    except (json.JSONDecodeError, OSError):
        return set()
    # attribution_index key 形狀為『檔名|鍵』→ owner；鍵集即『As1 已涵蓋』的翻譯項
    return set(idx.keys()) if isinstance(idx, dict) else set()


# ============================================================
# 語料抽取與標準化（layer-A / layer-B 共用；record = (kind, relpath, key, value)）
# ============================================================
# PZ script 定義區塊（extractor_schema=3）：行首 <keyword> <name>，名稱可含空白（craftRecipe 常見），
# 且名稱後必須接 "{"（同行或下一非空行）才算定義——排除 craftRecipe 內文數量指令（"item 1 Base.Bandage,"）。
_SCRIPT_LINE_RE = re.compile(r"^\s*(item|craftRecipe|recipe|vehicle|fixing)\s+([^{}\r\n]+?)\s*(\{)?\s*$")


# B41 translate .txt 的鍵值行（basic）：Key = "value"（值取至行內最後一個引號；多行接續只取首段，
# 足供變更偵測）。檔頭宣告行（IG_UI_EN = {）無引號不會誤中。
_TXT_KV_RE = re.compile(r'^\s*([A-Za-z0-9_.]+)\s*=\s*"(.*)"', re.MULTILINE)


# 引擎以 equalsIgnoreCase 解析的固定目錄段：ScriptManager.loadScripts（media、scripts）與
# LuaManager（media、lua、shared）都走 ZomboidFileSystem.getCanonicalFile(File, String)。
_CANON_DIRS = frozenset({"media", "scripts", "lua", "shared"})


def canon_relpath(relpath: str) -> str:
    """rid 路徑正規形式：`mods/<root>` 與檔名原樣，其間名為 media／scripts／lua／shared 的目錄段小寫。

    root 是 owner 身分（`owner_of`）、檔名是翻譯檔路由（`rid_file_key`），兩者引擎在 Linux 上分大小寫；
    非 `mods/` 開頭的路徑整條就是 owner，原樣返回。
    """
    parts = relpath.split("/")
    if parts[0] != "mods":
        return relpath
    for i in range(2, len(parts) - 1):
        if parts[i].lower() in _CANON_DIRS:
            parts[i] = parts[i].lower()
    return "/".join(parts)


def canon_rid(rid: str) -> str:
    """rid（`kind|relpath|key`）的 relpath 過 `canon_relpath`。"""
    kind, _, rest = rid.partition("|")
    relpath, sep, key = rest.partition("|")
    return f"{kind}|{canon_relpath(relpath)}{sep}{key}"


def _in_translate_lang(path: Path, lang: str) -> bool:
    parts = path.parts
    if "Translate" not in parts:
        return False
    ti = parts.index("Translate")
    return ti + 1 < len(parts) and parts[ti + 1] == lang


def _iter_translate_records(mod_dir: Path, lang: str) -> list[tuple[str, str, str, str]]:
    """抽取 Translate JSON/TXT；任一 JSON 壞損即讓整個 owner/wid 失敗。

    只略過單檔會把同一 owner 的其餘檔寫成「完整 baseline」，下次也不會再補回缺檔；
    故 parse、頂層形狀、鍵形狀都必須 fail-closed 到 caller 的 per-wid 失敗邊界；非字串值
    不算壞損，照 str() 記成文字（不略過任何鍵）。
    """
    records: list[tuple[str, str, str, str]] = []
    for jf in sorted(mod_dir.rglob("*.json")):
        if jf.is_symlink():  # 跳過 symlink，避免逸出下載目錄
            continue
        if not _in_translate_lang(jf, lang):
            continue
        try:
            data, lenient = load_upstream_json(jf)
        except (ValueError, OSError) as exc:
            raise ValueError(f"{jf}：JSON 無法解析，拒絕建立不完整語料：{exc}") from exc
        if lenient:
            print(f"  ⚠️ JSON 帶結尾多餘逗號，已容錯解析：{jf}", file=sys.stderr)
        if not isinstance(data, dict):
            raise ValueError(
                f"{jf}：Translate JSON 頂層須為物件，實得 {type(data).__name__}"
            )
        relpath = canon_relpath(jf.relative_to(mod_dir).as_posix())
        for key in sorted(data):
            value = data[key]
            if not isinstance(key, str) or not key:
                raise ValueError(f"{jf}：Translate key 須為非空字串：{key!r}")
            if not isinstance(value, str):
                # 引擎對可載入的白名單檔只收字串（Translator.tryFillMapFromFile 的 (String)v，非字串整檔
                # RuntimeException）；非白名單或死分支檔（HNDLBR Preppers 的巢狀 ENUMliterarytranslation.json）不讀。
                # 照初版 str() 記成文字，語料仍完整、變更照樣偵測，舊 state 的雜湊也對得上。
                # 直接拒絕會讓整個 wid 每輪都失敗、永遠不再追蹤（2026-12-10 run 48367261399）。
                print(f"  ⚠️ Translate 非字串值已轉 str()：{jf}（{key!r} 是 {type(value).__name__}）",
                      file=sys.stderr)
                value = str(value)
            records.append((f"translate_{lang.lower()}", relpath, key, value))
    for tf in sorted(mod_dir.rglob("*.txt")):  # B41 格式（EXTRACTOR_SCHEMA=4）
        if tf.is_symlink():
            continue
        if not _in_translate_lang(tf, lang):
            continue
        try:
            text = tf.read_text(encoding="utf-8-sig", errors="replace")
        except OSError:
            continue
        relpath = canon_relpath(tf.relative_to(mod_dir).as_posix())
        kv: dict[str, str] = {}
        for m in _TXT_KV_RE.finditer(text.replace("\r\n", "\n")):
            kv[m.group(1)] = m.group(2)  # 同檔重複鍵取後者（PZ 後定義生效；上游 .txt 偶見重複定義）
        for key in sorted(kv):
            records.append((f"translate_{lang.lower()}", relpath, key, kv[key]))
    return records


def _mask_comments(text: str) -> str:
    """把 `/* … */` 區塊註解的內容換成空白（**等長、行數不變**），供區塊掃描與大括號配對用。

    出處＝反編譯的 `ScriptParser.stripComments()`（42.17/42.18/42.19 三版一致）：它只刪
    **成對**的 `/* */`——`lastIndexOf("*/")` 為 -1 時整個 while 不進、原文保留——且
    **完全不認 `//`**。故這裡刻意只遮成對 `/* */`，未閉合的 `/*` 原樣留下，`//` 一概不遮：
    `DisplayName = Foo // bar,` 的值在引擎眼中就是 `Foo // bar`（`readBlock` 的 value
    收到逗號為止），整檔遮 `//` 會憑空改掉上游原文。行尾 `//` 裡的大括號在引擎眼中也是
    真的大括號，`_module_spans` 與 `_top_level_item_decls` 照樣計入，和引擎一起失準。

    先前只跳「整行以 `/` 開頭」的行，於是跨行 `/* … */` 內的 item 宣告照樣被抽成
    record：落在 module 之外時只是 `?.` 雜訊（可見），落在 module 之內時會變成**假
    缺口**送進補譯管線、最終出貨一個引擎永遠查不到的死鍵（實測 583 個 workshop
    script 檔有 1 筆：`AhuToolWeapon.Sledgehammer_Broken`）。

    **巢狀註解必須整段一起遮**，與 `stripComments` 的後向掃描等效：它由最後一個 `*/`
    往前找 `/*`，若兩者之間還夾著 `*/` 就把起點再往前推，等於巢狀整組刪除。改用天真的
    前向 `find("*/")` 會在**第一個內層** `*/` 就收尾，把外層註解的後半段暴露出來——
    實測 `Ahu'sToolWeapon/Ahu_Blunt.txt:125-175` 正是這個形狀（外層註解包著一個已停用
    的 item，內含三段 `/* ==== */` 分隔線）：暴露的 `}` 會提前關掉 `module AhuToolWeapon`，
    使其後所有真 item 全部落 `?.`（4 筆），把可見缺口變成不可判定。

    **已知語意偏離（實測 489 個 workshop script 檔 0 命中，故現況輸出與引擎一致；要修
    必須連同 `EXTRACTOR_SCHEMA` bump 並全庫重抽——同一 schema 必須同一 parser，本機樣本
    不是全宇宙）**：對「落單 `*/`」（前面沒有配對 `/*`，編輯時刪掉 `/*` 的常見殘留）
    本實作照前向計數忽略它、只遮成對區間。引擎是後向掃描（`stripComments():51-85`：由
    最後一個 `*/` 往前，內層 while 處理巢狀，`lastIndexOf("/*", …)` 回 -1 就 `break`
    **整個函式**），**行為依落單 `*/` 的位置分三種，方向並不一致**：
      * 落單在**所有成對之後**（檔尾殘留）→ 第一輪就走到它，內層巢狀回走耗盡使
        `start == -1` → break → **整檔一個註解都不刪**。我方遮掉全部成對＝假零缺口，
        這是影響面最大的形狀。
      * 落單在**中間** → 它之後的成對照常被刪；回走到它時 break → 落單**之前**的成對
        連同其中的 item 完整保留。我方遮掉那些＝假零缺口。
      * 落單在**所有成對之前** → 每個成對都被刪、落單本身保留 → 與我方等效。
    另有一種形似但不同的形狀：`/*U … /*P*/ … */`（外層 `/*U` 未閉合）。回走終止在未閉合
    的 `/*U`，引擎刪 `[U, 最後的 */]` **整段**（連中間真實內容），這是巢狀整組刪除的正常
    語意，我方 `_mask_comments` 同樣如此處理，不算偏離。

    同批未命中的另一項偏離：本實作把註解**換成等長空白**（offset 與行號必須守恆：非 item
    區塊名逐行匹配，item 的 module 歸屬靠 offset），引擎則是真的**刪除**。差別只在註解
    夾在識別字中間
    時——`it/*x*/em Foo {` 引擎接成 `item Foo {`、我方留下 `it     em Foo {` 而不認得。
    要同時保住行號對位與貼合刪除語意，得改成「刪除＋維護 offset 映射表」，成本遠高於
    收益（0 命中）。
    """
    out = list(text)
    n = len(text)
    i = 0
    depth = 0
    start = 0
    while i < n:
        if text.startswith("/*", i):
            if depth == 0:
                start = i
            depth += 1
            i += 2
        elif depth and text.startswith("*/", i):
            depth -= 1
            i += 2
            if depth == 0:
                for p in range(start, i):
                    if out[p] != "\n":
                        out[p] = " "
        else:
            i += 1
    # depth>0 收尾＝未閉合註解：引擎不刪（lastIndexOf("*/") 找不到配對即 break），
    # 這裡同樣原樣留下——遮到檔尾會憑空吃掉整批真 item。
    return "".join(out)


# item 區塊宣告。引擎的權威路徑是 `ScriptBucket.CreateFromTokenPP()`（42.20.3 反編譯
# `ScriptBucket.java:94-97`）：`token.split("[{}]")[0].replace(scriptTag, "").trim()`
# ——取 `{` 之前的整段 header、去掉 tag 字樣、只 trim 兩端。**不是** `readBlock()` 的
# `header.split("\\s+")[1]`（那是 Block 樹的 id，不是 script 物件的載入名），所以區塊名
# 允許含空白，且 `//` 之後的字元**屬於名字的一部分**（引擎完全不認 `//` 為註解）。
_ITEM_DECL_RE = re.compile(r"(?<![A-Za-z0-9_])item[ \t]+([^{}\r\n]+?)\s*\{")


def _top_level_item_decls(masked: str) -> list[tuple[int, int, str]]:
    """module body 頂層的 item 宣告：`[(名字起點, body 起點, 名字)]`。

    **不看「行」**：引擎的 `parseTokens()` 按大括號切 token，沒有行的概念，故
    `item JacketBulky01 { DisplayName = X, Hidden = true }`（同列）與 `}item Frostmourne {`
    （同一行第二個 item）都合法。行首錨定的版本會整批漏掉，該 item 連 record 都沒有，
    coverage 於是報假零缺口——實測 585 個 workshop script 檔：同列寫法 192 筆／3 個 mod、
    同行第二個 item 1 筆。

    **depth gate 是必要的**：`ScriptModule.ParseScriptPP()` 只把 module 頂層 token 交給
    item bucket，故巢狀層（`craftRecipe` 的 `inputs { item 1 Base.X, }`、`component { … }`）
    裡的 `item` 不是物品定義；沒有 gate 的寬鬆匹配會多收 6,190 筆 phantom fullType。
    `depth==1`＝module body 內（正常情形）；`depth==0`＝module 之外，引擎的
    `CreateFromToken()` 只處理 `token.indexOf("module") == 0` 的 token，故那種 item 不會
    被載入——仍收下但由呼叫端標成 `UNKNOWN_MODULE`（可見盲區），不當成真物品。

    **已知語意偏離（2026-12-06 在 9,753 個 workshop script 檔實測：第 1 項 1 筆、第 2 項
    0 筆；要修必須連同 `EXTRACTOR_SCHEMA` bump，而差異面無法從 state 列舉、得全庫重抽——
    同一 schema 必須同一 parser）**：
      1. `_ITEM_DECL_RE` 只檢查前一字元非識別字，沒有錨到 token 邊界。引擎的
         `ScriptModule.GetTokenType()` 取 `token.substring(0, indexOf('{')).trim()` 再截到
         第一個空白，故 `// item Foo {` 的 type 是 `//`、**不會**交給 item bucket；本實作
         會收下它。正解＝match 後回掃到最近的 `{`／`}`（或檔首），中間須全為空白才收。
         實例：3723942896 `WolfBond_EvacuationLockbox_Items.txt` 的第一個 item 前有兩行
         `//`，引擎不載入 `EvacuationLockbox`，這裡記成 `WolfBond.EvacuationLockbox`
         （鍵已出貨＝死鍵，無害；未出貨時會被算成缺口）。
      2. `depth >= 2` 的 item 宣告一律靜默丟棄。正常情形那是巢狀層（該丟），但若大括號
         配對被墊高（行尾 `//` 裡的大括號、屬性值裸大括號），module 層的**真** item 也會
         被丟成「連 record 都沒有」。引擎數的是同一份大括號，同樣不會把它當 module 頂層
         item，所以輸出和引擎一致；只是報表裡完全看不到（`_module_spans` 對沒收尾的
         module 不給 span，depth 1 的 item 至少落 `?.` 可見）。
    """
    out: list[tuple[int, int, str]] = []
    depth = 0
    pos = 0
    n = len(masked)
    while pos < n:
        m = _ITEM_DECL_RE.search(masked, pos)
        if m is None:
            break
        # 把 depth 推進到這個 match 的 `{`（不含），沿途累計大括號
        for c in masked[pos:m.end() - 1]:
            if c == "{":
                depth += 1
            elif c == "}":
                depth = max(0, depth - 1)
        name = m.group(1).strip()
        if depth <= 1 and name:
            out.append((m.start(), m.end(), name))
        depth += 1              # 消費該 item 自己的 `{`
        pos = m.end()
    return out


def _item_params(text: str, body_start: int) -> dict[str, str]:
    """自 item body（`{` 之後）取頂層 comma-token 的 `{小寫參數名: p[1].strip()}`；同名取最後一筆。

    逐字複製引擎的兩層語意（42.20.3 反編譯）：
      1. `ScriptParser.readBlock()`：只在遇到 `,` 時 `new Value(substring(start, i))`，
         遇到 `}` **直接 return**。故沒有尾逗號的 property 引擎根本不套用（Value 從未
         建立），掃到 `}` 就停、殘料丟棄；`Type = Normal, DisplayName = Foo,` 這種同列
         多 property 也自然抽得到（逐行版錨在行首會漏，實測受影響 192 筆）。
      2. `Item.Load()`：`p = s.split("=")`，`param = p[0].trim()`、`val = p[1].trim()`。
         **必須取 p[1] 而不是整段 RHS**：`DisplayName == Vepr…` 的 p[1] 是空字串（雙等號
         中間），引擎顯示空白，整段 RHS 會誤抽成 `= Vepr…`（實測 Base.MagVepr）。
         `DisplayName = A = B` 同理只取 `A`。`param` 比對不分大小寫（`DoParam` 用
         `equalsIgnoreCase`）。
      3. 同名參數後定義生效；值照 `p[1].strip()` 原樣記下（含空字串、含換行），由呼叫端決定
         怎麼用：DisplayName 空值一律當 None 並**覆寫**先前結果（遊戲顯示空白，填中文＝憑空
         造內容，同 AGENTS.md 對上游空值鍵的既有原則）。
    巢狀子區塊（component 等）內的參數不誤歸屬——只認 depth==0 的 token。

    **已知語意偏離（實測 489 個 workshop script 檔 0 命中；要修必須連同 `EXTRACTOR_SCHEMA`
    bump 並全庫重抽）**：引擎的 `readBlock()` 在子區塊 parse 完後是 recursive-return，
    緊貼在子區塊 `}` 後面的那個逗號屬於**外層迴圈尚未開始的一輪**，於是 `}` 與 `,` 之間
    的殘料不成為 token；本實作把 `}` 之後直接當新 segment 起點，形同多切一刀。差別只在
    `{…},DisplayName = X,` 這種「子區塊收尾後緊接同一段內還塞了 property」的寫法上。
    """
    params: dict[str, str] = {}
    depth = 0
    seg_start = body_start
    for i in range(body_start, len(text)):
        c = text[i]
        if c == "{":
            depth += 1
        elif c == "}":
            if depth == 0:
                break          # item 區塊結束；未收尾的殘料同引擎一樣丟棄
            depth -= 1
            seg_start = i + 1
        elif c == "," and depth == 0:
            parts = text[seg_start:i].split("=")
            if len(parts) >= 2:
                params[parts[0].strip().lower()] = parts[1].strip()
            seg_start = i + 1
    return params


# item 參數 → 引擎拿它拼出的翻譯鍵（42.22.2 反編譯）。參數名小寫（`Item.DoParam` 用 equalsIgnoreCase）。
#   DisplayCategory          → `IGUI_ItemCat_`+v（`ISInventoryPane.lua:2554`；`Item.java:2553-2554` 存 v.trim()）
#   clothingExtraSubmenu     → `ContextMenu_`+v（`ISInventoryPaneContextMenu.lua:4354`；`Item.java:2163`）
#   clothingItemExtraOption  → `ContextMenu_`+每個 `v.split(";")` 元素（同檔 :4361；`Item.java:2279-2282`，
#                              Java split 丟尾端空元素、元素不 trim）
#   CustomContextMenu        → `ContextMenu_`+v（`Item.java:1885`）
#   Tooltip                  → v 本身（`InventoryItem.java:1238`）
_SCRIPT_KEY_PARAMS: dict[str, tuple[str, bool]] = {   # 參數 → (鍵前綴, 是否以 ; 拆多值)
    "displaycategory": ("IGUI_ItemCat_", False),
    "clothingextrasubmenu": ("ContextMenu_", False),
    "clothingitemextraoption": ("ContextMenu_", True),
    "customcontextmenu": ("ContextMenu_", False),
    "tooltip": ("", False),
}


def _item_script_keys(params: dict[str, str]) -> set[str]:
    """item 參數表 → 引擎會查的翻譯鍵集。值為空或含換行（上游漏逗號，引擎拿到的是怪字串）不產生。"""
    keys: set[str] = set()
    for param, (prefix, multi) in _SCRIPT_KEY_PARAMS.items():
        v = params.get(param)
        if not v or "\n" in v or "\r" in v:
            continue
        for part in (v.split(";") if multi else (v,)):
            if part:
                keys.add(prefix + part)
    return keys


# `module X { … }` 的區塊邊界（EXTRACTOR_SCHEMA=9 起；11 起照引擎 token 切法，見 `_module_spans`）。
# 只有 item 需要它——物品名查表用完整 fullType，而配方名走 `Translator.getRecipeName(裸區塊名)`、
# 車輛名走 `IGUI_VehicleName<裸名>`，那些 kind 加前綴反而會讓 verify_dist [16] 的上游實據對不上。
#
# 名字的取法與 item 同源（`ScriptManager.CreateFromToken()`，`ScriptManager.java:1304-1330`）：
# `token.split("[{}]")[0].replace("module", "").trim()`。故**不剝 `//`**——`module Base // x`
# 的 module 名在引擎眼中真的是 `Base // x`，剝掉會產出偏離引擎的鍵，違反「module 名不可猜」。
# `/* */` 已由 `_mask_comments` 遮成空白，trim 自然吃掉。引擎的 `replace` 大小寫敏感且全域
# （`module my_module_x` 的名字是 `my__x`），這裡照做。
_BRACE_RE = re.compile(r"[{}]")

# 無法歸屬 module 的 item，其 key 用此前綴標記。**刻意不回退成裸名**：裸名混在
# fullType 裡會被 coverage 當成另一種鍵形處理，於是「module 解析漏判」與「該 item
# 真的不存在」兩件事無從區分，缺口再次隱形（正是 #221 的病）。前綴含 `?`，永不可能
# 與出貨鍵相符，故 coverage 只能把它計為「不可判定」並把 wid 列出來。
UNKNOWN_MODULE = "?"


def _module_spans(masked: str) -> list[tuple[int, int, str | None]]:
    """頂層 module 區塊的 `[(body 起點, body 終點, module 名)]`，照引擎的 token 切法。

    `ScriptParser.parseTokens()`（42.22.2 `ScriptParser.java:89-119`）只數大括號切頂層
    token、沒有行的概念；`ScriptManager.CreateFromToken()` 只收 trim 後以 `module` 開頭的
    token，名字＝第一個 `{` 之前的全部文字、全域 `replace("module", "")` 再 trim。所以標頭
    同一行 `{` 後接內容、`module` 單獨一行而名字在下一行、一行好幾個 module、`} module B {`
    都合法；`module` 前面有任何字（`dmodule`、`// note` 行、黏在前面的 `}`）整個區塊就不
    載入。以大括號配對界定範圍，同檔多 module 各自歸屬（#184 那個 mod 同檔就有 `module Base`
    與 `module FrockinSplendor`）。`//` 不是註解，裡面的大括號照算——和 `_top_level_item_decls`
    同一份大括號模型，引擎失準時這裡一起失準，不會拼出引擎沒有的 fullType。

    落單的 `}` 照引擎處理：它結束一個沒有大括號的 token；緊貼上一個 token 結尾時引擎從
    位置 1 起找、看不到它，那個 `}` 就黏在下一個 token 開頭。

    比引擎保守的兩處（記 None，item 落 `UNKNOWN_MODULE`，可見）：名字空白或 trim 後仍含
    換行（`module X⏎Something = 1,⏎{`：引擎照樣建出那個怪名字的 module，但它不會是出貨鍵）；
    沒收尾的區塊不給 span（引擎的 `parseTokens()` 在這種檔不會正常結束）。
    """
    spans: list[tuple[int, int, str | None]] = []
    depth = 0
    tok = 0       # 目前頂層 token 的起點
    first = -1    # 該 token 的第一個 `{`
    for m in _BRACE_RE.finditer(masked):
        i = m.start()
        if masked[i] == "{":
            if depth == 0:
                first = i
            depth += 1
            continue
        depth -= 1
        if depth > 0:
            continue
        if depth < 0:           # 落單 `}`
            depth = 0
            if i == tok:        # 緊貼上一個 token：引擎從位置 1 起找，這個 `}` 黏在下一個 token 開頭
                continue
        else:
            head = masked[tok:first].strip()
            if head.startswith("module"):
                name = head.replace("module", "").strip()
                spans.append((first + 1, i, name if name and "\n" not in name else None))
        tok, first = i + 1, -1
    return spans


def _iter_script_records(mod_dir: Path) -> list[tuple[str, str, str, str]]:
    """抽取所有 media/scripts/**/*.txt 的 item/recipe 區塊名（basic 正則、value=名本身）；
    item 區塊另抽 DisplayName 為獨立 record（script_item_dn）。

    EXTRACTOR_SCHEMA=5：掃全部 media/scripts 目錄、relpath 為 mod_dir 相對。
    同檔同名 item 重複定義時 DisplayName 取後者（PZ 後定義生效，同 translate .txt 慣例）。
    EXTRACTOR_SCHEMA=9：item 系列的 key 為完整 fullType `Module.Item`；其餘 kind 維持
    裸區塊名（見 `_module_spans` 上方註解）。EXTRACTOR_SCHEMA=11：module 歸屬改照引擎的
    token 切法（`_module_spans`）。EXTRACTOR_SCHEMA=12：item 參數拼出的翻譯鍵另出
    `script_key`（見 `_SCRIPT_KEY_PARAMS`）；同 fullType 重複定義取後者，檔內聯集排序後
    同鍵只一筆；module 解不出（`?.`，引擎不載入）不產生。
    """
    records: list[tuple[str, str, str, str]] = []
    # 引擎以 equalsIgnoreCase 找 media／scripts（ScriptManager.loadScripts →
    # ZomboidFileSystem.getCanonicalFile(File, String)）：`media/Scripts` 照樣載入。
    # 大小寫敏感的比對在 Linux runner 會把整批物品當成上游刪除（2026-10-10 #783 Frockin 系列）。
    script_dirs = [
        cand for cand in sorted(mod_dir.rglob("*"))
        if cand.name.lower() == "scripts" and cand.parent.name.lower() == "media"
        and cand.is_dir()
    ]
    for scripts_dir in script_dirs:
        for tf in sorted(scripts_dir.rglob("*.txt")):
            if tf.is_symlink():  # 跳過 symlink，避免逸出下載目錄
                continue
            try:
                text = tf.read_text(encoding="utf-8-sig", errors="replace")
            except OSError:
                continue
            rel = canon_relpath(tf.relative_to(mod_dir).as_posix())
            # 遮蔽 `/* */` 後再掃：註解掉的 item 區塊在引擎眼中不存在，抽出來會變成
            # 假缺口（見 `_mask_comments`）。等長遮蔽，offset 與行號都和原檔一一對應。
            masked = _mask_comments(text)
            lines = masked.splitlines()
            spans = _module_spans(masked)
            span_starts = [s for s, _, _ in spans]
            # 非 item 的區塊名維持逐行匹配——verify_dist [16] 以現行 `script_craftRecipe`
            # 集合為死鍵判定實據，放寬它的匹配會改變 gate 行為，屬另一件事。
            for i, line in enumerate(lines):
                m = _SCRIPT_LINE_RE.match(line)
                if not m or m.group(1) == "item":
                    continue
                kw, name, brace = m.group(1), m.group(2).strip(), m.group(3)
                if not name:  # `craftRecipe /* x */`：解不出區塊名，不能記成空鍵
                    continue
                if not brace:
                    nxt = next((ln.strip() for ln in lines[i + 1:] if ln.strip()), "")
                    if not nxt.startswith("{"):
                        continue
                records.append((f"script_{kw}", rel, name, name))
            # item 走**字元級**宣告掃描（`{` 同行或換行皆可）＋ comma-token 參數，
            # 與 ScriptParser.readBlock 的語意一致（見 `_ITEM_DECL_RE`／`_item_params`）。
            dn_map: dict[str, str] = {}
            key_map: dict[str, set[str]] = {}
            for start, body, name in _top_level_item_decls(masked):
                k = bisect.bisect_right(span_starts, start) - 1
                module = spans[k][2] if k >= 0 and start < spans[k][1] else None
                full = f"{module or UNKNOWN_MODULE}.{name}"
                records.append(("script_item", rel, full, full))
                params = _item_params(masked, body)
                dn = params.get("displayname") or None
                if dn is not None:
                    dn_map[full] = dn   # 同檔同名重複定義取後者（PZ 後定義生效）
                if module:
                    # shortcut: 後者整組覆蓋；引擎對同 fullType 是逐參數累加（Item 無 reset），
                    # 2026-12-10 本機 10,164 檔實測差異 0 檔，要改須 bump schema 重抽。
                    key_map[full] = _item_script_keys(params)
            for full, dn in dn_map.items():
                records.append(("script_item_dn", rel, full, dn))
            for key in sorted(set().union(*key_map.values())):
                records.append(("script_key", rel, key, key))
    return records



_LOS_KEY = "IGUI_LOS_L_"
_LUA_STRING_RE = re.compile(r'"((?:[^"\\\n]|\\.)*)"|\'((?:[^\'\\\n]|\\.)*)\'')
_LUA_ESCAPE_RE = re.compile(r"\\(\d{1,3}|.)")


def _los_hash_key(text: str) -> str:
    """`LOS.T(英文)` 查的鍵（Last Ones Standing `LOS_Core.lua`）；Kahlua 把字面值逐字截成低位元組。"""
    h = 5381
    for c in bytes(ord(c) & 0xFF for c in text).decode("utf-8", "replace"):
        h = (h * 33 + ord(c)) % 2147483648
    return f"{_LOS_KEY}{h}"


def _iter_los_hash_records(mod_dir: Path) -> list[tuple[str, str, str, str]]:
    """Last Ones Standing 的台詞：上游只在非英文檔寫 `IGUI_LOS_L_<雜湊>`，英文留在 Lua 當雜湊來源。

    只認「上游自己的翻譯檔有這個鍵、EN 檔沒有、Lua 字面值算得出同一個雜湊」三者都成立的，
    記成同一夾 EN/IG_UI.json 的 `translate_en`，讓 owner 衝突與上游改字都看得到。台詞開頭的
    `!`（粗話）`~`（文雅）是挑句用的標記，查表前會去掉。
    只有自帶這種鍵的 MOD 多出 record，故不 bump EXTRACTOR_SCHEMA（該 wid 已重抽基準）。
    """
    esc = {"n": "\n", "t": "\t", "r": "\r"}
    records: list[tuple[str, str, str, str]] = []
    for shared in sorted(mod_dir.rglob("Translate")):
        if shared.is_symlink() or not shared.is_dir():
            continue
        by_lang = {p.parent.name: p for p in shared.glob("*/IG_UI.json")}
        en = by_lang.pop("EN", None)
        want = {k for p in by_lang.values() if _LOS_KEY.encode() in p.read_bytes()
                for k in load_upstream_json(p)[0] if k.startswith(_LOS_KEY)}
        if en is not None:
            want -= set(load_upstream_json(en)[0])
        if not want:
            continue
        found: dict[str, str] = {}
        for lua in sorted(p for p in shared.parent.parent.rglob("*.lua") if p.is_file()):  # media/lua
            for m in _LUA_STRING_RE.finditer(lua.read_text(encoding="utf-8", errors="replace")):
                text = _LUA_ESCAPE_RE.sub(
                    lambda e: chr(int(e[1])) if e[1].isdecimal() else esc.get(e[1], e[1]),
                    m[1] if m[1] is not None else m[2])
                for t in (text, text[1:]) if text[:1] in ("!", "~") else (text,):
                    if (k := _los_hash_key(t)) in want:
                        found.setdefault(k, t)
        rel = canon_relpath((shared / "EN" / "IG_UI.json").relative_to(mod_dir).as_posix())
        records += [("translate_en", rel, k, found[k]) for k in sorted(found)]
    return records


def extract_corpus(mod_dir: Path, lang: str = "EN") -> list[tuple[str, str, str, str]]:
    """layer-A 語料：Translate/<lang> JSON/TXT + media/scripts 顯示名；MOD Lua 只取 LOS 雜湊鍵的英文。"""
    return (_iter_translate_records(mod_dir, lang) + _iter_script_records(mod_dir)
            + (_iter_los_hash_records(mod_dir) if lang == "EN" else []))


# MOD 的 Lua 直接讀自家 Translate 檔來回答的鍵前綴：本包的 JSON 蓋不進去，不進語料。
SELF_READ_KEYS = {
    # Umbrella PDA：整份複製 Survivor PDA 的文字再改人名（`zzz_UmbrellaOS_Lang.lua` 的 `isOurs`／
    # `getText`），照收會多出約 3,450 筆與 3826426915 的假 owner 衝突。
    "3848809191": ("UI_PRPGE_", "UI_RPG_", "Tooltip_RPGSkillTree_"),
    # Survivor PDA Orchestrator：`SPDO/Locale.lua` 的 `L.Code()` 只回 PTBR 或 EN。
    "3833288237": ("UI_PRPGE_SPDO_", "UI_PRPGE_Config_SPDO_", "UI_PRPGE_ConfigTip_SPDO_"),
}


def drop_self_read(
    wid: str, records: list[tuple[str, str, str, str]]
) -> list[tuple[str, str, str, str]]:
    prefixes = SELF_READ_KEYS.get(wid)
    if not prefixes:
        return records
    return [r for r in records if r[0] != "translate_en" or not r[2].startswith(prefixes)]


def extract_mod_ids(mod_dir: Path) -> list[str]:
    """下載內容中引擎可見的 mod ID（`mods/<root>/<分支>/mod.info` 的 `id=`）。

    分支取法同語料：`common` 與唯一最佳版本夾（`resolve_effective_branches`）；mod 根的
    `mod.info` 是 B41 遺留，B42 不認。名冊自動補登的項目不帶 mod ID，新進 MOD 只能從
    這裡取得，寫進 per-wid state 供 manifest 顯示。
    """
    infos = {
        f"mod_info|{p.relative_to(mod_dir).as_posix()}|id": p
        for p in mod_dir.rglob("mod.info") if p.is_file() and not p.is_symlink()
    }
    eff = resolve_effective_branches(infos)
    ids: set[str] = set()
    for rid, path in infos.items():
        parts = rid.split("|")[1].split("/")
        if len(parts) != 4 or parts[0] != "mods" or parts[2] not in eff.get(parts[1], set()):
            continue
        for line in path.read_text(encoding="utf-8", errors="replace").splitlines():
            key, sep, value = line.partition("=")
            if sep and key.strip() == "id" and value.strip():
                ids.add(value.strip())
    return sorted(ids)


def state_mod_ids(wids, state_dir: Path | None = None) -> dict[str, list[str]]:
    """只讀指定 wid 的 per-wid state 取 `mod_ids`（manifest 補顯示用，不載入全庫 records）。

    缺檔、壞檔或沒有該欄的 wid 一律略過：這只是顯示用的補值，不是任何 gate 的依據。
    """
    d = state_dir or EN_CORPUS_HASHES_DIR
    out: dict[str, list[str]] = {}
    for wid in wids:
        try:
            ids = load_json(d / f"{wid}.json").get("mod_ids")
        except (OSError, ValueError, AttributeError):
            continue
        if isinstance(ids, list) and ids and all(isinstance(i, str) and i for i in ids):
            out[wid] = ids
    return out


def records_to_map(records: list[tuple[str, str, str, str]]) -> dict[str, str]:
    """record 清單 → {record_id: value_hash}；record_id = kind|relpath|key。重複 ID 報錯不覆寫。"""
    out: dict[str, str] = {}
    for kind, relpath, key, value in records:
        rid = f"{kind}|{relpath}|{key}"
        vh = value_hash(value)
        if rid in out:
            if out[rid] == vh:  # 同值重複（如同名 script 區塊）無資訊損失，靜默折疊
                continue
            raise ValueError(f"重複 record ID 且值不同（拒絕覆寫，恐掩蓋上游變更）：{rid}")
        out[rid] = vh
    return out


def corpus_hash(records: list[tuple[str, str, str, str]]) -> str:
    """全語料標準化 hash：sort 後逐行 kind|relpath|key|value 串接 sha256。"""
    lines = sorted(f"{k}|{r}|{key}|{v}" for k, r, key, v in records)
    return hashlib.sha256("\n".join(lines).encode("utf-8")).hexdigest()


# ============================================================
# 只存雜湊的模組（名冊 `en_hash_only`：授權不准散布原文）
# ============================================================
# 公開的 repo、issue、artifact 只出現 rid 與雜湊。名冊與 per-wid state 各記一次 `en_hash_only`，
# 對不上就停：只靠名冊的話，標記被誤刪那天排程會把全文寫進 sources/en 推上 GitHub。
class HashOnlyPolicyError(Exception):
    """刻意不繼承 ValueError：逐模組的容錯會接走 ValueError 後繼續，這類錯必須讓整輪失敗。"""


_KEY_LIKE_RE = re.compile(r"[A-Za-z][A-Za-z0-9]*_[\w.\-]+", re.ASCII)
_HASH12_RE = re.compile(r"[0-9a-f]{12}")
_HASH_TOKEN = "⟨指紋 {}⟩"


def hash_only_records(
    records: list[tuple[str, str, str, str]]
) -> list[tuple[str, str, str, str]]:
    """把 `script_key` 裡不是翻譯鍵的 key（`Tooltip = 自由文字`）換成 `#<雜湊>`，rid 才能公開。"""
    from coverage_survey import target_file  # lazy：coverage_survey 反向 import tracker
    defined = {key for kind, _, key, _ in records if kind == "translate_en"}
    return [(kind, rel, f"#{value_hash(key)}", value)
            if kind == "script_key" and key not in defined
            and not (_KEY_LIKE_RE.fullmatch(key) and target_file("", key))
            else (kind, rel, key, value)
            for kind, rel, key, value in records]


def hash_only_shapes(records: list[tuple[str, str, str, str]]) -> dict[str, str]:
    """雜湊認不出、但判定缺口要用的兩種形狀：純空白、夾帶換行的壞 DisplayName。"""
    out: dict[str, str] = {}
    for kind, rel, key, value in records:
        if kind in TEXT_BEARING_KINDS and value and not value.strip():
            out[f"{kind}|{rel}|{key}"] = "blank"
        elif kind == "script_item_dn" and ("\n" in value or "\r" in value):
            out[f"{kind}|{rel}|{key}"] = "malformed"
    return out


def is_hash_token(value: object) -> bool:
    return isinstance(value, str) and value.startswith("⟨指紋 ")


def as_hash_token(value: str) -> str:
    """英文 → 只能比異同的代號；已是代號者原樣回（去掉壞形標記的換行）。"""
    return value.strip() if is_hash_token(value) else _HASH_TOKEN.format(value_hash(value))


def hash_only_mirror(state: dict) -> dict[str, str]:
    """只存雜湊的模組的替代鏡像：`{rid: 代號}`，讓缺口與 owner 比對照常運作。

    代號只能比異同，不是英文；會送譯或寫檔的地方要用 `is_hash_token` 擋掉。空字串、純空白、
    DisplayName 等於 item id 與壞形照原義還原，缺口判定才和有鏡像的模組一致。
    """
    shapes = state.get("en_shape") or {}
    empty = value_hash("")
    out: dict[str, str] = {}
    for rid, digest in state["records"].items():
        kind = rid.partition("|")[0]
        if kind not in TEXT_BEARING_KINDS:
            continue
        item_id = rid.rpartition("|")[2].rpartition(".")[2]
        if digest == empty:
            out[rid] = ""
        elif shapes.get(rid) == "blank":
            out[rid] = " "
        elif kind == "script_item_dn" and digest == value_hash(item_id):
            out[rid] = item_id
        else:
            out[rid] = _HASH_TOKEN.format(digest) + ("\n" if shapes.get(rid) == "malformed" else "")
    return out


_HASH_ONLY_FIELDS = {"corpus_hash", HASH_ONLY, "en_shape", "extractor_schema", "mod_ids", "records", "updated_at"}


def hash_only_state_problem(state: object) -> str | None:
    """state 不能當「只存雜湊」基準的理由；可用則 None。"""
    if not isinstance(state, dict) or state.get(HASH_ONLY) is not True:
        return f"state 沒有 `{HASH_ONLY}: true`"
    # schema 對不上時一般模組會靜默重建基準；這裡沒有英文可回頭比，那樣會吞掉變更
    if state.get("extractor_schema") != EXTRACTOR_SCHEMA:
        return f"extractor_schema 不是現行的 {EXTRACTOR_SCHEMA}"
    records, shapes = state.get("records"), state.get("en_shape", {})
    if (not isinstance(records, dict) or not isinstance(shapes, dict)
            or not re.fullmatch(r"[0-9a-f]{64}", str(state.get("corpus_hash")))):
        return "state 缺 records、corpus_hash，或 en_shape 壞形"
    if not shapes.keys() <= records.keys() or not set(shapes.values()) <= {"blank", "malformed"}:
        return "en_shape 有認不得的項目"
    if extra := state.keys() - _HASH_ONLY_FIELDS:  # 多出來的欄位可能夾帶英文
        return f"有認不得的欄位（{len(extra)} 個）"
    for rid, digest in records.items():
        parts = rid.split("|", 2)
        if (len(parts) != 3 or not all(parts) or parts[0] not in CURRENT_EXTRACTOR_KINDS
                or not isinstance(digest, str) or not _HASH12_RE.fullmatch(digest)):
            return "records 有壞損的 rid 或雜湊"
    if not any(rid.partition("|")[0] in TEXT_BEARING_KINDS for rid in records):
        return "records 沒有任何文字的雜湊"
    return None


def load_hash_only(wid: str) -> dict | None:
    """該 wid 的 state，但只限可用的「只存雜湊」基準；其餘（一般模組、缺檔、壞檔）回 None。"""
    try:
        state = load_json(EN_CORPUS_HASHES_DIR / f"{wid}.json")
    except (OSError, ValueError):
        return None
    return state if hash_only_state_problem(state) is None else None


def hash_only_required(mods_dir: Path) -> set[str]:
    """已經有譯文目錄的只存雜湊模組：全庫工具少了它們的基準，結果就不可信。"""
    return {wid for wid, entry in load_mod_registry(REGISTRY_JSON).items()
            if entry.get(HASH_ONLY) and entry["status"] == "active" and (mods_dir / wid).is_dir()}


def check_hash_only(corpus_state: dict, tracked) -> set[str]:
    """名冊 ↔ state ↔ `sources/en` 三方核對；不一致擲 HashOnlyPolicyError，通過回標了的 wid。

    逐一看**全部** state，不只看本輪有變的：標記被刪、條目被刪、改成 retired 都要抓到。
    `tracked`＝這一輪必須有基準的 wid；標了、在裡面、卻沒有 state 就是失敗，不靜默首建
    （首建只走本機 `backfill-en --only <wid>`）。
    """
    mods = corpus_state.get("mods", {})
    flagged = hash_only_wids(REGISTRY_JSON)
    marked = {wid for wid, st in mods.items() if isinstance(st, dict) and HASH_ONLY in st}
    problems: list[str] = []
    for wid in sorted(flagged | marked):
        leaked = sorted(p.name for p in EN_TEXT_DIR.glob(f"{wid}.json*"))
        if leaked:
            problems.append(f"{wid}：授權不准散布原文，不得有英文底稿 sources/en/{leaked[0]}（刪掉它）")
        if wid not in flagged:
            problems.append(f"{wid}：state 標了 `{HASH_ONLY}`，名冊卻沒有（補回名冊的標記；"
                            "確定可以公開原文才刪掉這份 state 重建）")
        elif wid == AS1_WORKSHOP_ID:
            problems.append(f"{wid}：As1 包不適用 `{HASH_ONLY}`")
        elif wid in mods:
            if why := hash_only_state_problem(mods[wid]):
                problems.append(f"{wid}：名冊標了 `{HASH_ONLY}`，但{why}"
                                "（刪掉這份 state，再用 `backfill-en --only` 重建）")
        elif wid in tracked:
            problems.append(f"{wid}：名冊標了 `{HASH_ONLY}`，卻沒有雜湊基準"
                            "（本機跑 `tracker.py backfill-en --only` 建立）")
    if problems:
        raise HashOnlyPolicyError("只存雜湊的模組設定不一致：\n  " + "\n  ".join(problems))
    return flagged


def guard_hash_only_updates(corpus_state: dict, corpus_updates: dict, en_texts: dict | None) -> None:
    """寫 artifact、開 issue、落盤之前：英文不得夾帶，標記不得單邊增減。"""
    flagged = hash_only_wids(REGISTRY_JSON)
    mods = corpus_state.get("mods", {})
    bad = flagged & set(en_texts or {})
    for wid, state in corpus_updates.items():
        old = mods.get(wid)
        was = isinstance(old, dict) and HASH_ONLY in old
        if ((HASH_ONLY in state) != (wid in flagged) or (was and wid not in flagged)
                or (wid in flagged and hash_only_state_problem(state))):
            bad.add(wid)
    if bad:
        raise HashOnlyPolicyError(
            f"拒絕輸出：{'、'.join(sorted(bad))} 夾帶英文、基準壞形，或 `{HASH_ONLY}` 標記和名冊不一致")


def hash_only_leaks(entries) -> list[str]:
    """`(檔名, 鍵, 英文)` 之中，英文正好是只存雜湊的模組原句者，回 `檔名|鍵`（不含英文）。

    擋的是把這類英文寫進 `own_translations.json`、`owner_variants.json` 這種公開真相檔。
    別的公開模組也用同一鍵同一句時不算（那份英文本來就公開）。
    """
    from coverage_survey import target_file  # lazy：coverage_survey 反向 import tracker

    def index(states) -> dict[tuple[str, str], set[str]]:
        out: dict[tuple[str, str], set[str]] = {}
        for state in states:
            for rid, digest in state["records"].items():
                kind, _, rest = rid.partition("|")
                rel, _, key = rest.partition("|")
                if kind in TEXT_BEARING_KINDS:
                    stem = _key_stem(rel.rpartition("/")[2])
                    tgt = "ItemName" if kind == "script_item_dn" else target_file(stem, key) or stem
                    out.setdefault((tgt, key), set()).add(digest)
        return out

    corpus_state = load_corpus_hashes()
    mods = corpus_state["mods"]
    flagged = check_hash_only(corpus_state, {wid for wid, entry in load_mod_registry(REGISTRY_JSON).items()
                                             if entry["status"] == "active"})
    protected = index(mods[wid] for wid in flagged if wid in mods)
    hits = [(fname, (fname.removesuffix(".json"), key), value_hash(en)) for fname, key, en in entries
            if value_hash(en) in protected.get((fname.removesuffix(".json"), key), ())]
    if hits:
        public = index(st for st in mods.values()
                       if HASH_ONLY not in st and isinstance(st.get("records"), dict))
        hits = [h for h in hits if h[2] not in public.get(h[1], ())]
    return [f"{fname}|{ident[1]}" for fname, ident, _ in hits]


def diff_corpus(
    old_map: dict[str, str], new_records: list[tuple[str, str, str, str]]
) -> dict[str, list[str]]:
    """比對 baseline record_map vs 新 records，分類新增/刪除/修改（回 record_id 清單）。"""
    new_map = records_to_map(new_records)
    added = sorted(set(new_map) - set(old_map))
    removed = sorted(set(old_map) - set(new_map))
    modified = sorted(rid for rid in set(old_map) & set(new_map) if old_map[rid] != new_map[rid])
    return {"added": added, "removed": removed, "modified": modified}


def rid_file_key(record_id: str) -> str:
    """由 record_id（kind|relpath|key）取出 attribution 比對鍵『檔名|鍵』（basename|key）。"""
    parts = record_id.split("|", 2)
    if len(parts) < 3:
        return record_id
    _kind, relpath, key = parts
    return f"{Path(relpath).name}|{key}"


# ============================================================
# layer-B：As1 CN 樹 vs 本 repo sources/ 現況
# ============================================================
def _merge_cn_maps(records: list[tuple[str, str, str, str]]) -> dict[str, dict[str, str]]:
    """把 CN records 併成 {檔名: {鍵: 值}}（多來源同鍵同值靜默；此處僅供比對）。"""
    merged: dict[str, dict[str, str]] = {}
    for _kind, relpath, key, value in records:
        merged.setdefault(Path(relpath).name, {})[key] = value
    return merged


def _is_own_mod(mod_dir: Path) -> bool:
    """metadata.json 標 origin=='own' 的原創翻譯 mod（非 As1 衍生）。

    無法判別（metadata 缺失/壞損）時 fail-closed：own CN 一旦誤入 layer-B
    基準會被假報為 As1 removed，寧可中止也不可降級成 As1 來源。
    """
    meta = mod_dir / "metadata.json"
    if not meta.is_file():
        raise SystemExit(f"{mod_dir} 缺 metadata.json，無法判別 As1/own 來源（layer-B 基準需明確歸類）")
    try:
        return json.loads(meta.read_text(encoding="utf-8-sig")).get("origin") == "own"
    except (OSError, json.JSONDecodeError) as exc:
        raise SystemExit(f"無法解析 {meta}：{exc}") from exc


def read_repo_sources_cn() -> list[tuple[str, str, str, str]]:
    """讀本 repo sources/mods/*/CN + sources/_unsorted/CN 的 CN 語料（layer-B 基準）。

    origin=='own' 的原創 mod 不屬 As1 語料，納入會使 layer-B 恆報 removed，跳過。
    """
    records: list[tuple[str, str, str, str]] = []
    cn_dirs: list[Path] = []
    mods_dir = SOURCES / "mods"
    if mods_dir.is_dir():
        for mod_dir in sorted(mods_dir.iterdir()):
            if _is_own_mod(mod_dir):
                continue
            cn = mod_dir / "CN"
            if cn.is_dir():
                cn_dirs.append(cn)
    unsorted = SOURCES / "_unsorted" / "CN"
    if unsorted.is_dir():
        cn_dirs.append(unsorted)
    for cn in cn_dirs:
        for jf in sorted(cn.glob("*.json")):
            try:
                data = load_json(jf)
            except (json.JSONDecodeError, OSError) as exc:
                print(f"  ⚠️ 壞 JSON 跳過：{jf}（{exc}）", file=sys.stderr)
                continue
            for key in sorted(data):
                records.append(("translate_cn", jf.name, key, str(data[key])))
    return records


def diff_layer_b(
    new_as1_records: list[tuple[str, str, str, str]],
    repo_records: list[tuple[str, str, str, str]],
) -> dict:
    """As1 新 CN 樹 vs repo sources 現況；回 {has_diff, added, removed, modified 計數 + 樣本}。"""
    new_merged = _merge_cn_maps(new_as1_records)
    repo_merged = _merge_cn_maps(repo_records)
    added: list[str] = []
    removed: list[str] = []
    modified: list[str] = []
    all_files = sorted(set(new_merged) | set(repo_merged))
    for fname in all_files:
        nf = new_merged.get(fname, {})
        rf = repo_merged.get(fname, {})
        for key in set(nf) - set(rf):
            added.append(f"{fname}|{key}")
        for key in set(rf) - set(nf):
            removed.append(f"{fname}|{key}")
        for key in set(nf) & set(rf):
            if nf[key] != rf[key]:
                modified.append(f"{fname}|{key}")
    has_diff = bool(added or removed or modified)
    return {
        "has_diff": has_diff,
        "added": sorted(added),
        "removed": sorted(removed),
        "modified": sorted(modified),
    }


# ============================================================
# downloader module（steamcmd wrapper + 裁剪）；僅真實模式執行，self-test 以 mock 取代
# ============================================================
# steamcmd 成功時輸出此訊號；缺此訊號一律視為失敗（防偽成功）
STEAMCMD_SUCCESS_SIGNAL = "Success. Downloaded item"


def _tracker_scratch_roots() -> list[Path]:
    """允許 steamcmd 下載/裁剪/刪除的根目錄白名單（防 trim_download 誤刪 Steam library）。"""
    return [
        (TRACKER_STATE / "_dl").resolve(),
        (Path(tempfile.gettempdir()) / "modlangfor42-tracker").resolve(),
    ]


def _within_scratch(path: Path) -> bool:
    """path 是否位於（或等於）任一 tracker 專屬 scratch root 之下。"""
    resolved = path.resolve()
    for root in _tracker_scratch_roots():
        try:
            resolved.relative_to(root)
            return True
        except ValueError:
            continue
    return False


def resolve_install_dir(raw: str | None) -> Path:
    """解析並限制 --install-dir：必須位於 tracker 專屬 scratch root 內，外部路徑直接拒絕退出。"""
    install_dir = (Path(raw).resolve() if raw else (TRACKER_STATE / "_dl").resolve())
    if not _within_scratch(install_dir):
        print(
            "❌ --install-dir 必須位於 tracker 專屬目錄內"
            "（repo tracker-state/_dl 或系統 temp/modlangfor42-tracker）；"
            f"外部路徑遭拒：{install_dir}",
            file=sys.stderr,
        )
        sys.exit(1)
    return install_dir


def steamcmd_download(
    workshop_id: str, steamcmd: Path, install_dir: Path
) -> Path | None:
    """steamcmd 匿名下載單一 Workshop 物品。防偽成功：rc==0＋成功訊號＋目錄非空缺一不可 → 否則 None。"""
    # workshop_id 進 argv 前檢核純數字，杜絕注入 steamcmd 命令
    if not workshop_id.isdigit():
        print(f"  ⚠️ 非法 workshop_id（非純數字），跳過：{workshop_id!r}", file=sys.stderr)
        return None
    content = install_dir / "steamapps" / "workshop" / "content" / STEAM_APPID / workshop_id
    # 下載前安全清除舊內容（僅限 tracker scratch root 內），避免上一輪殘檔偽裝成功
    if content.exists():
        if not _within_scratch(content):
            print(f"  ⚠️ content 目錄不在 tracker scratch root 內，拒絕清除：{content}", file=sys.stderr)
            return None
        shutil.rmtree(content, ignore_errors=True)
    cmd = [
        str(steamcmd),
        "+force_install_dir",
        str(install_dir),
        "+login",
        "anonymous",
        "+workshop_download_item",
        STEAM_APPID,
        workshop_id,
        "+quit",
    ]
    # 匿名下載三種失敗模式，皆以原地重試（最多 3 次）處理：
    #   1. workshop manifest（ACF）連續下載後毒化 → 之後所有物品固定 Failure（實測換新目錄立即成功）
    #      → 重試前刪 ACF 讓 steamcmd 重建，內容檔不受影響。
    #   2. 大型物品逾時斷線 → steamcmd 於 downloads/ staging 續傳。
    #   3. steamcmd 卡住超過 1800 秒 → subprocess.run 先殺掉它再丟 TimeoutExpired：算本次失敗，
    #      不往外丟（排程 run 的 _diff_changed 不接例外，一個 MOD 卡住會中止整輪）。
    acf = install_dir / "steamapps" / "workshop" / f"appworkshop_{STEAM_APPID}.acf"
    for attempt in range(1, 4):
        try:
            proc = subprocess.run(cmd, capture_output=True, text=True, timeout=1800)
        except subprocess.TimeoutExpired:
            proc = None
        # 三項全過才算成功；任一不滿足視為本次失敗（steamcmd rc 不可靠，故三重把關）
        if (
            proc is not None
            and proc.returncode == 0
            and STEAMCMD_SUCCESS_SIGNAL in proc.stdout + proc.stderr
            and content.is_dir()
            and any(content.iterdir())
        ):
            return content
        if attempt < 3:
            if acf.exists() and _within_scratch(acf):
                acf.unlink(missing_ok=True)
            print(f"  …{workshop_id} 第 {attempt} 次未完成，清 ACF 後重試", file=sys.stderr)
            time.sleep(5)
    return None


def trim_download(item_dir: Path) -> None:
    """裁剪：保留 Translate、media/scripts、mod.info 與既有 Lua 路徑，其餘刪除。

    `*.lua` 只供 `_iter_los_hash_records` 對回 LOS 雜湊鍵的英文，其餘 Lua 不形成 corpus
    record 或變更訊號（schema 10）。`mod.info` 供 `extract_mod_ids` 取 mod ID。
    """

    def keep(path: Path) -> bool:
        parts = path.parts
        lower = [p.lower() for p in parts]
        return (
            "Translate" in parts
            or ("media" in lower and "scripts" in lower)  # 大小寫同 _iter_script_records
            or path.suffix.lower() == ".lua"
            or path.name == "mod.info"
        )

    for f in list(item_dir.rglob("*")):
        if f.is_file() and not keep(f):
            f.unlink(missing_ok=True)
    # 清空目錄由下而上移除
    for d in sorted(item_dir.rglob("*"), key=lambda p: len(p.parts), reverse=True):
        if d.is_dir() and not any(d.iterdir()):
            d.rmdir()


# ============================================================
# issue 冪等（gh 客戶端可注入；real 走 gh CLI，self-test 走記憶體 fake）
# ============================================================
class GhClient:
    """真實 GitHub CLI 客戶端（GITHUB_TOKEN 由環境提供）。"""

    def list_tracker_issues(self) -> list[dict]:
        """列出全部 open『tracker』label issue（gh api --paginate 突破 1000 上限）。
        失敗即 raise 中止本輪 → state 不推進、下輪自癒（fail-closed，避免漏索引誤開重複 issue）。"""
        proc = subprocess.run(
            [
                "gh", "api", "--paginate",
                f"repos/:owner/:repo/issues?labels={ISSUE_LABEL}&state=open",
                "--jq", ".[] | {number, body, title}",
            ],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0:
            raise RuntimeError(
                f"gh api 列 tracker issue 失敗（中止本輪，state 未推進下輪自癒）：{proc.stderr.strip()}"
            )
        # --jq `.[] | {...}` 逐行輸出 JSON 物件（非陣列），逐行 parse
        issues: list[dict] = []
        for line in proc.stdout.splitlines():
            s = line.strip()
            if s:
                issues.append(json.loads(s))
        return issues

    def ensure_label(self) -> None:
        """確保『tracker』label 存在（冪等）。缺 label 時 create_issue 會直接失敗
        （實案：首次真實 issue 於 CI 撞 could not add label: 'tracker' not found）。"""
        proc = subprocess.run(
            [
                "gh", "label", "create", ISSUE_LABEL,
                "--description", "上游追蹤器自動 issue（待同步/可能過時/已下架）",
                "--color", "1D76DB",
            ],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0 and "already exists" not in (proc.stderr + proc.stdout):
            raise RuntimeError(f"gh label create 失敗：{proc.stderr}")

    def create_issue(self, title: str, body: str) -> int:
        proc = subprocess.run(
            ["gh", "issue", "create", "--label", ISSUE_LABEL, "--title", title, "--body", body],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT),
        )
        if proc.returncode != 0:
            raise RuntimeError(f"gh issue create 失敗：{proc.stderr}")
        m = re.search(r"/issues/(\d+)", proc.stdout)
        return int(m.group(1)) if m else -1

    def add_comment(self, number: int, body: str) -> None:
        subprocess.run(
            ["gh", "issue", "comment", str(number), "--body", body],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT), check=True,
        )

    def update_body(self, number: int, body: str) -> None:
        subprocess.run(
            ["gh", "issue", "edit", str(number), "--body", body],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT), check=True,
        )

    def close_issue(self, number: int, comment: str) -> None:
        subprocess.run(
            ["gh", "issue", "close", str(number), "--comment", comment],
            capture_output=True, text=True, cwd=str(PROJECT_ROOT), check=True,
        )


def index_issues(issues: list[dict]) -> dict[tuple[str, str], dict]:
    """由 open issue 清單建索引：key=(類型, workshop_id) → {number, hash, body}。"""
    index: dict[tuple[str, str], dict] = {}
    for issue in issues:
        for issue_type, wid, content_hash in parse_markers(issue.get("body", "")):
            index[(issue_type, wid)] = {
                "number": issue["number"],
                "hash": content_hash,
                "body": issue.get("body", ""),
            }
    return index


def apply_issue_plan(
    plan: dict, index: dict[tuple[str, str], dict], gh: GhClient, *, dry_run: bool
) -> str:
    """依 (類型,id) 索引決定 skip / comment / new。回傳實際動作。"""
    ident = (plan["type"], plan["workshop_id"])
    existing = index.get(ident)
    if existing is None:
        action = "new"
    elif existing["hash"] == plan["content_hash"]:
        action = "skip"  # 同 (類型,id) 同 hash → 無事
    else:
        action = "comment"  # 同 (類型,id) 新 hash → 追加 comment + 更新 body 摘要

    if dry_run:
        return action  # dry-run：只回傳計畫動作，不呼叫 gh

    if action == "new":
        number = gh.create_issue(plan["title"], plan["body"])
        index[ident] = {"number": number, "hash": plan["content_hash"], "body": plan["body"]}
    elif action == "comment":
        gh.add_comment(existing["number"], plan["comment"])
        gh.update_body(existing["number"], plan["body"])
        index[ident] = {"number": existing["number"], "hash": plan["content_hash"], "body": plan["body"]}
    return action


# ============================================================
# git commit 重試（可注入 runner；供 self-test 情境 6 mock 併發 fetch-rebase）
# ============================================================
GitRunner = Callable[[list[str]], tuple[int, str, str]]


def _real_git(args: list[str]) -> tuple[int, str, str]:
    proc = subprocess.run(["git", *args], capture_output=True, text=True, cwd=str(PROJECT_ROOT))
    return proc.returncode, proc.stdout, proc.stderr


# commit_state_with_retry 回傳狀態（呼叫端據此區分「無變更」與「失敗」）
COMMIT_OK = "committed"
COMMIT_NOCHANGE = "nochange"
COMMIT_FAILED = "failed"


def _is_non_fast_forward(stderr: str) -> bool:
    """push 失敗是否為 non-fast-forward（他跑先推）；僅此情形值得 rebase 重推。"""
    s = stderr.lower()
    return "non-fast-forward" in s or "rejected" in s or "fetch first" in s


# SUPPORTED_MODS.md／README 支援清單摘要是 manifest 的生成物，而其輸入之一正是本追蹤器
# 每日刷新的 `sources/en/**`：「覆寫本體」欄由 `build_mod.vanilla_override_counts()` 拿
# `sources/en/<wid>.json`（濾有效分支、只算 translate_en）對 `vanilla_keys.json` 的
# `scoped_keys` 取交集算出。排程刷了 EN 鏡像卻不重跑 manifest，生成物就靜默過期，
# 而 build／verify／lint **沒有任何一道驗生成物新鮮度**。
# 實例：c8f5064 讓 Hephas 那列停在 `—`（正確值 `⚠️ ≥3`，該 mod 的 B42 分支由 legacy
# `_EN.txt` 換成 `.json`，三個撞本體的 `UI_prof_*` 首次進入有效集）錯了一整天而三道 gate
# 全綠；AGENTS.md 另記載 cfcf3d8 同款前例（鍵數錯一整天）。
# 故 state commit 前一併重生，並與 state 進**同一個 commit** 保持原子性。
# `STEAM_DESCRIPTION.md`（模組數）與 `MOD/**/workshop.txt`（description 區塊）自
# 2026-08-25 起也由 manifest 同步——它們同樣會靜默過期（`470+` 停在 458+13 的年代、
# 實際已 564，1.18.0 同步 As1 v3.7.1 那次漏更新）。**必須一起進 pathspec**：漏了就會
# 讓排程重生後的變更留在工作區未 commit，下一個操作者看到髒工作區、或被 `git restore`
# 連帶清掉而永遠同步不上。
# `OWNER_CONFLICTS.md` 自 2026-09-27 起公開列出**尚未裁決**的衝突，而那一節由 census
# （tracker state＋`sources/en`）算出，每次上游更新都可能變動；不隨 state 重生，
# CI 的 `--owner-report-check` 就會在排程 commit 後轉紅。`sources/owner_conflicts.tsv`
# （2026-10-23 起，衝突提醒的資料來源）由同一次 `--owner-report` 生成，理由相同。
MANIFEST_OUTPUTS = ("SUPPORTED_MODS.md", "README.md", "STEAM_DESCRIPTION.md",
                    "MOD/MinidoracatModLangFor42/workshop.txt", "OWNER_CONFLICTS.md",
                    "sources/owner_conflicts.tsv")


def refresh_manifest() -> tuple[bool, dict | None]:
    """重生 manifest 生成物與 `OWNER_CONFLICTS.md`。回傳 (是否成功, 可信的 owner 報告或 None)。

    失敗**不阻斷** state commit——追蹤器停止推進的代價（issue 不再開、上游變更漏偵測）
    遠大於生成物晚一輪同步，且 state 推進本身是自癒的。呼叫端改以非零退出碼讓 CI 轉紅。
    owner 報告在裁決過時時也非零退出，但那是待人工裁決、不是故障（見 `owner_report_verdict`）：
    不算失敗，改由呼叫端 `sync_decision_issue` 開成 issue。
    """
    scripts = PROJECT_ROOT / "scripts"

    def run(cmd: list[str]) -> subprocess.CompletedProcess:
        return subprocess.run(cmd, capture_output=True, text=True, cwd=str(PROJECT_ROOT))

    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "owner-report.json"
        manifest = run([sys.executable, str(scripts / "build_mod.py"), "manifest"])
        owner = run([sys.executable, str(scripts / "prep_mod_strings.py"), "--owner-report",
                     "--out", str(out)])
        try:
            report = owner_report_verdict(owner.returncode, load_json(out))
        except (OSError, ValueError):
            report = None
    ok = True
    for proc, failed in ((manifest, manifest.returncode != 0), (owner, report is None)):
        if failed:
            detail = (proc.stderr or proc.stdout or "").strip()[-500:]
            print(f"  ⚠️ {Path(proc.args[1]).name} 重生失敗（rc={proc.returncode}）：{detail}",
                  file=sys.stderr)
            ok = False
    return ok, report


def owner_report_verdict(rc: int, report: object) -> dict | None:
    """判讀 `prep_mod_strings.py --owner-report` 的 artifact；可信時回報告，否則 None。

    裁決過時會讓 rc=1，但只要 `_unchecked` 全數也列在 `_stale_decisions`（unship 裁決過時在
    check mode 兩邊都記），報告仍可信。其餘 `_unchecked` 是 census 盲區：少一個 owner 也會讓
    簽名不符，過時清單本身不可信，回 None——不得據此開／關 issue。
    """
    try:
        stale, unchecked = report["_stale_decisions"], report["_unchecked"]
        if not (isinstance(stale, list) and isinstance(unchecked, list)
                and isinstance(report["_owner_conflicts_other"], dict)):
            return None
        if rc != 0 and (not stale or set(unchecked) - set(stale)):
            return None
    except (KeyError, TypeError):
        return None
    return report


def build_decision_plan(report: dict, index: dict[tuple[str, str], dict]) -> dict | None:
    """依 owner 報告的 `_stale_decisions` 組全庫單張『裁決過時』issue plan；無過時回 None。

    content_hash 只取過時清單：清單不變即 skip，不因關聯 issue 開關而洗留言。
    """
    stale = report["_stale_decisions"]
    if not stale:
        return None
    others = report["_owner_conflicts_other"]
    # 訊息格式 `<落點檔|鍵>：<原因>`；owner＝`{wid}/{root}`，連到該 wid 開著的追蹤 issue
    wids = {o.partition("/")[0] for m in stale for o in others.get(m.partition("：")[0], {})}
    related = sorted({index[(t, w)]["number"] for w in wids
                      for t in (ISSUE_TYPE_STALE, ISSUE_TYPE_REMOVED) if (t, w) in index})
    content_hash = hashlib.sha256("\n".join(sorted(stale)).encode("utf-8")).hexdigest()
    body = "\n".join([
        make_marker(ISSUE_TYPE_DECISION, DECISION_ISSUE_ID, content_hash),
        f"## owner 衝突裁決過時（{len(stale)} 條）",
        "",
        "下列多 owner 共用鍵的裁決或條件譯文已不成立（owner 增減、上游改值或出貨錨點漂移），需要重新裁決：",
        "",
        "```text",
        *(_neutralize_markers(m).replace("```", "ˋˋˋ") for m in stale),
        "```",
        "",
        f"相關 owner 開著的追蹤 issue：{'、'.join(f'#{n}' for n in related) or '無'}",
        "",
        "處理：逐鍵確認現行譯文對每個 owner 是否仍成立（owner 與上游英文見 `OWNER_CONFLICTS.md`），"
        "更新 `sources/owner_conflict_decisions.json` 的 `signature`／`reason`（unship 另含 "
        "`sources/unshipped_keys.json` 的 `owner_signature`），再跑 "
        "`uv run scripts/prep_mod_strings.py --owner-report`。",
        "",
        "訊息寫「條件譯文過時」或「條件譯文分組與 census 不符」者改 `sources/owner_variants.json`："
        "依現行 owner 與上游英文重新分組、重譯該組 `ch`／`cn`，更新 `signature`（規則見 "
        "`.claude/skills/modlang-dev/references/variants.md`）。新分組與新簽名在 "
        "`uv run scripts/prep_mod_strings.py --check-decisions --out <tmp>` 輸出的 `_stale_variants`；"
        "改完重跑同一指令確認不再列出。"
        "清單清空後追蹤器自動關閉本 issue。",
    ])
    return {
        "type": ISSUE_TYPE_DECISION,
        "workshop_id": DECISION_ISSUE_ID,
        "content_hash": content_hash,
        "title": "[裁決過時] owner 衝突裁決需要重新裁決",
        "body": body,
        "comment": f"過時裁決清單有變動（現為 {len(stale)} 條），詳見更新後的內文。",
    }


def sync_decision_issue(report: dict, index: dict[tuple[str, str], dict], gh) -> bool:
    """依 owner 報告冪等開／更／關『裁決過時』issue。gh 失敗回 False、不拋出（state 已提交）。"""
    ident = (ISSUE_TYPE_DECISION, DECISION_ISSUE_ID)
    plan = build_decision_plan(report, index)
    try:
        if plan is None:
            existing = index.pop(ident, None)
            if existing is None:
                return True
            gh.close_issue(existing["number"], "owner 報告已無過時裁決，自動關閉。")
            action = "close"
        else:
            if ident not in index:
                gh.ensure_label()
            action = apply_issue_plan(plan, index, gh, dry_run=False)
    except (RuntimeError, subprocess.CalledProcessError) as exc:
        print(f"  ⚠️ 裁決過時 issue 同步失敗：{exc}", file=sys.stderr)
        return False
    print(f"  issue {ISSUE_TYPE_DECISION}/{DECISION_ISSUE_ID} → {action}"
          f"（過時裁決 {len(report['_stale_decisions'])} 條）")
    return True


def state_add_paths() -> list[str]:
    """state commit 的 pathspec（追蹤器狀態＋EN 鏡像＋manifest 生成物）。

    生產與 self-test 情境 6b 共用同一份，避免兩邊各自維護而漂移。
    """
    return [
        str(TIMESTAMPS_JSON.relative_to(PROJECT_ROOT)),
        str(EN_CORPUS_HASHES_DIR.relative_to(PROJECT_ROOT)),
        str(EN_TEXT_DIR.relative_to(PROJECT_ROOT)),
        *MANIFEST_OUTPUTS,
    ]


def commit_state_with_retry(
    add_paths: list[str],
    message: str,
    *,
    branch: str | None = None,
    max_retries: int = 3,
    git: GitRunner = _real_git,
    sleep: Callable[[float], None] = time.sleep,
) -> str:
    """add → commit → (fetch → rebase → push) 全鏈 rc 檢查。
    rebase 失敗立即 abort；只對 non-fast-forward push 重試。回傳 COMMIT_OK / NOCHANGE / FAILED。"""
    if branch is None:
        branch = os.environ.get("TRACKER_BRANCH") or "main"
    rc, _out, err = git(["add", *add_paths])
    if rc != 0:
        print(f"  ⚠️ git add 失敗：{err.strip()}", file=sys.stderr)
        return COMMIT_FAILED
    rc, _out, _err = git(["diff", "--cached", "--quiet"])
    if rc == 0:
        return COMMIT_NOCHANGE  # 無 staged 變更（故不能靠 commit 當活動來源）
    rc, _out, err = git(["commit", "-m", message])
    if rc != 0:
        print(f"  ⚠️ git commit 失敗：{err.strip()}", file=sys.stderr)
        return COMMIT_FAILED
    for attempt in range(max_retries + 1):
        rc, _out, err = git(["fetch", "origin", branch])
        if rc != 0:
            print(f"  ⚠️ git fetch 失敗：{err.strip()}", file=sys.stderr)
            return COMMIT_FAILED
        rc, _out, err = git(["rebase", f"origin/{branch}"])
        if rc != 0:
            print(f"  ⚠️ git rebase 失敗，abort 復原：{err.strip()}", file=sys.stderr)
            git(["rebase", "--abort"])
            return COMMIT_FAILED
        prc, _po, perr = git(["push", "origin", f"HEAD:{branch}"])
        if prc == 0:
            return COMMIT_OK
        if not _is_non_fast_forward(perr):
            print(f"  ⚠️ git push 失敗（非 non-fast-forward，不重試）：{perr.strip()}", file=sys.stderr)
            return COMMIT_FAILED
        if attempt < max_retries:
            sleep(1.0 + random.uniform(0.0, 0.5))
    print("  ⚠️ git push 重試耗盡仍為 non-fast-forward。", file=sys.stderr)
    return COMMIT_FAILED


# ============================================================
# 業務流程：分類變更 / 診斷 diff / 產出 issue plan
# ============================================================
def classify_changes(
    ids: list[str], details: dict[str, dict], ts: dict
) -> tuple[list[str], list[str], list[str], dict[str, dict]]:
    """回傳 (時間戳變動需下載的 ids, 已下架 ids, 本輪新下架 ids, 每 id 的 meta 更新)。"""
    items = ts.get("items", {})
    changed: list[str] = []
    removed: list[str] = []
    newly_removed: list[str] = []
    meta: dict[str, dict] = {}
    for wid in ids:
        prev = items.get(wid, {})
        entry = {
            "last_attempt": now_iso(),
            "last_success": prev.get("last_success"),
            "time_updated": prev.get("time_updated"),
            "removed": prev.get("removed", False),
            "removed_at": prev.get("removed_at"),
        }
        detail = details.get(wid)
        if detail is None:
            meta[wid] = entry  # 查無回應：僅記 last_attempt
            continue
        result = int(detail.get("result", 0))
        entry["last_result"] = result  # 記錄本輪 API result 供診斷
        if result == RESULT_NOT_FOUND:
            if not prev.get("removed"):
                newly_removed.append(wid)  # 首次偵測到下架 → 開 issue 確認
            entry["removed"] = True
            if not entry["removed_at"]:  # 首次偵測（或舊 state 無此欄）補記時間
                entry["removed_at"] = now_iso()
            meta[wid] = entry
            removed.append(wid)
            continue
        if result != RESULT_OK:
            print(f"  ⚠️ 非預期 API result={result}（id={wid}），本輪略過", file=sys.stderr)
            meta[wid] = entry
            continue
        new_tu = int(detail.get("time_updated", 0))
        entry["removed"] = False
        entry["removed_at"] = None  # 重新上架 → 清除下架標記，自動恢復追蹤
        if prev.get("time_updated") != new_tu:
            changed.append(wid)
        entry["_new_time_updated"] = new_tu  # 成功處理後才寫入 time_updated
        meta[wid] = entry
    return changed, removed, newly_removed, meta


def build_removed_plans(newly_removed: list[str], watchlist: dict) -> list[dict]:
    """為本輪新偵測到的下架項目組『已下架』issue plan（content_hash 固定 → 冪等不重複開）。"""
    items = watchlist.get("items", {})
    plans: list[dict] = []
    for wid in newly_removed:
        mod_ids = items.get(wid, {}).get("mod_ids", [])
        label = _neutralize_markers(mod_ids[0] if mod_ids else wid)
        content_hash = hashlib.sha256(f"removed|{wid}".encode("utf-8")).hexdigest()
        marker = make_marker(ISSUE_TYPE_REMOVED, wid, content_hash)
        body = "\n".join([
            marker,
            f"## 已下架：{label}（Workshop {wid}）",
            "",
            "追蹤器於每日檢查發現此 Workshop 項目已無法存取（Steam API result=9，更新紀錄頁也讀不到；",
            "不公開的項目 API 也回 9，但讀得到更新紀錄頁，照常追蹤），可能為作者隱藏／移除，或遭 Steam 下架。",
            "",
            "**處置確認**：",
            "- 本包對應翻譯**預設保留**（既有訂閱者與側載玩家仍受益，多餘翻譯鍵無副作用）。",
            "- 若日後重新上架，追蹤器會自動清除下架標記並恢復更新追蹤，屆時關閉本 issue 即可。",
            "- 若確認永久移除且要清理翻譯：自 `sources/mods/` 移除該目錄並重跑 split→build→manifest 管線。",
            "",
            "（`SUPPORTED_MODS.md` 的「已下架」清單由 manifest 依 tracker state 自動維護。）",
        ])
        plans.append({
            "type": ISSUE_TYPE_REMOVED,
            "workshop_id": wid,
            "content_hash": content_hash,
            "title": f"[已下架] {label} Workshop 項目已無法存取 ({wid})",
            "body": body,
            "comment": "追蹤器再次確認此項目仍不可存取。",
        })
    return plans


def build_layer_a_plan(
    workshop_id: str,
    mod_ids: list[str],
    new_records: list[tuple[str, str, str, str]],
    corpus_state: dict,
    attribution_keys: set[str],
    hash_only: bool = False,
) -> tuple[dict | None, dict]:
    """layer-A：全語料 diff → 「可能過時」issue plan（首跑無基準則靜默建 baseline）。回傳 (plan|None, 新 mod 狀態)。"""
    if hash_only:
        new_records = hash_only_records(new_records)
    mods = corpus_state.get("mods", {})
    is_first_run = workshop_id not in mods  # 以 key 是否存在判首跑，勿用空 old_map（空 baseline 亦有效）
    old_mod = mods.get(workshop_id, {})
    # **舊基準形狀壞損＝視同首跑，靜默重建 baseline**（同「schema 不符」的既有處理）：
    # 否則 `old_mod.get()` 會拋 AttributeError、`diff_corpus` 的 `set(old_map)` 會拋
    # TypeError，而那發生在 `cmd_backfill_en` 的 per-mod 失敗處理**之前**——每次重跑都在
    # 寫回新 state 前中止，於是 `backfill_done` 判未完成、重抽、再炸，永久修不好那個 wid
    # （prep 的 `_unchecked` 叫人「重抽該 mod」就成了空指示）。
    if not isinstance(old_mod, dict) or not isinstance(old_mod.get("records"), dict):
        is_first_run = True
        old_mod = {}
    old_map = old_mod.get("records", {})
    new_map = records_to_map(new_records)
    new_hash = corpus_hash(new_records)
    new_state = {
        "corpus_hash": new_hash,
        "extractor_schema": EXTRACTOR_SCHEMA,
        "records": new_map,
        "updated_at": now_iso(),
    }
    if hash_only:
        new_state[HASH_ONLY] = True
        if shapes := hash_only_shapes(new_records):
            new_state["en_shape"] = shapes
    # 首跑（此 workshop_id 從未建 baseline）→ 靜默建 baseline、零 issue（避免 500+ 洪水）
    if is_first_run:
        return None, new_state
    old_schema = old_mod.get("extractor_schema")
    cmp_records = new_records
    if old_schema == EXTRACTOR_SCHEMA:
        # 純時間戳變動但語料一致 → 不開
        if old_mod.get("corpus_hash") == new_hash:
            return None, new_state
    elif old_schema in (9, 11, 12):
        # 只改抽取面、既有 record 可比的舊 schema：舊 baseline 扣掉已停抽的 kind、新抽取扣掉
        # 舊版沒有的 kind 再 diff，才不會把同輪真正的變更一起吞掉（舊 corpus_hash 不可比）。
        # 9→10 停止追蹤 Lua；11→12 新增 `script_key`（無差異＝新 kind 靜默進 baseline）；
        # 12→13 只把 rid 路徑的固定目錄段正規化，舊 rid 過 `canon_rid` 後逐筆可比。
        # 長期保留：已下架的 wid 停在舊 schema，日後重新上架靠它正確銜接。
        old_map = {
            canon_rid(rid): value for rid, value in old_map.items()
            if rid.partition("|")[0] not in {"lua_gettext", "lua_literal"}
        }
        if old_schema < SCRIPT_KEY_SCHEMA:
            cmp_records = [r for r in new_records if r[0] != "script_key"]
    else:
        # 其他抽取器 schema 演進 → 新舊語料不可比，靜默重建 baseline（避免規則變更引發假 issue 洪水）
        return None, new_state
    diff = diff_corpus(old_map, cmp_records)
    if not (diff["added"] or diff["removed"] or diff["modified"]):
        return None, new_state
    plan = _format_stale_plan(workshop_id, mod_ids, diff, new_hash, attribution_keys, hash_only)
    return plan, new_state


def _format_stale_plan(
    workshop_id: str,
    mod_ids: list[str],
    diff: dict[str, list[str]],
    content_hash: str,
    attribution_keys: set[str],
    hash_only: bool = False,
) -> dict:
    """組『可能過時』issue plan（含新增鍵『As1 是否已翻譯』標註）。"""
    label = _neutralize_markers(mod_ids[0] if mod_ids else workshop_id)
    title = f"[可能過時] {label} 上游文本變更 ({workshop_id})"
    marker = make_marker(ISSUE_TYPE_STALE, workshop_id, content_hash)

    def annotate(rid: str) -> str:
        if attribution_keys:
            translated = "已翻譯" if rid_file_key(rid) in attribution_keys else "未翻譯"
        else:
            translated = "未知"
        return f"  - `{_neutralize_markers(rid)}`（As1：{translated}）"

    lines = [
        marker,
        f"## 可能過時：{label}（Workshop {workshop_id}）",
        "",
        f"上游原始 MOD 全語料相對基準有變更（extractor_schema={EXTRACTOR_SCHEMA}）。",
        "",
        f"- 新增鍵：{len(diff['added'])}",
        f"- 刪除鍵：{len(diff['removed'])}",
        f"- 修改鍵：{len(diff['modified'])}",
    ]
    if hash_only:
        lines += ["", "**這個模組的授權不准散布原文，repo 只存雜湊。** 英文用 `tracker.py fetch-en` "
                      "抓到本機處理，不得貼進 issue、commit 訊息或公開報告。"]
    for cat, header in (("added", "新增"), ("modified", "修改"), ("removed", "刪除")):
        rows = diff[cat]
        if rows:
            lines.append("")
            lines.append(f"### {header}（{len(rows)}；最多列 30）")
            lines.extend(annotate(rid) for rid in rows[:30])
    body = "\n".join(lines)
    comment = (
        f"追蹤器偵測到新一輪語料變更（新 hash `{content_hash[:12]}`）：\n"
        f"新增 {len(diff['added'])}／修改 {len(diff['modified'])}／刪除 {len(diff['removed'])}。\n"
        f"詳見更新後的 issue 內文摘要。"
    )
    return {
        "type": ISSUE_TYPE_STALE,
        "workshop_id": workshop_id,
        "content_hash": content_hash,
        "title": title,
        "body": body,
        "comment": comment,
    }


def build_layer_b_plan(
    new_as1_records: list[tuple[str, str, str, str]],
    repo_records: list[tuple[str, str, str, str]],
) -> dict | None:
    """layer-B：As1 新 CN 樹 vs repo sources → 有 diff 開『待同步』plan。"""
    diff = diff_layer_b(new_as1_records, repo_records)
    if not diff["has_diff"]:
        return None
    payload = json.dumps(
        {"added": diff["added"], "removed": diff["removed"], "modified": diff["modified"]},
        ensure_ascii=False, sort_keys=True,
    )
    content_hash = hashlib.sha256(payload.encode("utf-8")).hexdigest()
    marker = make_marker(ISSUE_TYPE_SYNC, AS1_WORKSHOP_ID, content_hash)
    # 版本樹取自 snapshot.json，勿寫死：Steam 直接覆蓋版本資料夾（2026-08-05 的
    # 42.19→42.20 前例），寫死的版本號在每次重釘快照後就變成錯的。
    as1_tree = load_json(SNAPSHOT_JSON)["as1"]["source_tree"]
    lines = [
        marker,
        f"## 待同步：As1 包更新（Workshop {AS1_WORKSHOP_ID}）",
        "",
        f"As1「[B42]統一模組漢化」新 {as1_tree} CN 樹與本 repo `sources/` 現況存在差異，需重跑拆分/build 管線同步。",
        "",
        f"- 新增：{len(diff['added'])}",
        f"- 刪除：{len(diff['removed'])}",
        f"- 修改：{len(diff['modified'])}",
    ]
    for cat, header in (("added", "新增"), ("modified", "修改"), ("removed", "刪除")):
        rows = diff[cat]
        if rows:
            lines.append("")
            lines.append(f"### {header}（{len(rows)}；最多列 30）")
            lines.extend(f"  - `{_neutralize_markers(r)}`" for r in rows[:30])
    body = "\n".join(lines)
    comment = (
        f"追蹤器偵測到 As1 包新一輪差異（新 hash `{content_hash[:12]}`）：\n"
        f"新增 {len(diff['added'])}／修改 {len(diff['modified'])}／刪除 {len(diff['removed'])}。"
    )
    return {
        "type": ISSUE_TYPE_SYNC,
        "workshop_id": AS1_WORKSHOP_ID,
        "content_hash": content_hash,
        "title": f"[待同步] As1 包更新 ({AS1_WORKSHOP_ID})",
        "body": body,
        "comment": comment,
    }


# ============================================================
# 命令：as1-list（擷取 As1 網站模組清單快照，並把 As1 支援的 MOD 補登進名冊）
# ============================================================
def fetch_as1_api(url: str = AS1_MODLIST_URL, timeout: float = 60.0):
    """GET As1 網站的模組清單 API，回傳解析後 JSON。網路錯誤交由呼叫端處理。"""
    req = urllib.request.Request(url, headers={"User-Agent": "modlangfor42-tracker/1"})
    with urllib.request.urlopen(req, timeout=timeout) as resp:
        return json.loads(resp.read().decode("utf-8"))


def cmd_as1_list(fetch: Callable[[], object] = fetch_as1_api,
                 out_path: Path | None = None,
                 registry_path: Path | None = None,
                 mods_root: Path | None = None) -> int:
    """擷取 → 驗形狀 → 名冊補登 → 寫參考快照；任一步失敗都不改寫快照與名冊。

    補登對象＝As1 標「正常」∪ split 已歸屬（As1 包裡有譯文）、但名冊還沒有的 wid。
    名冊**只增不減**：As1 改標或移除已登記的 MOD 時只列出，退役與否由人工裁決——
    名冊是我方的支援名單，不隨 As1 的收錄狀態縮水。
    """
    out_path = out_path or (SOURCES / "as1_modlist.json")
    registry_path = registry_path or REGISTRY_JSON
    mods_root = mods_root or (SOURCES / "mods")
    print("=" * 60)
    print(f"as1-list：擷取 {AS1_MODLIST_URL} → {out_path.name}，補登 {registry_path.name}")
    print("=" * 60)
    try:
        mods = parse_as1_api(fetch())
        registry = load_mod_registry(registry_path)
        _, groups = expected_watchlist_items(mods_root, registry_path)
        reg_doc = load_json(registry_path)
        own = {wid for wid in groups["metadata"]
               if load_json(mods_root / wid / "metadata.json").get("origin") == "own"}
    except (OSError, ValueError) as exc:  # URLError/HTTPError/逾時屬 OSError，壞 JSON 屬 ValueError
        print(f"❌ As1 名單擷取或名冊讀取失敗，快照與名冊皆未改寫：{exc}", file=sys.stderr)
        return 1
    today = now_iso()[:10]
    listed = as1_supported(mods)
    add: dict[str, dict] = {}
    for wid in sorted(listed - set(registry) - {AS1_WORKSHOP_ID}):
        add[wid] = {"status": "active", "source": "as1-modlist", "verified": today,
                    "name": mods[wid]["name"]}
    for wid in sorted(set(groups["metadata"]) - set(registry) - set(add) - own
                      - {AS1_WORKSHOP_ID}):
        add[wid] = {"status": "active", "source": "as1-split", "verified": today}
        if wid in mods:
            add[wid]["name"] = mods[wid]["name"]
    if add:
        reg_doc["mods"].update(add)
        try:
            write_mod_registry(registry_path, reg_doc)
        except ValueError as exc:
            print(f"❌ 補登後名冊驗證失敗，快照與名冊皆未改寫：{exc}", file=sys.stderr)
            return 1
    write_json(out_path, {
        "_comment": (
            "As1「如一汉化」網站模組清單快照，僅供參考：as1-list 據此把 As1 支援的 MOD 補登進"
            " sources/mod_registry.json，監看與支援清單只讀名冊。"
            "由 `uv run scripts/tracker.py as1-list` 擷取重生，勿手改。"
            "type＝收錄狀態（3 正常）、state＝翻譯進度，列舉見 scripts/mod_registry.py。"
        ),
        "source": AS1_MODLIST_URL,
        "fetched_at": now_iso(),
        "mods": mods,
    })
    by_type: dict[int, int] = {}
    for entry in mods.values():
        by_type[entry["type"]] = by_type.get(entry["type"], 0) + 1
    print(f"  共 {len(mods)} 項：" + "、".join(
        f"{AS1_MOD_TYPES[t]} {n}" for t, n in sorted(by_type.items())))
    from_list = sum(1 for e in add.values() if e["source"] == "as1-modlist")
    print(f"  名冊補登 {len(add)} 個（As1「正常」{from_list}、split 已歸屬 {len(add) - from_list}）")
    dropped = sorted(wid for wid, spec in registry.items()
                     if spec["status"] == "active" and spec["source"] == "as1-modlist"
                     and wid not in listed)
    if dropped:
        print(f"  ⚠️ {len(dropped)} 個經 As1 名單登記的 MOD 已不再標「正常」（名冊不動，請人工裁決）：")
        for wid in dropped[:20]:
            entry = mods.get(wid)
            state = AS1_MOD_TYPES[entry["type"]] if entry else "已自名單移除"
            print(f"     {wid} {registry[wid].get('name', '')}：{state}")
    if add:
        print("  ↳ 接著跑 gen-watchlist，新 MOD 再以 backfill-en 補 EN 證據")
    return 0


# ============================================================
# 命令：gen-watchlist（名冊或 split 歸屬變動後重跑）
# ============================================================
# watchlist 的來源是 **sources/mods metadata ∪ registry active ∪ As1**。只認 metadata 會鎖成
# bootstrap 死結：新 MOD 要進 sources/mods，split 得先有 sources/en 的第一手鍵證據；而
# sources/en 是追蹤器照 watchlist 抓下來的——沒進 watchlist 就永遠沒有 EN，沒有 EN 就永遠
# 進不了 sources/mods。名冊是能在 EN 落地前把 wid 排進追蹤面的入口（**不是**鍵歸屬證據）。
def gen_watchlist(mods_root: Path, registry_path: Path, out_path: Path) -> int:
    """組 watchlist 並寫出。路徑全部由呼叫端注入（self-test 情境 16 用隔離 fixture 驗）。"""
    try:
        items, groups = expected_watchlist_items(mods_root, registry_path)
    except (ValueError, OSError, json.JSONDecodeError) as exc:
        print(
            "❌ watchlist 來源不可用，已中止且未改寫舊清單："
            f"{exc}",
            file=sys.stderr,
        )
        return 1
    watchlist = {
        "schema_version": SCHEMA_VERSION,
        "generated_at": now_iso(),
        "source": "sources/mods/*/metadata.json + sources/mod_registry.json(active) + As1 fixed",
        "count": len(items),
        "items": items,
    }
    write_json(out_path, watchlist)
    pending = groups["registry_only"]
    print(f"  sources/mods {len(groups['metadata'])} 個、registry-only {len(pending)} 個"
          f" → 共 {len(items)} 個 workshop_id（含 As1）")
    if pending:
        print(f"  ⚠️ {len(pending)} 個尚無 sources/mods metadata：EN 第一手鍵證據未閉環，"
              "待 sources/en 落地後由 split 歸屬")
        print("     " + " ".join(pending[:20]) + (" …" if len(pending) > 20 else ""))
    return 0


def cmd_gen_watchlist() -> int:
    print("=" * 60)
    print("gen-watchlist：由 sources/mods ∪ registry active ∪ As1 生成 tracker-state/watchlist.json")
    print("=" * 60)
    rc = gen_watchlist(SOURCES / "mods", REGISTRY_JSON, WATCHLIST_JSON)
    if rc == 0:
        print(f"✅ 已寫出 {WATCHLIST_JSON.relative_to(PROJECT_ROOT)}")
    return rc


# ============================================================
# 命令：run（預設全流程；--dry-run 保證零 issue 零 commit）
# ============================================================
def cmd_run(args) -> int:
    print("=" * 60)
    print(f"run：check → diff → issue → commit（dry_run={args.dry_run}）")
    print("=" * 60)
    watchlist = load_watchlist()
    ids = list(watchlist.get("items", {}).keys())
    if args.limit:
        ids = ids[: args.limit]
    ts = load_timestamps()

    api_key = os.environ.get("STEAM_API_KEY") or None
    print(f"  查詢 {len(ids)} 個 workshop_id（batch={args.batch}，key={'有' if api_key else '無'}）...")
    details = fetch_details(ids, batch=args.batch, api_key=api_key)
    coverage_guard(ids, details)  # 全空/缺項 >50% → 非零退出
    details = probe_unlisted(details)  # 不公開≠下架；讀不到更新紀錄頁的本輪不判
    changed, removed, newly_removed, meta = classify_changes(ids, details, ts)
    print(f"  時間戳變動：{len(changed)}；已下架：{len(removed)}（本輪新下架 {len(newly_removed)}）")

    if args.dry_run:
        print("\n[dry-run] 不下載、不開 issue、不 commit。計畫動作：")
        for wid in changed[:20]:
            print(f"  - 會下載並 diff：{wid}")
        if len(changed) > 20:
            print(f"  ... 另有 {len(changed) - 20} 個")
        for wid in removed[:20]:
            print(f"  - 標記 removed（不下載）：{wid}")
        for wid in newly_removed:
            print(f"  - 新下架，將開 [已下架] issue：{wid}")
        print("\n完成：dry-run 零 issue 零 commit。")
        return 0

    ci_baseline_guard(args.bootstrap)  # CI 缺 baseline fail-fast（非 --bootstrap）
    if args.steamcmd is None:
        print("❌ 非 dry-run 需 --steamcmd 指定 steamcmd 路徑。", file=sys.stderr)
        return 1
    steamcmd = Path(args.steamcmd)
    install_dir = resolve_install_dir(args.install_dir)  # 限 tracker scratch root，外部路徑拒絕
    corpus_state = load_corpus_hashes()
    check_hash_only(corpus_state, watchlist.get("items", {}))
    attribution = load_attribution_keys()

    plans, ok_ids, corpus_updates, failed_ids, en_texts = _diff_changed(
        changed, watchlist, steamcmd, install_dir, corpus_state, attribution
    )
    plans.extend(build_removed_plans(newly_removed, watchlist))
    if changed and not ok_ids:
        print(f"❌ {len(changed)} 個變動全部處理失敗，中止（state 不推進、下輪自癒）。", file=sys.stderr)
        return 1
    if failed_ids:
        print(f"  ⚠️ 部分失敗 {len(failed_ids)}/{len(changed)}：{', '.join(failed_ids[:20])}", file=sys.stderr)
    gh = GhClient()
    if plans:
        gh.ensure_label()
    index = index_issues(gh.list_tracker_issues())
    for plan in plans:
        action = apply_issue_plan(plan, index, gh, dry_run=False)
        print(f"  issue {plan['type']}/{plan['workshop_id']} → {action}")

    # 提交成功子集 state（僅成功處理者推進 last_success/time_updated）
    _persist_state(ts, meta, ok_ids, removed, corpus_state, corpus_updates, en_texts)
    manifest_ok, owner_report = refresh_manifest()  # EN 鏡像變動會改到 SUPPORTED_MODS.md 的「覆寫本體」欄
    status = commit_state_with_retry(
        state_add_paths(),
        f"chore(tracker): 更新追蹤器狀態 {now_iso()}",
    )
    if status == COMMIT_FAILED:
        print("❌ state commit/push 失敗（下輪自癒）。", file=sys.stderr)
        return 1
    if owner_report is not None and not sync_decision_issue(owner_report, index, gh):
        manifest_ok = False
    print(f"\n完成：issue {len(plans)} 筆、state {'已提交' if status == COMMIT_OK else '無變更'}。")
    return 0 if manifest_ok else 1


def _diff_changed(changed, watchlist, steamcmd, install_dir, corpus_state, attribution):
    """對變動 ids 下載+裁剪+抽取+diff，回 (plans, 成功 ids, corpus 更新, 失敗 ids, EN 全文)。
    下載失敗/偽成功、或抽取語料為空的 ID 皆不進 ok_ids（不推進 time_updated、不建空 baseline）。
    EN 全文（{wid: {rid: value}}）供 _persist_state 落 sources/en/——tracker 為算 hash 本已
    下載全文，順手入庫當大同步翻譯對照，免得在最糟時機重新取得 EN（steamcmd 有全滅日前科）。"""
    plans: list[dict] = []
    ok_ids: list[str] = []
    corpus_updates: dict[str, dict] = {}
    en_texts: dict[str, dict[str, str]] = {}
    failed_ids: list[str] = []
    items = watchlist.get("items", {})
    flagged = hash_only_wids(REGISTRY_JSON)
    for wid in changed:
        item_dir = steamcmd_download(wid, steamcmd, install_dir)
        if item_dir is None:
            print(f"  ⚠️ 下載失敗/已下架/偽成功，跳過（不推進狀態）：{wid}", file=sys.stderr)
            failed_ids.append(wid)
            continue
        trim_download(item_dir)
        try:
            if wid == AS1_WORKSHOP_ID:
                new_records = _iter_translate_records(item_dir, "CN")
                if not new_records:
                    print(f"  ⚠️ As1 CN 語料解析為空，跳過（不推進狀態）：{wid}", file=sys.stderr)
                    failed_ids.append(wid)
                    continue
                plan = build_layer_b_plan(new_records, read_repo_sources_cn())
                if plan:
                    plans.append(plan)
            else:
                new_records = drop_self_read(wid, extract_corpus(item_dir, "EN"))
                mod_ids = items.get(wid, {}).get("mod_ids", [])
                old_recs = (corpus_state.get("mods", {}).get(wid) or {}).get("records")
                if not new_records and isinstance(old_recs, dict) and old_recs:
                    # 非空→空＝下載殘缺或抽取漏掉整個目錄（#575：Frockin Vol.6 3798149669 在 Linux 抽出 0 筆、
                    # 隔日本機重抽 1050 筆一字不差；推測是當時 `media/Scripts` 大小寫敏感比對漏掉，見 #783）。
                    # 自動排程不推進；上游真的全刪時由人工 `backfill-en --only <wid> --force` 確認後落地。
                    print(f"  ⚠️ 既有 {len(old_recs)} 筆語料這次抽取為空，疑下載殘缺，跳過（不推進狀態）：{wid}",
                          file=sys.stderr)
                    failed_ids.append(wid)
                    continue
                if wid in flagged and not any(r[0] in TEXT_BEARING_KINDS for r in new_records):
                    raise ValueError("只存雜湊的模組抽不到任何文字")
                plan, new_state = build_layer_a_plan(
                    wid, mod_ids, new_records, corpus_state, attribution, wid in flagged)
                found_ids = extract_mod_ids(item_dir)
                if found_ids:
                    new_state["mod_ids"] = found_ids
                if not new_records:
                    # 下載成功但無可抽取文本（如僅 B41 .txt 格式的模組）＝合法空語料：
                    # 建帶標記的空 baseline 推進時間戳，止住每日重抓；未來若新增 JSON 文本，
                    # 空→非空 diff 照樣觸發「可能過時」issue（見自測情境 7）。
                    new_state["empty_corpus"] = True
                    print(f"  ℹ️ 語料為空，建空 baseline（疑似僅 B41 格式文本）：{wid}")
                corpus_updates[wid] = new_state
                # 空語料也要傳遞 {}：_persist_state 據此清掉殘留的 sources/en/<wid>.json，
                # 避免 hash state 已空而全文檔殘留（兩個真相來源脫鉤）
                # 只鏡像帶真英文的 kind（見 TEXT_BEARING_KINDS）：其餘 script_* 的 value
                # 就是區塊 id 本身，鏡像它等於把檔案灌大一倍卻零翻譯價值。
                if wid not in flagged:  # 只存雜湊的模組連空字典都不放進 artifact
                    en_texts[wid] = {
                        f"{kind}|{relpath}|{key}": value
                        for kind, relpath, key, value in sorted(new_records)
                        if kind in TEXT_BEARING_KINDS
                    }
                if plan:
                    plans.append(plan)
        except ValueError as exc:  # 單一模組語料異常不炸全場（成功子集照常推進，失敗者下輪重試）
            why = exc if wid not in flagged else f"{type(exc).__name__}（只存雜湊，不印細節）"
            print(f"  ⚠️ 語料處理失敗，跳過（不推進狀態）：{wid}：{why}", file=sys.stderr)
            failed_ids.append(wid)
            continue
        ok_ids.append(wid)
    return plans, ok_ids, corpus_updates, failed_ids, en_texts


def _persist_state(ts, meta, ok_ids, removed, corpus_state, corpus_updates, en_texts=None):
    """把成功子集寫回狀態物件並落盤（含 sources/en/ EN 全文）。"""
    guard_hash_only_updates(corpus_state, corpus_updates, en_texts)
    items = ts.setdefault("items", {})
    ok_set = set(ok_ids) | set(removed)
    for wid, entry in meta.items():
        new_tu = entry.pop("_new_time_updated", None)
        if wid in ok_set:
            entry["last_success"] = now_iso()
            if new_tu is not None:
                entry["time_updated"] = new_tu
        items[wid] = entry
    ts["schema_version"] = SCHEMA_VERSION
    write_json(TIMESTAMPS_JSON, ts)
    for wid, state in corpus_updates.items():
        corpus_state.setdefault("mods", {})[wid] = state
    corpus_state["schema_version"] = SCHEMA_VERSION
    corpus_state["extractor_schema"] = EXTRACTOR_SCHEMA
    write_corpus_hashes(corpus_state, wids=list(corpus_updates))
    # EN 全文落受版控正式目錄（非 _dl 暫存）；只寫成功處理的 wid，逐 mod 一檔。
    # 語料變空 → 刪殘檔，與 hash state 保持同步（缺其一即兩個真相來源脫鉤）。
    for wid, texts in (en_texts or {}).items():
        if texts:
            write_json(EN_TEXT_DIR / f"{wid}.json", texts)
        else:
            (EN_TEXT_DIR / f"{wid}.json").unlink(missing_ok=True)


# ============================================================
# 命令：check / diff / issue（workflow 三 job 分工，經 artifact 傳遞）
# ============================================================
def cmd_check(args) -> int:
    """check job：只查 API 時間戳，寫 changed artifact（無 GitHub / 下載）。"""
    ci_baseline_guard(args.bootstrap)  # CI 缺 baseline fail-fast（非 --bootstrap）
    watchlist = load_watchlist()
    check_hash_only(load_corpus_hashes(), watchlist.get("items", {}))
    ids = list(watchlist.get("items", {}).keys())
    if args.limit:
        ids = ids[: args.limit]
    ts = load_timestamps()
    api_key = os.environ.get("STEAM_API_KEY") or None
    details = fetch_details(ids, batch=args.batch, api_key=api_key)
    coverage_guard(ids, details)  # 印「查得 X/Y」；全空/缺項 >50% → 非零退出
    details = probe_unlisted(details)  # 不公開≠下架；讀不到更新紀錄頁的本輪不判
    changed, removed, newly_removed, meta = classify_changes(ids, details, ts)
    out = {
        "generated_at": now_iso(),
        "changed": changed,
        "removed": removed,
        "newly_removed": newly_removed,
        "meta": meta,
    }
    out_path = Path(args.out) if args.out else TRACKER_STATE / "_changed.json"
    write_json(out_path, out)
    print(f"✅ check：變動 {len(changed)}、下架 {len(removed)}（新 {len(newly_removed)}）→ {out_path}")
    return 0


def cmd_diff(args) -> int:
    """diff job：讀 changed，下載+裁剪+抽取+diff，寫 diffs artifact（無 GitHub 寫權限）。"""
    if not args.inp:
        print("❌ diff 需 --in 指定 changed artifact。", file=sys.stderr)
        return 1
    if args.steamcmd is None:
        print("❌ diff 需 --steamcmd。", file=sys.stderr)
        return 1
    ci_baseline_guard(args.bootstrap)  # CI 缺 baseline fail-fast（非 --bootstrap）
    changed_data = load_json(Path(args.inp))
    watchlist = load_watchlist()
    corpus_state = load_corpus_hashes()
    flagged = check_hash_only(corpus_state, watchlist.get("items", {}))
    attribution = load_attribution_keys()
    install_dir = resolve_install_dir(args.install_dir)  # 限 tracker scratch root，外部路徑拒絕
    changed_ids = changed_data.get("changed", [])
    plans, ok_ids, corpus_updates, failed_ids, en_texts = _diff_changed(
        changed_ids, watchlist, Path(args.steamcmd),
        install_dir, corpus_state, attribution,
    )
    plans.extend(build_removed_plans(changed_data.get("newly_removed", []), watchlist))
    if changed_ids and not ok_ids:
        print(f"❌ {len(changed_ids)} 個變動全部處理失敗，中止（state 不推進、下輪自癒）。", file=sys.stderr)
        return 1
    if failed_ids:
        print(f"  ⚠️ 部分失敗 {len(failed_ids)}/{len(changed_ids)}：{', '.join(failed_ids[:20])}", file=sys.stderr)
    out = {
        "generated_at": now_iso(),
        "plans": plans,
        "ok_ids": ok_ids,
        "removed": changed_data.get("removed", []),
        "meta": changed_data.get("meta", {}),
        "corpus_updates": corpus_updates,
        "en_texts": en_texts,
        "hash_only_base": _hash_only_bases(corpus_state, corpus_updates, flagged),
        "failed_ids": failed_ids,
    }
    guard_hash_only_updates(corpus_state, corpus_updates, en_texts)
    out_path = Path(args.out) if args.out else TRACKER_STATE / "_diffs.json"
    write_json(out_path, out)
    print(f"✅ diff：issue plan {len(plans)}、成功 {len(ok_ids)}、失敗 {len(failed_ids)} → {out_path}")
    return 0


def _hash_only_bases(corpus_state: dict, corpus_updates: dict, flagged: set[str]) -> dict[str, str]:
    """差異是拿哪一版基準算的；套用前核對（`_drop_stale_hash_only`）。"""
    return {wid: corpus_state["mods"][wid]["corpus_hash"]
            for wid in corpus_updates if wid in flagged and wid in corpus_state["mods"]}


def _drop_stale_hash_only(diffs: dict, corpus_state: dict, flagged: set[str]) -> None:
    """只存雜湊的模組：artifact 算出來之後基準已被補翻批次推進的，整筆不套用（下輪重算）。

    補翻批次的 `fetch-en` 也會寫這份 state，diff 與 issue 兩個 job 又各自 checkout；不核對的話
    舊 artifact 會把基準蓋回舊版，而且 git 不會有衝突。
    """
    bases, updates = diffs.get("hash_only_base", {}), diffs.get("corpus_updates", {})
    planned = {p["workshop_id"] for p in diffs.get("plans", []) if p["type"] == "stale"}
    stale = {wid for wid in flagged & (updates.keys() | planned) if wid not in updates
             or bases.get(wid) != (corpus_state["mods"].get(wid) or {}).get("corpus_hash")}
    if not stale:
        return
    print(f"  ⚠️ 基準已前進，本輪不套用（下輪重算）：{'、'.join(sorted(stale))}", file=sys.stderr)
    diffs["plans"] = [p for p in diffs.get("plans", []) if p["workshop_id"] not in stale]
    diffs["ok_ids"] = [wid for wid in diffs.get("ok_ids", []) if wid not in stale]
    for wid in stale:
        updates.pop(wid, None)
        diffs.get("meta", {}).pop(wid, None)


def cmd_issue(args) -> int:
    """issue job：讀 diffs，冪等開/更 issue，commit 成功子集 state（issues:write + contents:write）。"""
    if not args.inp:
        print("❌ issue 需 --in 指定 diffs artifact。", file=sys.stderr)
        return 1
    if not args.dry_run:
        ci_baseline_guard(args.bootstrap)  # CI 缺 baseline fail-fast（非 --bootstrap）
    diffs = load_json(Path(args.inp))
    corpus_state = load_corpus_hashes()
    # 先核對再開 issue：issue 一送出就公開，不能等到寫 state 才發現不對
    flagged = check_hash_only(corpus_state, load_json(WATCHLIST_JSON).get("items", {}))
    _drop_stale_hash_only(diffs, corpus_state, flagged)
    guard_hash_only_updates(corpus_state, diffs.get("corpus_updates", {}), diffs.get("en_texts"))
    plans = diffs.get("plans", [])
    gh = GhClient()
    if plans and not args.dry_run:
        gh.ensure_label()
    index = index_issues(gh.list_tracker_issues())
    for plan in plans:
        action = apply_issue_plan(plan, index, gh, dry_run=args.dry_run)
        print(f"  issue {plan['type']}/{plan['workshop_id']} → {action}")
    if args.dry_run:
        print("完成：dry-run 零 issue 零 commit。")
        return 0
    ts = load_timestamps()
    _persist_state(
        ts, diffs.get("meta", {}), diffs.get("ok_ids", []), diffs.get("removed", []),
        corpus_state, diffs.get("corpus_updates", {}), diffs.get("en_texts", {}),
    )
    manifest_ok, owner_report = refresh_manifest()  # EN 鏡像變動會改到 SUPPORTED_MODS.md 的「覆寫本體」欄
    status = commit_state_with_retry(
        state_add_paths(),
        f"chore(tracker): 更新追蹤器狀態 {now_iso()}",
    )
    if status == COMMIT_FAILED:
        print("❌ state commit/push 失敗（下輪自癒）。", file=sys.stderr)
        return 1
    if status == COMMIT_OK and Path(args.inp).resolve() == BACKFILL_PLANS_JSON.resolve():
        BACKFILL_PLANS_JSON.unlink(missing_ok=True)
    if owner_report is not None and not sync_decision_issue(owner_report, index, gh):
        manifest_ok = False
    print(f"完成：issue {len(plans)} 筆、state {'已提交' if status == COMMIT_OK else '無變更'}。")
    return 0 if manifest_ok else 1


# ============================================================
# 命令：coverage（上游 EN vs 我方已收 的缺口報表）
# ============================================================
# PZ 允許同一檔內 legacy `<Stem>_KEY` 與 B42 bare `KEY` 兩種寫法並存（實測上游 EN 側
# prefixed 56,205 / bare 38,042）。兩側比對前必須正規化到同一形式，否則虛增缺口約 6,300 鍵。
def _key_stem(basename: str) -> str:
    """檔名 → 語意 namespace（`IG_UI_EN.txt` / `IG_UI.json` 皆為 `IG_UI`）。"""
    stem = basename.rsplit(".", 1)[0]
    for suf in ("_EN", "_CN", "_CH"):
        if stem.endswith(suf):
            stem = stem[: -len(suf)]
    return stem


def _canon_key(basename: str, key: str) -> str:
    stem = _key_stem(basename)
    return key[len(stem) + 1:] if stem and key.startswith(stem + "_") else key


def _load_shipped_keys() -> tuple[set[tuple[str, str]], set[str]]:
    """我方實際出貨的鍵，回傳 (身分集, ItemName fullType 集)。

    * **身分集** `(stem, canon)` — 給 `translate_en` 缺口用。**namespace 必須保留**：
      只留 canon 會讓 `Tooltip_OpenJacket` 與 `ContextMenu_OpenJacket` 塌成同一身分，
      使某 mod 的 Tooltip 真缺口被另一 mod 的 ContextMenu 鍵遮蔽（實測遮掉 405 個）。
      同時容納 legacy `<Stem>_KEY` 與 B42 bare `KEY` 兩種寫法。
    * **ItemName fullType 集** — 給 `script_item_dn` 缺口用，**唯一完全不做正規化的
      口徑**：`getItemNameFromFullType()` 以裸 `Module.Item` 查 ItemName map，故只有
      `ItemName.json` 裡真的長成 `Module.Item` 的鍵會被引擎查到。前綴形
      `ItemName_Base.X` 是 B41 遺留死鍵（B42 完全不讀，見 verify_dist [15]），
      **刻意不去前綴計入**——那會把「只出貨死鍵」誤報成已覆蓋。同理不扣除
      `itemname_dead_allowlist` 的已裁決豁免：gate 放行與「玩家是否看到英文」是
      兩件事，報表要看得到。
    """
    ident: set[tuple[str, str]] = set()
    itemnames: set[str] = set()

    def take(basename: str, ks) -> None:
        stem = _key_stem(basename)
        for k in ks:
            ident.add((stem, _canon_key(basename, k)))
        if basename == "ItemName.json":
            itemnames.update(k for k in ks if _is_runtime_item_key(k))

    mods_dir = SOURCES / "mods"
    if mods_dir.is_dir():
        for wid_dir in mods_dir.iterdir():
            cn = wid_dir / "CN"
            if cn.is_dir():
                for jf in cn.glob("*.json"):
                    take(jf.name, load_json(jf))
    uns = SOURCES / "_unsorted" / "CN"
    if uns.is_dir():
        for jf in uns.glob("*.json"):
            take(jf.name, load_json(jf))
    own = SOURCES / "own_translations.json"
    if own.is_file():
        for fname, entries in load_json(own).get("entries", {}).items():
            take(fname, entries)
    return ident, itemnames


def _load_untranslatable_rules(
        path: Path | None = None) -> tuple[set[tuple[str, str]], set[str], list[tuple[str, str]]]:
    """讀 registry 一次、驗證一處：回 `(entries 身分集, ItemName fullType 集, prefixes 規則)`。"""
    p = path or SOURCES / "untranslatable_keys.json"
    if not p.is_file():
        return set(), set(), []
    data = load_json(p)
    shape = f"{p.name}：形狀壞損（需 {{'entries': {{'<檔.json>|<鍵>': '<理由>'}}, 'prefixes': {{…同形…}}}}）"
    entries = data.get("entries") if isinstance(data, dict) else None
    prefixes = data.get("prefixes", {}) if isinstance(data, dict) else None
    if not isinstance(entries, dict) or not isinstance(prefixes, dict):
        raise ValueError(shape)

    def ident(pair, reason) -> tuple[str, str, str]:
        if not isinstance(pair, str) or "|" not in pair or not isinstance(reason, str) or not reason.strip():
            raise ValueError(shape)
        fname, key = pair.split("|", 1)
        if not fname.endswith(".json") or not fname[:-5] or not key:
            raise ValueError(f"{p.name}：非法 pair {pair!r}（檔名須以 .json 結尾、兩側非空）")
        canon = _canon_key(fname, key)
        if not canon:  # `UI.json|UI_` 去前綴後是空字串，當前綴會吞掉整個檔
            raise ValueError(f"{p.name}：非法 pair {pair!r}（去檔名前綴後為空）")
        return fname, _key_stem(fname), canon

    pairs: set[tuple[str, str]] = set()
    items: set[str] = set()
    for pair, reason in entries.items():
        fname, stem, canon = ident(pair, reason)
        pairs.add((stem, canon))
        if fname == "ItemName.json":
            items.add(canon)
    rules = [ident(pair, reason)[1:] for pair, reason in prefixes.items()]
    return pairs, items, rules


def load_untranslatable(path: Path | None = None) -> tuple[set[tuple[str, str]], set[str]]:
    """讀 registry 的逐鍵登記，回 `(canonical 檔域身分集, ItemName canonical runtime fullType 集)`。

    **判定一律走 `untranslatable_matcher()`**：它另含 `prefixes` 規則；本函式只給 entries
    的視圖（測試與形狀檢查用）。

    缺檔＝空集合（漸進登記）；存在但形狀壞損一律炸。registry key 嚴格是
    `<非空檔名.json>|<非空鍵>`——漏 `.json` 時 prep 可能仍扣、coverage 的 ItemName
    口徑卻不扣；`UI.json|UI_Foo` 若不 canonicalize，coverage 以 `(UI, Foo)`、prep 以
    `(UI, UI_Foo)`，同樣分岔。兩個 consumer 必須吃同一個 identity。

    **ItemName 那一套口徑同樣是 canonical，不是 raw**：`ItemName.json|ItemName_Base.Foo`
    一律回 `Base.Foo`。coverage 以 `("ItemName", 裸 Module.Item)` 查 matcher（`script_item_dn`
    的鍵恆是裸 fullType），prep 以 `(ItemName, Base.Foo)` 查——留 raw 前綴形時兩邊都扣不掉
    或只有一邊扣得掉。B41 前綴形本身是引擎不讀的死鍵（見 `_is_runtime_item_key`），登記者
    寫哪一種形都必須落到同一個 runtime 身分。
    """
    return _load_untranslatable_rules(path)[:2]


def untranslatable_matcher(path: Path | None = None):
    """回 `hit(檔 stem, canonical 鍵) -> bool`：逐鍵登記或 `prefixes` 規則命中。

    prep、`cmd_coverage`、coverage_survey、build gate、verify [20] 的唯一判定入口；
    前綴只比同檔域（`IG_UI` 的規則不吃 `Tooltip` 的同名鍵）。
    """
    pairs, _, rules = _load_untranslatable_rules(path)
    return lambda stem, canon: (stem, canon) in pairs or any(
        s == stem and canon.startswith(pre) for s, pre in rules)


def _is_runtime_item_key(key: str) -> bool:
    """`ItemName.json` 的鍵是否真的會被 `getItemNameFromFullType()` 查到。

    引擎以裸 `Module.Item` 查表：B41 前綴形 `ItemName_Base.X` 是死鍵（B42 完全不讀，
    見 verify_dist [15]），無 module 段的鍵也不可能是 fullType。兩者都不算覆蓋——
    把它們算進去就會把「只出貨死鍵」誤報成已覆蓋。
    """
    return "." in key and not key.startswith("ItemName_")

def value_hash(value: str) -> str:
    """state 的 record 值就是這個（`records_to_map` 的口徑），consumer 端比對共用。"""
    return hashlib.sha256(value.encode("utf-8")).hexdigest()[:12]


def mirror_incoherent_rids(records: dict, mirror: dict) -> set[str]:
    """鏡像與 state 不一致的 rid：**鏡像有而 state 沒有**，或**同 rid 值 hash 不符**。

    `backfill-en` 每個 mod 先原子落 state、再寫鏡像，故正常狀態下兩者恆一致。不一致只
    會發生在**中斷／寫入失敗留下的殘跡**或人工動過鏡像檔，而兩種形狀都會害到 consumer：
      * 鏡像多 rid（state 舊）→ 宇宙取自 state，那些鍵的缺口靜默低報成零。
      * 同 rid 值不同（state 已是新 hash、鏡像仍是舊文本，或反之）→ 值取自鏡像，於是
        拿**過期英文**當翻譯來源，還會讓 id-only／malformed 判定用錯的值。
    兩者都是 #221 那種「看起來綠燈、其實沒看」的失效模式，故 `coverage`／
    `prep_mod_strings` 都必須顯性列出而非靜默採用。

    刻意**不**驗「state 有而鏡像沒有」：那是 `backfill_done()` 的職責，且合法狀態
    （該 mod 無 text-bearing record ⇒ 鏡像被刪除）也長這樣。
    """
    bad = {rid for rid in mirror if rid not in records}
    for rid, val in mirror.items():
        if rid in records and (not isinstance(val, str)
                               or value_hash(val) != records[rid]):
            bad.add(rid)
    return bad


def owner_of(rid: str) -> str:
    """rid → 引擎實際的載入單位（mod root），**不是 workshop id**。

    `ZomboidFileSystem.loadMod()` 是按**啟用的 mod ID** 載入，一個 workshop 項目常含多個
    可獨立啟用的 mod（addon）。把整個 wid 壓成單一 owner 會把真衝突當成「同一個 mod 自己
    的疊加」吃掉——實例 wid `2791656602` 的 `fhqwhgads' Motorious Zone` 與
    `... - Real Names Adddon`，同鍵 `IGUI_VehicleNamefhq250GTO` 一邊 Ferrari、一邊
    Impennarsi，只啟用 base mod 的玩家會拿到 addon 的譯名。common→版本夾的優先序也只
    存在於同一個 mod root 內。
    """
    relpath = rid.partition("|")[2].partition("|")[0]
    parts = relpath.split("/")
    return parts[1] if len(parts) > 1 and parts[0] == "mods" else relpath


def winning_dn_text(recs: dict, mirror: dict, eff: dict, is_eff=None) -> dict:
    """每個 `(owner, fullType)` 的 **runtime 勝出值**。

    勝出 rid 由 **state** 決定：同一 owner 內 common 先、有效版本夾後覆寫（引擎讓版本夾
    疊在 common 之上）。值查鏡像；**勝出 rid 缺值或非字串時整鍵不入結果**（交給
    `missing` 盲區），**絕不可回退用 common 的舊值**——common 與版本夾同 fullType、鏡像
    只剩 common 那筆時（backfill 中斷殘跡；`mirror_incoherent_rids` 依設計不驗 state 有
    →鏡像沒有），回退等於拿**低優先序的舊英文**當翻譯來源，census 也會用它比 owner
    衝突＝與引擎執行期相反的結論。先前兩個 consumer 都直接迭代 mirror rows 建值，正是
    這個遮蔽。

    **一律按 `(owner, fullType)` 分組，無「不分 owner」模式**：同 wid 可有多個獨立
    mod root，跨 root 選單一 winner 會讓 A 的值遮掉 B 的缺值／id-only 判定——正是
    owner 粒度要修的盲區。
    """
    chk = is_eff or is_effective
    winner: dict = {}
    rows = [r for r in recs if r.startswith("script_item_dn|") and chk(r, eff)]
    for rid in sorted(rows, key=lambda r: _branch_tag(r) != "common"):
        winner[(owner_of(rid), rid.rpartition("|")[2])] = rid
    out: dict = {}
    for key, rid in winner.items():
        v = mirror.get(rid)
        if isinstance(v, str):
            out[key] = v
    return out


def script_key_gaps(recs: dict, mirror: dict, eff: dict, is_eff=None) -> dict[str, list[str]]:
    """本 wid 有效 script 引用、但沒有任何有效 `translate_en` 同名定義的鍵 → 候選 EN。

    「有效」由 `is_eff` 判（預設 `is_effective`：translate_en 只認可載入的 `.json`；prep 傳
    `branch_ok`，有效分支的 `_EN.txt` 也算——與它 census 的口徑一致）。上游留空也算已定義
    （引擎查得到、顯示空白，不是缺口）。候選是其餘（死分支或 `.txt`）同名 translate_en 的
    相異非空白鏡像值，排序回傳；空 list＝上游無任何英文。
    """
    chk = is_eff or is_effective
    refs: set[str] = set()
    defined: set[str] = set()
    cands: dict[str, set[str]] = {}
    for rid in recs:
        kind, _, rest = rid.partition("|")
        if kind not in ("script_key", "translate_en"):
            continue
        key = rest.partition("|")[2]
        if chk(rid, eff):
            (refs if kind == "script_key" else defined).add(key)
        elif kind == "translate_en":
            v = mirror.get(rid)
            if isinstance(v, str) and v.strip():
                cands.setdefault(key, set()).add(v)
    return {k: sorted(cands.get(k, ())) for k in sorted(refs - defined)}


def _item_dn_stats(
    schema, dn_keys: set[str], dn_text: dict[str, str],
    shipped_items: set[str], vanilla_items: set[str], item_keys: int = 0,
) -> dict:
    """script 物品顯示名的覆蓋統計：`{total, gap, idonly, blind, kinds, why}`。

    **四種盲區一律計數、絕不靜默跳過**（#221 的病因就是靜默），且分成兩種行動：
      重抽可消除 —
      1. `schema < ITEM_MODULE_SCHEMA`（`kinds` 記 `schema`）— 舊基準的 key 沒有 module，
         無從精確比對。backfill 會略過已下架項目、失敗項也保留舊 state，故混合 schema
         必然存在。
      2. `mirror` — `dn_text` 缺該筆的值（鏡像整個不存在時 `dn_text` 為空，該 mod 全數
         落入這一類），取不到 DisplayName 就無法判斷上游是否只給了 item id。
      重抽無效 —
      3. `unknown_module` — `_module_spans` 沒解出 module。多半是上游 module 標頭格式錯
         （`dmodule`、`module X` 沒接 `{`、item 少了 `{` 讓 module 提早關閉），引擎同樣不載入
         那些物品；重抽無效，只能回報上游。確認是引擎接受的寫法才改 parser。
      4. `malformed` — 上游 property 沒收尾逗號，引擎的 `split("=")[1]` 把下一欄名稱一起
         吃進 DisplayName（值含換行）。是上游 script 格式錯誤，只能回報上游或個案處理。
    `idonly`（DisplayName 等於 item id 或為空白）**不是盲區**，是獨立的扣除項，另行回報。
    """
    if not isinstance(schema, int) or schema < ITEM_MODULE_SCHEMA:
        # `dn_keys` 空**不等於**沒有 script 物品：`script_item_dn` 是 schema 5 才加的
        # kind，schema 3/4 的舊基準只有 `script_item`（實測 2 個 mod 共 79 筆）。只看
        # `dn_keys` 會把它們判成零缺口而完全不列出——那正是 #221 的靜默。故以
        # 「有任何 item record」為準。
        n = len(dn_keys) or item_keys
        why = f"schema={schema}（key 無 module）" if n else None
        # `blind_keys` 給空集：schema<9 的鍵是裸名，不可能與 `Module.Item` 形的本批鍵相交
        return {"total": len(dn_keys), "gap": set(), "idonly": 0, "blind_keys": set(),
                "blind": n, "kinds": {"schema"} if n else set(), "why": why}
    # schema 9 起 `script_item_dn` 的 key 必須是完整 `Module.Item`；裸 key 代表 extractor
    # 升級後 state 沒真正重抽（實測 schema=10 仍殘留 369 筆／4 mod：ClassicTire1、
    # 12GClip5、KatanaSheath、Makarov 等）。把它們當 gap 會要求人翻一個**引擎永遠不查的
    # 裸鍵**；prep 反而從同 mod legacy ItemName_EN.txt 錨到 `Base.X`，兩 consumer 分歧。
    # 這不是「module 未解出」的 parser 盲區（producer 正常會寫 `?.X`），而是 state/schema
    # 自相矛盾，重抽可消除，故獨立列 `stale_schema`。
    stale_bare = {k for k in dn_keys if "." not in k}
    unknown = {k for k in dn_keys if k.startswith(UNKNOWN_MODULE + ".")}
    known = dn_keys - unknown - stale_bare
    # **先扣已出貨與 vanilla**：那些鍵不論鏡像缺值或上游格式壞損都不是我方的待辦，
    # 算進 blind 只會讓「不可判定 N 筆」與行動分類虛胖。
    todo = (known - shipped_items) - vanilla_items
    missing = todo - dn_text.keys()
    # 上游的 property 沒收尾逗號、下一個 property 才有時，引擎的 `split("=")[1]` 會把
    # 下一欄名稱一起吃進值（`Item.Load`），玩家真的看到那串含換行的垃圾。抽取器忠實
    # 記錄它（變更偵測需要），但它**不能當翻譯來源**——譯什麼都不對。故計為不可判定，
    # 兩支工具同口徑（實測 24 筆／1 個檔）。
    malformed = {k for k in todo - missing if "\n" in dn_text[k] or "\r" in dn_text[k]}
    # 「上游沒給真英文名」的兩種形狀，一律扣除、不進 gap：
    #   * 值等於 item id 本身（`DisplayName = Sledgehammer_Broken`）
    #   * 值為空白（`DisplayName = ,` 或整串空白）。**這一支在 producer 路徑上不可達**：
    #     `_item_params()` 對空值回空字串、`displayname` 取 `or None`，該 item 根本不產生 `script_item_dn`
    #     record。留著是 consumer 端的 fail-closed（鏡像被人工改動、或值非字串時仍成立），
    #     成本近乎零；勿因「用不到」而刪。
    # **判定必須留在這個共用函式裡**：先前 prep 自己在 `local` 那層多加一道 `.strip()`
    # 濾網，於是 coverage 的 `dn_gap` 恆比 prep 的 `_gap` 多，差額既不進 `_undecidable`
    # 也不進 `_unchecked`＝兩支腳本分岔（正是本函式註解一開始要避免的事）。
    candidate = todo - missing - malformed
    idonly = {k for k in candidate
              if not dn_text[k].strip() or dn_text[k] == k.rpartition(".")[2]}
    gap = candidate - idonly
    kinds = set()
    reasons = []
    if unknown:
        kinds.add("unknown_module")
        reasons.append(f"{len(unknown)} 筆 module 未解出")
    if stale_bare:
        kinds.add("stale_schema")
        reasons.append(f"{len(stale_bare)} 筆 schema={schema} 卻仍是裸 key（重抽該 mod）")
    if missing:
        kinds.add("mirror")
        reasons.append(f"{len(missing)} 筆 sources/en 鏡像缺值")
    if malformed:
        kinds.add("malformed")
        reasons.append(f"{len(malformed)} 筆上游 DisplayName 夾帶下一欄（無尾逗號）")
    # `blind_keys` 是 **mirror／malformed 兩桶的明細**，給 prep 的 census 盲區交集用。
    # 刻意不含 `unknown`（`?.` 前綴不可能與任何真 fullType 相交）也不含 schema 桶（裸名
    # 鍵形同樣對不上 `Module.Item`）；**絕不可用「不在 census 的都算盲區」反推**——id-only
    # 與上游留白也不在 census，那是合法扣除，誤列會把正常批次 fail-closed 卡死
    # （實測 `Base.M249`：一邊 translate_en "FN M249"、另一邊 script id-only "M249"）。
    return {"total": len(dn_keys), "gap": gap, "idonly": len(idonly),
            "blind": len(unknown) + len(stale_bare) + len(missing) + len(malformed),
            "kinds": kinds, "blind_keys": missing | malformed,
            "why": "；".join(reasons) or None}


def cmd_coverage(args) -> int:
    """報表：上游 JSON／script 文本有多少我方沒收。

    兩個口徑：
      * ``item_dn`` 缺口 — script 定義的物品顯示名。物品欄一定顯示它＝確證可見，
        且 schema 9 起 key 帶 module，可與 `ItemName.json` 出貨鍵**精確**比對
        （不做任何 suffix 猜測，見 `_load_shipped_keys`）。
      * ``translate_en`` 缺口 — 上游 EN JSON/TXT 裡有，但未必被用到（含廢棄鍵）。
      * ``script_key`` 缺口 — item 參數拼出、引擎會查（見 `_SCRIPT_KEY_PARAMS`），但全庫
        沒有任何有效 `.json` 定義、我方也沒出貨的鍵＝玩家看到鍵名。路由不到檔的另計。
    schema 10 起不再統計 MOD Lua；非 JSON 根因交由 issue 提交者向 MOD 作者回報。
    vanilla 鍵一律扣除。不可判定者逐 mod 列出，既不併入缺口也不當成零缺口。
    """
    corpus_state = load_corpus_hashes()
    mods = corpus_state.get("mods", {})
    shipped_ident, shipped_items = _load_shipped_keys()
    vjson = load_json(SOURCES / "vanilla_keys.json")
    vraw = set(vjson.get("keys", []))
    vanilla = vraw | {k.split("_", 1)[1] for k in vraw if "_" in k}
    # item_dn 用**檔域**基準：物品名只查 ItemName map，扁平聯集會把其他檔的同名鍵
    # 也當成本體鍵而過度扣除（於是真缺口被藏起來）。
    # 欄位缺失一律炸（同 verify_dist/_load_vanilla_basis、lint_ch、build_mod 的
    # fail-closed 慣例）：靜默退化成空集合＝這道本體排除整批失效，於是本體鍵被
    # 當成缺口送進補譯管線，違反「不得覆寫本體」鐵律的第一道防線。
    vanilla_items = set(vjson["scoped_keys"]["ItemName.json"])
    # 已裁決不補譯的鍵（逐鍵登記＋前綴規則）。EN 走 `(檔 stem, canonical 鍵)`、物品名走
    # `("ItemName", canonical runtime fullType)`（登記寫 `ItemName_Base.Foo` 也會落成 `Base.Foo`，與
    # `script_item_dn` 的裸 `Module.Item` 及 prep 同一個身分）。
    untr = untranslatable_matcher()
    from coverage_survey import target_file  # lazy：coverage_survey 反向 import tracker
    ts_items = load_timestamps()["items"]

    rows: list[dict] = []
    tot = {"en": 0, "en_gap": 0, "dn": 0, "dn_gap": 0, "dn_idonly": 0, "dn_blind": 0,
           "sk": 0, "sk_gap": 0, "sk_gap_en": 0, "sk_blind": 0, "sk_unrouted": 0}
    en_all: set[tuple[str, str]] = set()   # 全庫有效 .json 定義的身分（script_key 扣除用）
    sk_pending: dict[str, dict[tuple[str, str], tuple[str, list[str]]]] = {}
    sk_undec: dict[str, str] = {}
    blind: list[tuple[str, str, set[str]]] = []   # (wid, 人讀原因, kinds)
    en_stale: list[tuple[str, int]] = []          # (wid, translate_en 的不一致 rid 數)
    for wid in sorted(mods):
        en_ids: set[tuple[str, str]] = set()
        # per-owner 分開統計（owner=mod root，引擎的載入單位）；wid 級累加器已無人讀
        o_dn: dict[str, set] = {}     # owner（mod root）→ script_item_dn fullType 集
        o_item: dict[str, set] = {}   # owner → script_item 裸名集
        # 只認引擎真的會載入的分支——舊版本夾／mod 根 media/ 的鍵補了也是死資料
        recs = mods[wid].get("records")
        # **形狀壞損一律炸，不得靜默退化成空集合**：`records` 若是 list／字串／None，
        # 下面每個迴圈都跑零圈，於是這個 mod 的缺口與盲區雙雙為 0＝#221 的靜默零缺口
        # （同 `verify_dist` [16] 對實據殘缺 fail-closed 的既定慣例）。
        if not isinstance(recs, dict):
            raise ValueError(
                f"{wid}：tracker state 的 records 形狀壞損（{type(recs).__name__}），"
                "缺口統計無法信任——修 `tracker-state/en_corpus_hashes/<wid>.json` 或重跑 backfill-en")
        eff = resolve_effective_branches(recs)
        for rid in recs:
            if not is_effective(rid, eff):
                continue
            kind, _, rest = rid.partition("|")
            relpath, _, key = rest.partition("|")
            if kind == "translate_en":
                base = relpath.rsplit("/", 1)[-1]
                stem, canon = _key_stem(base), _canon_key(base, key)
                en_ids.add((stem, canon))  # 保留 namespace，否則跨檔同名鍵互相遮蔽
            elif kind == "script_item_dn":
                o_dn.setdefault(owner_of(rid), set()).add(key)
            elif kind == "script_item":
                o_item.setdefault(owner_of(rid), set()).add(key)
        en_gap = {x for x in en_ids - shipped_ident
                  if x[1] not in vanilla and not untr(*x)}
        # DisplayName 值只在 sources/en 鏡像裡（狀態檔只有 hash）。缺鏡像／缺該筆值的
        # 後果交給 _item_dn_stats 計成盲區，不在這裡靜默跳過。
        # **值一律走 `winning_dn_text`**：勝出 rid 由 state 決定（同 owner 內 common 先、
        # 版本夾後覆寫），勝出 rid 缺值即整鍵落 missing——直接迭代 mirror rows 會在
        # 「版本夾那筆缺值」時回退用 common 的舊英文（backfill 中斷殘跡可達），與引擎
        # 執行期相反。
        win: dict = {}
        stale_dn: set[str] = set()
        mirror = EN_TEXT_DIR / f"{wid}.json"
        mdata: dict = {}
        if mods[wid].get(HASH_ONLY):
            mdata = hash_only_mirror(mods[wid])
            win = winning_dn_text(recs, mdata, eff)
        elif mirror.is_file():
            mdata = load_json(mirror)
            # **先驗 state↔鏡像 coherence**：兩個口徑的宇宙都取自 state，state 落後或值
            # 不符時缺口會靜默低報成零。不能只在 `dn_keys` 非空時讀鏡像——state 落後的
            # 極端情形正是 `dn_keys` 為空而鏡像滿的那一種。
            # **不可只濾 `script_item_dn`**：鏡像以 `translate_en` 為大宗，只看 dn 會讓
            # EN 口徑的同一種低報完全不出聲（而 `prep_mod_strings` 對它 fail-closed，
            # 於是兩支工具對同一份 state 給出互相矛盾的結論）。
            bad = mirror_incoherent_rids(recs, mdata)
            # **只認有效分支**：死分支的鏡像殘跡不影響任何判定（那些鍵補了也是死資料），
            # 拿它去剔除會把有效分支的好值一起砍掉、把死資料鍵計進不可判定。
            stale_dn = {r for r in bad
                        if r.startswith("script_item_dn|") and is_effective(r, eff)}
            other_bad = bad - stale_dn
            if other_bad:
                en_stale.append((wid, len(other_bad)))
            # **排除層級是 `(owner, fullType)`，不是裸 fullType**：A root 的壞 rid 若以
            # 裸 fullType 過濾，會把 B root 同鍵的健康勝出值一起刪掉（多扣）；反向另計
            # 時 B state 有同鍵又會誤判「已在宇宙」而漏計。
            stale_ok = {(owner_of(r), r.rpartition("|")[2]) for r in stale_dn}
            win = {ok: v for ok, v in winning_dn_text(recs, mdata, eff).items()
                   if ok not in stale_ok}
        # **逐 owner 各算一次**（owner=mod root，引擎的載入單位）：同 wid 可有多個獨立
        # mod root，跨 root 合併會讓 A 的值遮掉 B 的缺值／id-only 判定。彙總時 total／
        # idonly／blind 相加、gap 取聯集（同鍵多 owner 都缺就是一個缺口）。
        schema_w = mods[wid].get("extractor_schema")
        dn = {"total": 0, "gap": set(), "idonly": 0, "blind": 0,
              "kinds": set(), "why": None}
        whys = []
        for o in sorted(set(o_dn) | set(o_item)):
            st_o = _item_dn_stats(schema_w, o_dn.get(o, set()),
                                  {k: v for (ow, k), v in win.items() if ow == o},
                                  shipped_items, vanilla_items,
                                  len(o_item.get(o, set())))
            dn["total"] += st_o["total"]; dn["idonly"] += st_o["idonly"]
            dn["blind"] += st_o["blind"]; dn["gap"] |= st_o["gap"]
            dn["kinds"] |= st_o["kinds"]
            if st_o["why"]:
                # 判準要用**實際迭代的集合**：只看 `o_dn` 時，schema<9（只有 `script_item`）
                # 的多 root mod 會輸出多筆未標 owner 的完全相同字串。
                whys.append(st_o["why"] if len(set(o_dn) | set(o_item)) < 2
                            else f"[{o}] {st_o['why']}")
        # 已裁決不補譯者在**逐 owner 累加之後**統一扣：`_item_dn_stats` 的 total／idonly／
        # blind 是同一份輸入的分類統計，只從 gap 扣才不會讓那些分母跟著失真。
        dn["gap"] = {k for k in dn["gap"] if not untr("ItemName", k)}
        dn["why"] = "；".join(whys) or None
        if stale_dn:
            # **不重複計 blind**：`stale_ok ∩ 宇宙` 已因上面的剔除自然落入 `missing`
            # （`mirror` 盲區）。留著更糟——`_item_dn_stats` 會拿**過期值**去判 gap／
            # id-only／malformed。只有「鏡像新增而 state 尚無**該 owner**」的 (owner,鍵)
            # 不在宇宙內、missing 算不到，必須另計，否則又是低報。
            # **另計時同樣先扣已出貨與 vanilla**（同 `_item_dn_stats` 的既定原則）。
            extra = {(o, k) for o, k in stale_ok
                     if k not in o_dn.get(o, set())
                     and k not in shipped_items and k not in vanilla_items}
            dn["blind"] += len(extra)
            dn["kinds"] = dn["kinds"] | {"stale_state"}
            # 只報**另計**的那批：全數列出會含已被 `missing` 計過的鍵，讀者把兩個
            # 子句相加就會高估不可判定量。
            dn["why"] = "；".join(filter(None, [
                dn["why"], f"{len(stale_ok)} 個物品名的鏡像與 state 不一致"
                           f"（其中 {len(extra)} 個另計、其餘已列於上或屬已出貨／vanilla）"]))
        if dn["why"]:
            blind.append((wid, dn["why"], dn["kinds"]))
        # **totals 先累加再決定是否列表**：放在 continue 之後會把「完全無缺口」的 mod
        # 排除在分母外，覆蓋率分母因而嚴重低報（實測 EN 76,063 vs 實際 89,764）。
        en_all |= en_ids
        # script_key：低於 SCRIPT_KEY_SCHEMA 且有 item 的基準根本沒抽，不得當零缺口。
        schema_ok = isinstance(schema_w, int) and schema_w >= SCRIPT_KEY_SCHEMA
        if not schema_ok and any(r.startswith(("script_item|", "script_item_dn|")) for r in recs):
            sk_undec[wid] = ("已下架、無法重抽" if ts_items.get(wid, {}).get("removed")
                             else f"extractor_schema {schema_w} < {SCRIPT_KEY_SCHEMA}，重抽即消除")
        elif schema_ok:
            tot["sk"] += len({r.partition("|")[2].partition("|")[2] for r in recs
                              if r.startswith("script_key|") and is_effective(r, eff)})
            for key, cands in script_key_gaps(recs, mdata, eff).items():
                tgt = target_file("", key)
                if not tgt:
                    tot["sk_unrouted"] += 1
                    continue
                ident = (tgt, _canon_key(f"{tgt}.json", key))
                if (ident in shipped_ident or key in vanilla or ident[1] in vanilla
                        or untr(*ident)):
                    continue
                sk_pending.setdefault(wid, {})[ident] = (key, cands)
        tot["en"] += len(en_ids); tot["en_gap"] += len(en_gap)
        tot["dn"] += dn["total"]; tot["dn_gap"] += len(dn["gap"])
        tot["dn_idonly"] += dn["idonly"]; tot["dn_blind"] += dn["blind"]
        if not (en_gap or dn["gap"]):
            continue
        rows.append({
            "wid": wid, "en": len(en_ids), "en_gap": len(en_gap),
            "dn": dn["total"], "dn_gap": len(dn["gap"]),
            "samples": sorted(dn["gap"])[:5],
        })

    # 別的 wid 有效 .json 已定義＝引擎查得到（翻譯表是全域表），不算缺口；要等全庫掃完才扣得了。
    sk_gaps: dict[str, dict[str, list[str]]] = {}
    for wid, m in sk_pending.items():
        g = {f"{ident[0]}|{key}": cands for ident, (key, cands) in sorted(m.items())
             if ident not in en_all}
        if g:
            sk_gaps[wid] = g
    tot["sk_gap"] = sum(len(g) for g in sk_gaps.values())
    tot["sk_gap_en"] = sum(1 for g in sk_gaps.values() for c in g.values() if c)
    tot["sk_blind"] = len(sk_undec)

    print(f"基準涵蓋 {len(mods)} 個 mod（extractor_schema={corpus_state.get('extractor_schema')}）")
    print(f"我方已出貨鍵 {len(shipped_ident)}（其中 ItemName fullType {len(shipped_items)}）"
          f"；vanilla 排除鍵 {len(vanilla)}（ItemName 檔域 {len(vanilla_items)}）")
    print()
    print(f"上游 EN 鍵 {tot['en']}  → 缺口 {tot['en_gap']}")
    print(f"script 物品名 {tot['dn']}  → **可補的確證可見缺口 {tot['dn_gap']}**（精確比對 fullType）")
    print(f"  （另扣除 {tot['dn_idonly']} 筆 DisplayName 等於 item id 或為空白＝上游沒給真英文名）")
    print("MOD Lua 口徑：schema 10 起停用，不納入缺口、排序或 artifact")
    print(f"script 引用鍵 {tot['sk']}  → **全庫無有效 .json 定義的缺口 {tot['sk_gap']}**"
          f"（其中 {tot['sk_gap_en']} 個死檔／.txt 有英文可用；路由不到檔的另有 {tot['sk_unrouted']} 個）")
    for wid, g in sorted(sk_gaps.items(), key=lambda x: (-len(x[1]), x[0]))[:10]:
        print(f"    {wid}：{len(g)} 個，例 {list(g)[:3]}")
    if sk_undec:
        gone = sum(1 for v in sk_undec.values() if v.startswith("已下架"))
        print(f"⚠️ {len(sk_undec)} 個 mod 的 script 引用鍵**不可判定**（state 未達 schema "
              f"{SCRIPT_KEY_SCHEMA}；其中 {gone} 個已下架、無法重抽）→ 跑 `tracker.py backfill-en` 重抽")
    if en_stale:
        # 物品名不一致另計 blind；其餘（translate_en、退役／未知 kind）獨立通報。
        print()
        print(f"⚠️ {len(en_stale)} 個 mod 的非物品名／非現行 record 鏡像與 state 不一致"
              f"（共 {sum(n for _, n in en_stale)} 筆）→ 跑 `tracker.py backfill-en` 重抽消除：")
        for wid, n in sorted(en_stale, key=lambda x: -x[1])[:10]:
            print(f"    {wid}：{n} 筆")
    if blind:
        # 每種成因對應不同行動，混在一起就會給出假保證（對 parser 漏判與上游格式錯誤
        # 說「重抽即消除」，人會白燒一輪 backfill 而不去修真正的東西）。
        # `stale_schema`（號稱現行 schema 卻仍是裸 key）**必須列進來**：它就是「extractor
        # 升級後 state 沒真正重抽」，重抽該 mod 即消除（見 `_item_dn_stats`）。漏了它，
        # `kinds == {"stale_schema"}` 的 mod 一項行動分類都不落——`refetch_blind` 不收、
        # parser／upstream 也不收，於是它只出現在總數與明細列表裡而沒有任何指示；`_pri`
        # 還會把它排到「需要動手修 parser／回報上游」那批前面，把真正要動手的擠出預覽。
        REFETCHABLE = {"schema", "stale_schema", "mirror", "stale_state"}
        refetch_blind = [b for b in blind if b[2] <= REFETCHABLE]
        parser_blind = [b for b in blind if "unknown_module" in b[2]]
        upstream_blind = [b for b in blind if "malformed" in b[2]]
        stale_blind = [b for b in blind if "stale_state" in b[2]]
        print()
        print(f"⚠️ {len(blind)} 個 mod 的物品名缺口**不可判定**（共 {tot['dn_blind']} 筆，"
              "未計入上方缺口，也不算零缺口）：")
        # **部分數字與上方「script 物品名」不是同一個宇宙，別直接加減**：`schema` 桶用
        # `len(dn_keys) or item_keys`——schema 5–8 有 `script_item_dn`，那些鍵**同時**進
        # total 與 blind；只有 schema 3/4（只有 `script_item`）的 blind 不在 total 裡。
        # 實測 910 筆 blind 中 479 筆在 total 內、431 筆跨宇宙。
        print("  （schema 3/4 的 blind 計的是 `script_item` 裸名鍵、不在上方 total 宇宙內；"
              "schema 5–8 的則同時計入兩邊，勿直接加減）")
        if refetch_blind:
            # 標籤要涵蓋 `stale_state` 與 `stale_schema`——它們也在 `REFETCHABLE` 裡，只寫
            # 「schema 落後／鏡像缺值」會讓 `kinds == {"stale_state"}`／`{"stale_schema"}`
            # 的 mod 被算進一個名不符實的分類。
            print(f"  · {len(refetch_blind)} 個純屬 schema 落後／裸 key 殘留／鏡像缺值／"
                  "state 不一致 → 跑 `tracker.py backfill-en` 重抽即消除")
        if stale_blind:
            # **不寫「其中」**：`stale_blind` 自 blind 全集算，kinds 同時含 unknown_module
            # 的 mod 不在 `refetch_blind` 裡卻仍被算進來，「其中」會讓兩個數字對不上。
            print(f"  · {len(stale_blind)} 個有**鏡像與 state 不一致**（backfill 中斷殘跡）"
                  " → 重抽該 mod 即消除，但在那之前它的缺口數是低報的")
        if parser_blind:
            print(f"  · {len(parser_blind)} 個有 module 未解出（`?.` 鍵）"
                  " → **重抽無效**，多半是上游 module 標頭格式錯、引擎同樣不載入；"
                  "確認是引擎接受的寫法才改 `_module_spans`")
        if upstream_blind:
            print(f"  · {len(upstream_blind)} 個有上游 DisplayName 夾帶下一欄（無尾逗號）"
                  " → **重抽無效**，是上游 script 格式錯誤，只能回報上游或個案處理")
        # 需要動手的兩類排前面，不該被 schema 雜訊擠出預覽
        def _pri(b):
            return (not (b[2] - REFETCHABLE), b[0])
        for wid, why, _k in sorted(blind, key=_pri)[:15]:
            print(f"    {wid}：{why}")
        if len(blind) > 15:
            print(f"    ...（還有 {len(blind) - 15} 個）")
    print()
    top = args.limit or 30
    print(f"=== 依「JSON／script 可補缺口」排序 Top {top} ===")
    print(f"{'workshop_id':>12} {'EN缺':>6} {'物品名':>6}  範例")
    order = sorted(rows, key=lambda r: (-r["dn_gap"], -r["en_gap"]))
    for r in order[:top]:
        print(f"{r['wid']:>12} {r['en_gap']:>6} {r['dn_gap']:>6}  "
              f"{[x[:24] for x in r['samples'][:3]]}")
    if args.out:
        write_json(Path(args.out), {
            "schema": {"extractor": EXTRACTOR_SCHEMA, "lua_tracking": "disabled"},
            "totals": tot,
            "state_mirror_incoherent": {wid: n for wid, n in sorted(en_stale)},
            "undecidable": {wid: {"why": why, "kinds": sorted(kinds)}
                            for wid, why, kinds in blind},
            "script_key": {"gaps": sk_gaps, "undecidable": dict(sorted(sk_undec.items()))},
            "mods": {r["wid"]: {"en": r["en"], "en_gap": r["en_gap"],
                                "item_dn": r["dn"], "item_dn_gap": r["dn_gap"]}
                     for r in rows},
        })
        print(f"\n明細 → {args.out}")
    return 0


def backfill_done(st: dict | None, mirror: Path) -> bool:
    """該 mod 的 `sources/en` 鏡像是否與 state 完全對齊（backfill 續跑的跳過判準）。

    **必須比對鏡像內容，不能只看「檔案存在」**：`--force` 重抽已是現行 schema 的 mod 時，
    schema 標記兩邊相同，只看存在性會把「鏡像已是新版、state 仍是舊版」判成已完成 → 該
    mod 永久不重抽，而 coverage 以舊 state 的 records 當宇宙，新增的 item 既不進 gap 也不
    進 blind＝#221 的靜默零缺口重演。

    逐 rid 比對**值 hash**（state 的 record 值就是 `sha256(value)[:12]`，見
    `records_to_map`）。只比鍵集不夠：上游若只改文本、鍵集不變，鏡像已是新值而 state 仍是
    舊 hash 的組合照樣會被判「已完成」。

    **能力邊界（設計上由寫序負責，不是本函式）**：只變更非鏡像 kind
    （`lua_gettext`／`script_item`／`script_craftRecipe`…）時鏡像內容不變，本函式無從察覺。
    關住那個窗口的是 `cmd_backfill_en` 的**每個 mod state-first 原子落盤**——state 一落地
    就代表該輪全部 record 已記下，中斷不會留下「新 record 只存在於記憶體」的狀態。若改回
    批次 checkpoint 或鏡像先寫，這個失效模式就會回來，而本函式攔不到。
    """
    # `st` 本身也要驗：非 dict 時 `.get()` 直接拋 AttributeError，而本函式在 `cmd_backfill_en`
    # 建 `todo` 時被呼叫——那在 per-mod 失敗處理之前，整批會直接中止。
    if not isinstance(st, dict) or st.get("extractor_schema") != EXTRACTOR_SCHEMA:
        return False
    recs = st.get("records")
    # **形狀壞損一律判「未完成」**：容器非 dict、未知／歷史 kind、缺分隔符、
    # 空路徑或空 key 都不得被當成 schema 10 的完成證據。
    if not isinstance(recs, dict):
        return False
    for rid in recs:
        kind, s1, rest = rid.partition("|")
        relpath, s2, key = rest.partition("|")
        if kind not in CURRENT_EXTRACTOR_KINDS or not s1 or not s2 or not relpath or not key:
            return False
    if HASH_ONLY in st:  # 沒有鏡像可比，完成＝基準可用而且沒有誤放的底稿
        return hash_only_state_problem(st) is None and not mirror.exists()
    want = {r for r in recs if r.split("|", 1)[0] in TEXT_BEARING_KINDS}
    if not want:
        # 合法無檔的兩種情形，缺一即會每輪重抓（實測曾有 7 個 mod 卡在第二種）：
        #   1. 語料整個為空（empty_corpus）
        #   2. 語料非空但**全是不進鏡像的 kind**（純 script_item/craftRecipe 的 mod）
        # 兩者都**要求鏡像不存在**：上游把文本全數移除時，若 `unlink` 前中斷或刪檔失敗，
        # 舊鏡像會殘留而 state 已宣告無文本；只看 state 就會永久跳過、鏡像永遠不清。
        return (bool(st.get("empty_corpus")) or bool(recs)) and not mirror.exists()
    if not mirror.is_file():
        return False
    try:
        mir = load_json(mirror)
    except (ValueError, OSError):
        return False
    return texts_match(recs, mir)


def texts_match(records: dict, texts: object) -> bool:
    """`{rid: 英文}` 是否剛好是 state 裡每一筆帶文字的 record：不多、不少、值也對。"""
    want = {r for r in records if r.split("|", 1)[0] in TEXT_BEARING_KINDS}
    return isinstance(texts, dict) and want == set(texts) and all(
        isinstance(texts[r], str) and value_hash(texts[r]) == records[r] for r in want)


# ============================================================
# 命令：backfill-en（一次性全量 EN 落地）
# ============================================================
def cmd_backfill_en(args) -> int:
    """全量補齊 sources/en 並重建 hash baseline；逐 mod state-first，可續跑。"""
    if args.steamcmd is None:
        print("❌ backfill-en 需 --steamcmd 指定 steamcmd 路徑。", file=sys.stderr)
        return 1
    steamcmd = Path(args.steamcmd)
    install_dir = resolve_install_dir(args.install_dir)
    watchlist = load_watchlist()
    corpus_state = load_corpus_hashes()
    attribution = load_attribution_keys()
    items = watchlist.get("items", {})
    only = {w.strip() for w in (args.only or "").split(",") if w.strip()}
    # 只有點名的 wid 可以從零建基準
    flagged = check_hash_only(corpus_state, set(items) - only)
    if gone_only := (only & flagged) - set(items):
        raise HashOnlyPolicyError(f"{'、'.join(sorted(gone_only))} 不在 watchlist（先跑 gen-watchlist）")

    wids = [w for w in items if w != AS1_WORKSHOP_ID]
    ts_items = load_timestamps().get("items", {})
    gone = [w for w in wids if ts_items.get(w, {}).get("removed")]
    if gone and not args.only:
        print(f"跳過已下架 {len(gone)} 個（Workshop 已移除，抓不到）：{','.join(gone)}")
        wids = [w for w in wids if w not in gone]
    if args.only:
        wids = [w for w in wids if w in only]
    if args.limit:
        wids = wids[:args.limit]

    def is_done(wid: str) -> bool:
        return backfill_done(
            corpus_state.get("mods", {}).get(wid), EN_TEXT_DIR / f"{wid}.json")

    todo = [w for w in wids if args.force or not is_done(w)]
    print(f"backfill-en：watchlist {len(wids)} 個 mod，待處理 {len(todo)}"
          f"（已完成 {len(wids) - len(todo)}）")
    if not todo:
        return 0
    EN_TEXT_DIR.mkdir(parents=True, exist_ok=True)

    failed: list[str] = []
    pending_plans: list[dict] = []
    pending_updates: dict[str, dict] = {}
    pending_texts: dict[str, dict] = {}
    done = 0
    for i, wid in enumerate(todo, 1):
        mod_ids = items.get(wid, {}).get("mod_ids", [])
        print(f"[{i}/{len(todo)}] {wid} …", flush=True)
        item_dir = None
        try:
            item_dir = steamcmd_download(wid, steamcmd, install_dir)
            if item_dir is None:
                print(f"  ⚠️ 下載失敗，跳過（可重跑）：{wid}", file=sys.stderr)
                failed.append(wid)
                continue
            records = drop_self_read(wid, extract_corpus(item_dir))
            if wid in flagged and not any(r[0] in TEXT_BEARING_KINDS for r in records):
                raise ValueError("只存雜湊的模組抽不到任何文字")
            plan, new_state = build_layer_a_plan(
                wid, mod_ids, records, corpus_state, attribution, wid in flagged)
            found_ids = extract_mod_ids(item_dir)
            if found_ids:
                new_state["mod_ids"] = found_ids
            if not records:
                new_state["empty_corpus"] = True
            texts = {} if wid in flagged else {
                f"{kind}|{relpath}|{key}": value
                for kind, relpath, key, value in sorted(records)
                if kind in TEXT_BEARING_KINDS
            }
            # backfill 不開 issue；plan 與對應 state/mirror 一起持久化。`tracker.py issue`
            # 只在 issue 成功後套用 baseline，故不吞訊號，也不形成永久重試迴圈。
            if plan is not None:
                pending_plans.append(plan)
                pending_updates[wid] = new_state
                if wid not in flagged:
                    pending_texts[wid] = texts
                failed.append(wid)
                print(
                    f"  ⚠️ {wid} 真正上游語料有變，已排入 {BACKFILL_PLANS_JSON}；"
                    "執行 `tracker.py issue --in` 該檔即可完成 issue 與 baseline 遷移。",
                    file=sys.stderr,
                )
                continue

            corpus_state.setdefault("mods", {})[wid] = new_state
            corpus_state["schema_version"] = SCHEMA_VERSION
            corpus_state["extractor_schema"] = EXTRACTOR_SCHEMA
            write_corpus_hashes(corpus_state, wids=[wid])
            if texts:
                write_json(EN_TEXT_DIR / f"{wid}.json", texts)
            else:
                (EN_TEXT_DIR / f"{wid}.json").unlink(missing_ok=True)
            kinds: dict[str, int] = {}
            for record in records:
                kinds[record[0]] = kinds.get(record[0], 0) + 1
            print(f"  ✓ {len(records)} 筆（鏡像 {len(texts)}）{kinds}")
            done += 1
        except (ValueError, OSError, subprocess.SubprocessError) as exc:
            detail = "" if wid in flagged else f": {exc}"
            print(f"  ⚠️ 處理失敗，跳過：{wid}：{type(exc).__name__}{detail}",
                  file=sys.stderr)
            failed.append(wid)
        finally:
            if item_dir is not None and _within_scratch(item_dir):
                shutil.rmtree(item_dir, ignore_errors=True)

    if pending_plans:
        pending_ids = [plan["workshop_id"] for plan in pending_plans]
        write_json(BACKFILL_PLANS_JSON, {
            "generated_at": now_iso(),
            "plans": pending_plans,
            "ok_ids": pending_ids,
            "removed": [],
            "meta": {},
            "corpus_updates": pending_updates,
            "en_texts": pending_texts,
            "hash_only_base": _hash_only_bases(corpus_state, pending_updates, flagged),
            "failed_ids": [],
        })
        print(f"待套用 issue plan → {BACKFILL_PLANS_JSON}")

    print(f"\n完成 {done}/{len(todo)}；失敗 {len(failed)}")
    if failed:
        print("失敗清單（重跑本指令即續傳）：" + ",".join(failed))
    return 1 if failed else 0


# ============================================================
# 命令：fetch-en／check-leak（只存雜湊的模組：補翻時在本機取英文、提交前查外洩）
# ============================================================
def _git_text(*args: str) -> str:
    proc = subprocess.run(["git", "-c", "core.quotepath=off", *args], capture_output=True,
                          encoding="utf-8", errors="replace", cwd=str(PROJECT_ROOT))
    if proc.returncode != 0:
        raise HashOnlyPolicyError(f"git {args[0]} 失敗（{' '.join(args[1:])}）：{proc.stderr.strip()}")
    return proc.stdout


def _effective_text(recs: dict, texts: dict) -> dict[str, dict[str, str]]:
    """`{檔|鍵: {mod root: 引擎勝出的文字}}`：沿用 prep 的收斂，另加它不收的地圖名檔。

    prep 的收斂也收遊戲不讀的位置（`UI_EN.txt`、放錯檔的鍵），同鍵時會蓋住遊戲真的顯示的那句；
    兩者不同就另列一筆 `<mod root>（遊戲顯示）`，哪一句變了都看得到。
    """
    import prep_mod_strings as prep  # lazy：prep 反向 import tracker
    eff = resolve_effective_branches(recs)
    names: dict[str, dict[str, str]] = {}
    for (owner, item), text in winning_dn_text(recs, texts, eff, is_eff=prep.branch_ok).items():
        names.setdefault(owner, {})[item] = text
    dn = {owner: _item_dn_stats(EXTRACTOR_SCHEMA, set(t), t, set(), set())["gap"]
          for owner, t in names.items()}
    out: dict[str, dict[str, str]] = {}
    for rid in sorted(recs, key=lambda r: _branch_tag(r) != "common"):
        kind, _, rest = rid.partition("|")
        rel, _, key = rest.partition("|")
        stem = _key_stem(rel.rpartition("/")[2])
        if (kind == "translate_en" and key in ("title", "description") and rel.endswith(".json")
                and prep.target_file(stem, key) is None and prep.branch_ok(rid, eff)):
            owners = out.setdefault(f"{stem}|{key}", {})
            if texts[rid].strip():
                owners[owner_of(rid)] = texts[rid]
            elif texts[rid]:
                owners.pop(owner_of(rid), None)  # 純空白會蓋掉前一個，空字串不會
    for (owner, fk), text in prep.converge_owner(
            recs, texts, eff, vanilla=set(), dn_gap=dn).items():
        out.setdefault(fk, {})[owner] = text

    def runtime(rid: str) -> bool:
        kind, rel, key = rid.split("|", 2)
        name = rel.rpartition("/")[2]
        stem = name.removesuffix(".json")
        return kind == "script_item_dn" or prep.loadable_json(name) and prep.target_file(stem, key) == stem

    shown = {rid: digest for rid, digest in recs.items() if runtime(rid)}
    for (owner, fk), text in prep.converge_owner(shown, texts, eff, vanilla=set(), dn_gap=dn).items():
        if out.setdefault(fk, {}).get(owner) != text:
            out[fk][f"{owner}（遊戲顯示）"] = text
    return {fk: owners for fk, owners in out.items() if owners}


def _reviewed_commit(wid: str, rel_path: str) -> str:
    """譯文已經對到的那版基準（own 目錄 metadata 的 `en_reviewed`）在哪個 commit。"""
    want = load_json(SOURCES / "mods" / wid / "metadata.json").get("en_reviewed")
    for sha in _git_text("log", "--format=%H", "--diff-filter=AM", "--", rel_path).split():
        if want and json.loads(_git_text("show", f"{sha}:{rel_path}"))["corpus_hash"] == want:
            return sha
    raise HashOnlyPolicyError(f"{wid} 的 metadata.json 沒有 en_reviewed，或歷史裡找不到那版基準；"
                              "用 --since 指定譯文對到的那個 commit")


def cmd_fetch_en(args) -> int:
    """抓只存雜湊的模組的現行英文到本機忽略目錄，列出譯文對到的那版到現在差了哪些鍵。

    起算點＝own 目錄 metadata 的 `en_reviewed`（譯文已對到的 `corpus_hash`；追蹤器的基準只代表
    看到過，不代表翻完），`--since` 可另外指定。寫 `.omc/tmp/en_private/<wid>/`：`en.json`（給
    prep）、`work.json`（新增／改過附新英文與現有中文、刪掉；`other` 是其餘有變的 rid：物品、車輛，
    或遊戲不讀的位置）、`seen.json`（這個工作區抓過的每一版的 5 字片段，給 check-leak）。
    上游比 repo 的基準新時順手更新工作區的 state，prep 才驗得過；那份要和譯文同一個 commit。
    舊英文不存在，所以「改過」只知道雜湊不同。
    """
    wid = (args.only or "").strip()
    if not (args.steamcmd and wid.isdigit()):
        print("❌ fetch-en 需 --only <一個 wid>、--steamcmd。", file=sys.stderr)
        return 1
    corpus_state = load_corpus_hashes()
    if wid not in check_hash_only(corpus_state, {wid}):
        print(f"❌ {wid} 不是只存雜湊的模組，英文直接看 sources/en/{wid}.json。", file=sys.stderr)
        return 1
    out_dir = EN_PRIVATE_DIR / wid
    en_path, work_path, seen_path = (out_dir / f"{n}.json" for n in ("en", "work", "seen"))
    for path in (en_path, work_path, seen_path):
        _git_text("check-ignore", "-q", str(path))  # 沒被忽略或已受版控都不寫
    for path in (en_path, work_path):  # 先清：這次失敗時不得留下上一次的工作檔被誤用
        path.unlink(missing_ok=True)
    state_path = EN_CORPUS_HASHES_DIR / f"{wid}.json"
    state_rel = state_path.relative_to(PROJECT_ROOT).as_posix()
    since = _git_text("rev-parse", "--verify",
                      f"{args.since or _reviewed_commit(wid, state_rel)}^{{commit}}").strip()
    _git_text("merge-base", "--is-ancestor", since, "HEAD")
    old = json.loads(_git_text("show", f"{since}:{state_rel}"))
    if why := hash_only_state_problem(old):
        raise HashOnlyPolicyError(f"{since[:12]} 的 {wid} 基準不能用：{why}")

    item_dir = steamcmd_download(wid, Path(args.steamcmd), resolve_install_dir(args.install_dir))
    if item_dir is None:
        print(f"❌ 下載失敗：{wid}", file=sys.stderr)
        return 1
    records = drop_self_read(wid, extract_corpus(item_dir))
    _, new = build_layer_a_plan(wid, [], records, {"mods": {}}, set(), True)
    if ids := extract_mod_ids(item_dir):
        new["mod_ids"] = ids
    if why := hash_only_state_problem(new):
        raise HashOnlyPolicyError(f"{wid} 這次抓到的內容不能當基準：{why}")
    texts = {f"{kind}|{rel}|{key}": value for kind, rel, key, value in records
             if kind in TEXT_BEARING_KINDS}

    before = _effective_text(old["records"], hash_only_mirror(old))
    now = _effective_text(new["records"], texts)

    def same(fk: str) -> bool:
        # 上游只改資料夾名時 root 會換，所以比整組文字；兩邊都有的 root 再逐一比
        a, b = ({o: as_hash_token(v) for o, v in side[fk].items()} for side in (before, now))
        return set(a.values()) == set(b.values()) and all(a[o] == b[o] for o in a.keys() & b.keys())

    shipped: dict[Path, dict] = {}

    def rows(keys) -> list[dict]:
        out = []
        for fk in sorted(keys):
            stem, _, key = fk.partition("|")
            row = {"key": fk}
            for lang, base in (("ch", SOURCES / "ch"), ("cn", SOURCES / "mods" / wid / "CN")):
                path = base / f"{stem}.json"
                if path not in shipped:
                    shipped[path] = load_json(path) if path.is_file() else {}
                row[lang] = shipped[path].get(key)
            if fk in now:
                row["en"] = now[fk]
            out.append(row)
        return out

    work = {
        "wid": wid, "since": since, "old_hash": old["corpus_hash"], "new_hash": new["corpus_hash"],
        "added": rows(now.keys() - before.keys()),
        "changed": rows(fk for fk in now.keys() & before.keys() if not same(fk)),
        "removed": rows(before.keys() - now.keys()),
    }
    listed = {r["key"].partition("|")[2] for k in ("added", "changed", "removed") for r in work[k]}
    work["other"] = sorted({rid for rid, _ in old["records"].items() ^ new["records"].items()
                            if rid.split("|", 2)[2] not in listed})
    seen = set(load_json(seen_path)) if seen_path.is_file() else set()
    for path in item_dir.rglob("*"):  # 授權管的是全部文字：說明檔與 Lua 字串裡的英文也不得外流
        if path.suffix.lower() in (".lua", ".json", ".txt", ".info", ".md", ".xml"):
            text = path.read_text(encoding="utf-8", errors="replace")
            if path.suffix.lower() == ".lua":  # 只取字串；程式碼的片段和本 repo 的程式會誤撞
                text = "\u3000".join(m[0] for rx in (_LUA_STRING_RE, _LUA_LONG_STRING_RE) for m in rx.finditer(text))
            seen |= {" ".join(g) for g in _leak_grams(text)}
    write_json(seen_path, sorted(seen))
    write_json(en_path, texts)
    write_json(work_path, work)
    print(f"{wid}：{since[:12]} 到現行版，新增 {len(work['added'])}、改過 {len(work['changed'])}、"
          f"刪掉 {len(work['removed'])}；其餘有變的位置 {len(work['other'])} 筆（見 work.json `other`）\n"
          f"  英文與工作檔在 {out_dir}，上游全文在 {item_dir}（都不進版控，不得外傳）")
    if corpus_state["mods"][wid]["corpus_hash"] != new["corpus_hash"]:
        write_json(state_path, new)
        print(f"  上游比 repo 的基準新，已更新工作區的 {state_path.name}；必須和譯文同一個 commit 提交")
    if old["corpus_hash"] != new["corpus_hash"]:
        print(f"  全部處理完才把 sources/mods/{wid}/metadata.json 的 en_reviewed 改成 {new['corpus_hash']}")
    return 0


_LUA_LONG_STRING_RE = re.compile(r"\[(=*)\[.*?\]\1\]", re.DOTALL)


def _leak_grams(text: str) -> set[tuple[str, ...]]:
    """連續 5 個英文字的片段；中文字、JSON 鍵值交界隔開的不算同一句，數字多於字母詞的不算英文。"""
    out: set[tuple[str, ...]] = set()
    text = re.sub(r"\\u([0-9a-fA-F]{4})", lambda m: chr(int(m[1], 16)), html.unescape(text))
    text = re.sub(r"[’‘']|https?://\S+", "", text)
    for seg in re.split(r'[\u3000-\u9fff]+|":\s*"?', text):
        # 只拿掉沒有空白的標記（`<LINE>`、`{sib.his}`）；HTML 屬性與程式碼大括號裡的字要留著比
        seg = re.sub(r"<[^<>\s]*>|\{[^{}\s\"]*\}|%\d*\$?[a-zA-Z0-9]?|\\[nrt]", " ", seg)
        # 路徑整串算一個字，不然每條 `media/lua/shared/…` 都會命中
        words = [w.lower().strip(".-/") for w in re.findall(r"[A-Za-z0-9_][\w.\-/]*", seg, re.ASCII)]
        out |= {g for g in zip(*(words[i:] for i in range(5))) if sum(w[:1].isalpha() for w in g) > 2}
    return out


def _added_lines(diff: str) -> dict[str, list[tuple[int, str]]]:
    """unified diff → `{檔名: [(行號, 新增的那一行), …]}`。"""
    out: dict[str, list[tuple[int, str]]] = {}
    path, line_no, left = "", 0, 0
    for line in diff.split("\n"):
        if left and line.startswith("+"):  # 區塊內的 `+++ …` 是新增了 `++ …`，不是檔頭
            out.setdefault(path, []).append((line_no, line[1:]))
            line_no, left = line_no + 1, left - 1
        elif line.startswith("+++ "):
            path = line[6:]
        elif m := re.match(r"@@ -\S+ \+(\d+)(?:,(\d+))? @@", line):
            line_no, left = int(m[1]), int(m[2] or 1)
    return out


def cmd_check_leak(args) -> int:
    """提交、推送、貼文之前：查有沒有夾帶只存雜湊的模組連續 5 個字以上的英文。

    查已暫存的新增內容；給 `--since` 另查那之後每個 commit 的訊息與新增內容（先加後刪也算外洩）；
    給檔名另查該檔（公開 HTML、關單留言）。只印位置，不印內容。四個字以下的短句、物品名比不到。
    """
    wid = (args.only or "").strip()
    state = load_hash_only(wid) if wid.isdigit() else None
    en_path, seen_path = EN_PRIVATE_DIR / wid / "en.json", EN_PRIVATE_DIR / wid / "seen.json"
    texts = load_json(en_path) if state and en_path.is_file() else None
    if state is None or not seen_path.is_file() or not texts_match(state["records"], texts):
        print("❌ check-leak 需 --only <只存雜湊的 wid>，而且要有和現行基準相符的英文可比"
              "（先跑 tracker.py fetch-en）。", file=sys.stderr)
        return 1
    grams = {tuple(g.split(" ")) for g in load_json(seen_path)}.union(*map(_leak_grams, texts.values()))
    if not grams:
        print(f"❌ {en_path} 沒有可比對的句子，無法判斷有沒有外洩。", file=sys.stderr)
        return 1
    total = len(grams)
    plain = ("--no-color", "--no-ext-diff", "--unified=0")
    places = [(f"已暫存 {path}", rows) for path, rows in _added_lines(
        _git_text("diff", "--cached", *plain)).items()]
    if args.since:
        for sha in _git_text("rev-list", f"{args.since}..HEAD").split():
            message = _git_text("log", "-1", "--format=%B", sha)
            places.append((f"{sha[:12]} 的 commit 訊息", list(enumerate(message.split("\n"), 1))))
            places += [(f"{sha[:12]} {path}", rows) for path, rows in _added_lines(
                _git_text("show", "-m", "--format=", *plain, sha)).items()]
    for name in args.files:
        text = Path(name).read_text(encoding="utf-8", errors="replace")
        places.append((name, list(enumerate(text.split("\n"), 1))))
    # 整段一起比，折行也抓得到。別的公開模組也有的片段（常見句）不算，不然每批都誤報
    joined = [_leak_grams("\n".join(line for _, line in rows)) & grams for _, rows in places]
    if hot := set().union(*joined):
        for path in EN_TEXT_DIR.glob("*.json"):
            hot.difference_update(*map(_leak_grams, load_json(path).values()))
    grams = hot
    hits: list[str] = []
    for (where, rows), found in zip(places, joined):
        if found & grams:
            hits += [f"{where}:{n}" for n, line in rows if _leak_grams(line) & grams] or [f"{where}（跨行）"]
    print(f"{'❌' if hits else '✅'} {wid} 的英文 5 字片段 {total} 種；檢查 "
          f"{sum(len(rows) for _, rows in places)} 行，命中 {len(hits)} 處")
    for where in hits[:50]:
        print(f"   {where}")
    if len(hits) > 50:
        print(f"   …另有 {len(hits) - 50} 處")
    return 1 if hits else 0


# ============================================================
# 命令：self-test（二十六情境 mock 測試，assert-based）
# ============================================================
def cmd_self_test() -> int:
    print("=" * 60)
    print("self-test：二十六情境 mock 測試")
    print("=" * 60)

    def rec(kind, rel, key, val):
        return (kind, rel, key, val)

    # 情境 1：首跑無基準 → 靜默 baseline、零 issue
    new_records = [rec("translate_en", "Items_EN.json", "Base.Axe", "Axe")]
    plan, state = build_layer_a_plan("111", ["ModA"], new_records, {"mods": {}}, set())
    assert plan is None, "情境1：首跑應靜默無 issue"
    assert state["records"], "情境1：baseline 應記錄語料"
    print("  ✅ 情境1 首跑靜默 baseline：無 issue、已建 baseline")

    # 情境 2：As1 有 diff → 待同步
    as1_new = [rec("translate_cn", "IG_UI_CN.json", "IGUI_x", "新值")]
    repo_now = [rec("translate_cn", "IG_UI_CN.json", "IGUI_x", "舊值")]
    b_plan = build_layer_b_plan(as1_new, repo_now)
    assert b_plan is not None and b_plan["type"] == ISSUE_TYPE_SYNC, "情境2：應開待同步 issue"
    assert AS1_WORKSHOP_ID in b_plan["body"], "情境2：body 應含 As1 id"
    print("  ✅ 情境2 As1 diff → 待同步 issue")

    # 情境 3：原 mod 全語料 diff（含新增鍵）→ 可能過時
    corpus_state = {"mods": {"222": {
        "corpus_hash": "old", "extractor_schema": EXTRACTOR_SCHEMA,
        "records": records_to_map([rec("translate_en", "Items_EN.json", "Base.Axe", "Axe")]),
    }}}
    new3 = [
        rec("translate_en", "Items_EN.json", "Base.Axe", "Axe"),
        rec("translate_en", "Items_EN.json", "Base.Saw", "Saw"),   # 新增鍵
        rec("script_item", "items.txt", "Base.Hammer", "Base.Hammer"),  # 新增
    ]
    attribution = {"Items_EN.json|Base.Saw"}  # attribution key 形狀為『檔名|鍵』（As1 已翻譯 Base.Saw）
    plan3, _st3 = build_layer_a_plan("222", ["ModB"], new3, corpus_state, attribution)
    assert plan3 is not None and plan3["type"] == ISSUE_TYPE_STALE, "情境3：應開可能過時 issue"
    assert "新增" in plan3["body"], "情境3：body 應含新增分類"
    assert "已翻譯" in plan3["body"], "情境3：新增鍵應標註 As1 已翻譯"
    print("  ✅ 情境3 原 mod 全語料 diff（含新增鍵）→ 可能過時，含 As1 翻譯標註")

    # 情境 4：純時間戳變動、語料一致 → 不開
    same_records = [rec("translate_en", "Items_EN.json", "Base.Axe", "Axe")]
    corpus_state4 = {"mods": {"333": {
        "corpus_hash": corpus_hash(same_records),
        "extractor_schema": EXTRACTOR_SCHEMA,
        "records": records_to_map(same_records),
    }}}
    plan4, _st4 = build_layer_a_plan("333", ["ModC"], same_records, corpus_state4, set())
    assert plan4 is None, "情境4：語料一致不應開 issue"
    print("  ✅ 情境4 純時間戳無語料 diff → 不開 issue")

    # 情境 5：同 (mod,類型) 新 hash → 追加 comment（非新開）；同 hash → skip
    class FakeGh:
        def __init__(self):
            self.issues: dict[int, dict] = {}
            self.comments: list[tuple[int, str]] = []
            self._next = 1

        def create_issue(self, title, body):
            n = self._next
            self._next += 1
            self.issues[n] = {"number": n, "title": title, "body": body}
            return n

        def add_comment(self, number, body):
            self.comments.append((number, body))

        def update_body(self, number, body):
            self.issues[number]["body"] = body

        def ensure_label(self):
            pass

        def close_issue(self, number, comment):
            self.comments.append((number, comment))
            self.issues.pop(number)

    fake = FakeGh()
    existing_body = make_marker(ISSUE_TYPE_STALE, "222", "OLDHASH") + "\n舊摘要"
    fake.issues[7] = {"number": 7, "title": "[可能過時] ModB", "body": existing_body}
    index = index_issues([fake.issues[7]])
    # 同 hash → skip
    same_plan = {"type": ISSUE_TYPE_STALE, "workshop_id": "222", "content_hash": "OLDHASH",
                 "title": "t", "body": "b", "comment": "c"}
    assert apply_issue_plan(same_plan, index, fake, dry_run=False) == "skip", "情境5a：同 hash 應 skip"
    # 新 hash → comment（非 new）
    new_plan = {"type": ISSUE_TYPE_STALE, "workshop_id": "222", "content_hash": "NEWHASH",
                "title": "t2", "body": make_marker(ISSUE_TYPE_STALE, "222", "NEWHASH") + "\n新摘要",
                "comment": "有新變更"}
    assert apply_issue_plan(new_plan, index, fake, dry_run=False) == "comment", "情境5b：新 hash 應 comment"
    assert fake.comments and fake.comments[0][0] == 7, "情境5：comment 應加到既有 issue #7"
    assert "NEWHASH" in fake.issues[7]["body"], "情境5：body 摘要應更新為新 hash"
    print("  ✅ 情境5 同(mod,類型) 同 hash skip、新 hash 追加 comment 不新開")

    # 情境 6：併發雙跑 → fetch-rebase 重試（第一次 push non-fast-forward，rebase 後成功）
    calls: list[list[str]] = []
    push_attempts = {"n": 0}

    def fake_git(cmd_args):
        calls.append(cmd_args)
        verb = cmd_args[0]
        if verb == "add":  # 比照真 git：pathspec 不存在即 rc=128（防 sources/en 類缺目錄 bug 再漏）
            missing = [
                p for p in cmd_args[1:]
                if not p.startswith("-") and not (PROJECT_ROOT / p).exists()
            ]
            if missing:
                return 128, "", f"fatal: pathspec '{missing[0]}' did not match any files"
            return 0, "", ""
        if verb == "diff":  # diff --cached --quiet：rc=1 表有變更
            return 1, "", ""
        if verb == "push":
            push_attempts["n"] += 1
            if push_attempts["n"] == 1:
                return 1, "", "! [rejected] (non-fast-forward)"  # 他跑先推
            return 0, "", ""
        return 0, "", ""

    status = commit_state_with_retry(
        ["tracker-state/timestamps.json"], "test", branch="main",
        git=fake_git, sleep=lambda _s: None,
    )
    assert status == COMMIT_OK, "情境6：rebase 後應 push 成功"
    assert push_attempts["n"] == 2, "情境6：應在 non-ff 後重試一次 push"
    verbs = [c[0] for c in calls]
    assert verbs.count("fetch") >= 2 and verbs.count("rebase") >= 2, "情境6：每次重試前應 fetch+rebase"
    print("  ✅ 情境6 併發 non-fast-forward → fetch-rebase 重試後成功、無重複 commit")

    # 情境 6b：生產 commit pathspec 必須存在於工作樹（sources/en 需有 .gitkeep 佔位，
    # 否則零 EN 落地日的 git add 會 pathspec 失敗、state 永遠 commit 不出去）。
    # 另驗 manifest 生成物有進 pathspec——排程刷 sources/en 卻不重生／不提交
    # SUPPORTED_MODS.md，「覆寫本體」欄就靜默過期而三道 gate 全綠（c8f5064 實例）。
    prod_paths = state_add_paths()
    for p in prod_paths:
        assert (PROJECT_ROOT / p).exists(), f"情境6b：生產 commit pathspec 不存在：{p}"
    for out in MANIFEST_OUTPUTS:
        assert out in prod_paths, f"情境6b：manifest 生成物未進 state commit pathspec：{out}"
    status = commit_state_with_retry(prod_paths, "test", branch="main",
                                     git=fake_git, sleep=lambda _s: None)
    assert status == COMMIT_OK, "情境6b：生產 pathspec 組合應可 add"
    print("  ✅ 情境6b 生產 commit pathspec（含 sources/en 與 manifest 生成物）存在且可 add")

    # 情境 7：空 baseline 已存在（此 workshop_id 曾記錄空語料）＋上游新增 → 應開 issue（非誤判首跑）
    empty_state = {"mods": {"444": {
        "corpus_hash": corpus_hash([]),
        "extractor_schema": EXTRACTOR_SCHEMA,
        "records": records_to_map([]),  # {} 空 baseline，但 key 已存在
    }}}
    new7 = [rec("translate_en", "Items_EN.json", "Base.New", "New")]
    plan7, _st7 = build_layer_a_plan("444", ["ModD"], new7, empty_state, set())
    assert plan7 is not None and plan7["type"] == ISSUE_TYPE_STALE, "情境7：空 baseline 已存在＋新增應開 issue"
    assert "新增" in plan7["body"], "情境7：body 應含新增分類"
    print("  ✅ 情境7 空 baseline 已存在＋上游新增 → 開 issue（未誤判首跑）")

    # 情境 8：同 basename 不同版本目錄 → record id 帶相對路徑不互撞（records_to_map 不覆寫、不 raise）
    multi = [
        rec("translate_en", "v1/Items_EN.json", "Base.Axe", "Axe"),
        rec("translate_en", "v2/Items_EN.json", "Base.Axe", "AxeV2"),  # 同 basename 同 key、不同目錄
    ]
    m8 = records_to_map(multi)
    assert len(m8) == 2, "情境8：同 basename 不同目錄應產生 2 個不同 record id"
    assert (
        m8["translate_en|v1/Items_EN.json|Base.Axe"]
        != m8["translate_en|v2/Items_EN.json|Base.Axe"]
    ), "情境8：兩者 value hash 應不同"
    print("  ✅ 情境8 同 basename 不同版本目錄 → record id 帶相對路徑不互撞")

    # 情境 9：下架偵測——新下架列入 newly_removed＋開 [已下架] plan；已知下架不重複；重新上架清除標記
    wl9 = {"items": {"901": {"mod_ids": ["ModR"]}, "902": {"mod_ids": ["ModS"]}}}
    ts9 = {"items": {"902": {"removed": True, "removed_at": "2026-07-16T00:00:00Z"}}}
    details9 = {"901": {"result": 9}, "902": {"result": 9}}
    changed9, removed9, newly9, meta9 = classify_changes(["901", "902"], details9, ts9)
    assert removed9 == ["901", "902"], "情境9：兩者皆應列 removed"
    assert newly9 == ["901"], "情境9：僅新下架者列 newly_removed"
    assert meta9["901"]["removed_at"], "情境9：新下架應記 removed_at"
    assert meta9["902"]["removed_at"] == "2026-07-16T00:00:00Z", "情境9：既有 removed_at 應保留"
    plans9 = build_removed_plans(newly9, wl9)
    assert len(plans9) == 1 and plans9[0]["type"] == ISSUE_TYPE_REMOVED, "情境9：應僅為新下架開 plan"
    assert "ModR" in plans9[0]["title"], "情境9：標題應含 mod 名"
    plans9b = build_removed_plans(newly9, wl9)
    assert plans9[0]["content_hash"] == plans9b[0]["content_hash"], "情境9：hash 應穩定（冪等）"
    revive9 = {"901": {"result": 1, "time_updated": 123}}
    _c, _r, _n, meta9r = classify_changes(["901"], revive9, {"items": dict(meta9)})
    assert meta9r["901"]["removed"] is False and meta9r["901"]["removed_at"] is None, "情境9：重新上架應清除下架標記"
    print("  ✅ 情境9 下架偵測：新下架開 plan、已知不重複、上架自動復活")

    # 情境 10：extractor schema 演進 → 舊 schema 基準靜默重建（不開 issue）；B41 .txt 翻譯檔可抽取
    old10 = {"mods": {"555": {
        "corpus_hash": "deadbeef",
        # 寫死 8 而非 `EXTRACTOR_SCHEMA - N`：下次 bump 後相對算式會滑進 9，
        # 那條走 Lua 遷移而非靜默重建，本情境要驗的是「不可比 → 靜默重建」。
        "extractor_schema": 8,
        "records": {"translate_en|Items_EN.json|Base.Old": "aaa"},
    }}}
    recs10 = [rec("translate_en", "Items_EN.json", "Base.New", "New")]
    plan10, st10 = build_layer_a_plan("555", ["ModT"], recs10, old10, set())
    assert plan10 is None, "情境10：schema 不符應靜默重建、不開 issue"
    assert st10["extractor_schema"] == EXTRACTOR_SCHEMA, "情境10：新基準應帶現行 schema"
    with tempfile.TemporaryDirectory() as td:
        tdir = Path(td) / "42" / "media" / "lua" / "shared" / "Translate" / "EN"
        tdir.mkdir(parents=True)
        (tdir / "IG_UI_EN.txt").write_text(
            'IG_UI_EN = {\n    IGUI_Test_A = "Hello",\n    IGUI_Test_B = "World, \\"quoted\\"",\n'
            '    IGUI_Test_A = "Hello v2",\n}\n',  # 上游偶見同檔重複定義 → 取後者
            encoding="utf-8",
        )
        recs_txt = _iter_translate_records(Path(td), "EN")
    assert {r[2] for r in recs_txt} == {"IGUI_Test_A", "IGUI_Test_B"}, "情境10：.txt 鍵應被抽取"
    assert dict((r[2], r[3]) for r in recs_txt)["IGUI_Test_A"] == "Hello v2", "情境10：重複鍵應取後者"
    print("  ✅ 情境10 schema 演進靜默重建＋B41 .txt 翻譯抽取")

    # 情境 11（schema 10）：JSON-only 邊界。Lua-only 變動不得進 corpus，也不得製造
    # 「可能過時」issue；非 JSON 根因由 issue 提交者向 MOD 作者回報。
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        lf = root / "42" / "media" / "lua" / "client" / "Sample.lua"
        lf.parent.mkdir(parents=True)
        lf.write_text('getText("IGUI_Old")\nbtn:setTitle("Old text")\n', encoding="utf-8")
        before = extract_corpus(root)
        lf.write_text('getText("IGUI_New")\nbtn:setTitle("New text")\n', encoding="utf-8")
        after = extract_corpus(root)
    assert before == after == [], f"情境11：Lua-only 變動進入 corpus：{before!r} → {after!r}"
    lua_state = {"mods": {"lua-only": {
        "corpus_hash": corpus_hash(before),
        "extractor_schema": EXTRACTOR_SCHEMA,
        "records": records_to_map(before),
    }}}
    lua_plan, _ = build_layer_a_plan("lua-only", ["LuaOnly"], after, lua_state, set())
    assert lua_plan is None, "情境11：Lua-only 變動不應開可能過時 issue"
    json_rel = "mods/M/42/media/lua/shared/Translate/EN/UI.json"
    legacy_state = {"mods": {"legacy-lua": {
        "corpus_hash": "schema9-hash",
        "extractor_schema": 9,
        "records": {
            f"translate_en|{json_rel}|UI_Test": value_hash("Old JSON"),
            "lua_gettext|mods/M/42/media/lua/client/X.lua|UI_Test": value_hash("UI_Test"),
            "lua_literal|mods/M/42/media/lua/client/X.lua|abc": value_hash("Old Lua"),
        },
    }}}
    same_json = [rec("translate_en", json_rel, "UI_Test", "Old JSON")]
    same_plan, _ = build_layer_a_plan(
        "legacy-lua", ["LegacyLua"], same_json, legacy_state, set())
    assert same_plan is None, "情境11：schema 9 舊 Lua records 被誤報成 removed"
    changed_json = [rec("translate_en", json_rel, "UI_Test", "New JSON")]
    changed_plan, _ = build_layer_a_plan(
        "legacy-lua", ["LegacyLua"], changed_json, legacy_state, set())
    assert changed_plan is not None, "情境11：schema 9→10 遷移吞掉同輪真 JSON 變更"
    print("  ✅ 情境11 JSON-only：Lua-only 變動不進 corpus、不開 issue")

    # 情境 12：coverage 的鍵形正規化——本次唯一寫錯兩次的地方，錯了不會有任何測試變紅。
    #   錯法一：只留 canon 形 → Tooltip_X 與 ContextMenu_X 塌成同身分，跨 mod 互相遮蔽缺口
    #   錯法二：兩側都加雙形式 → translate_en 缺口被重複計算
    assert _key_stem("IG_UI_EN.txt") == "IG_UI" == _key_stem("IG_UI.json"), "情境12：stem 正規化"
    assert _canon_key("ItemName.json", "ItemName_Base.Axe") == "Base.Axe", "情境12：去 legacy 前綴"
    assert _canon_key("ItemName.json", "Base.Axe") == "Base.Axe", "情境12：bare 形不動"
    assert _canon_key("Sandbox_EN.txt", "Sandbox_Foo") == "Foo", "情境12：_EN 檔名 stem"
    # namespace 必須保留：兩者 canon 相同但身分不得相同
    id_a = (_key_stem("Tooltip.json"), _canon_key("Tooltip.json", "Tooltip_OpenJacket"))
    id_b = (_key_stem("ContextMenu.json"), _canon_key("ContextMenu.json", "ContextMenu_OpenJacket"))
    assert id_a[1] == id_b[1] and id_a != id_b, "情境12：namespace 塌陷會讓缺口互相遮蔽"
    print("  ✅ 情境12 coverage 鍵形正規化（stem/canon/namespace 保留）")

    # 情境 13：B42 有效分支解析——2026-08-06 那批 899 鍵有 385 筆補在遊戲不載入的
    # 分支上（43% 白做），其中 2 筆的 EN 還取自已改名的舊分支而直接譯錯。
    assert _version_int("42") == 42_000_000, "情境13：單段版本"
    assert _version_int("42.15") == 42_015_000, "情境13：兩段版本"
    assert _version_int("42.20.2") == _version_int("42.20"), "情境13：第三段須丟棄"
    assert _version_int("common") == 0, "情境13：非版本名"
    # 42.23 引擎：非數字段當 0、minor 夾在 0..999（getGameVersionIntFromName():591）
    assert _version_int("42.x") == 42_000_000 and _version_int("42.-1") == 42_000_000, "情境13：minor 解析同引擎"
    assert _version_int("42.1000") == 42_999_000, "情境13：minor 上限 999"
    assert _version_int("42.15_1") == 42_000_000 and _version_int("4_2") == 0, "情境13：底線不是數字（parseInt）"
    assert _version_int(" 42 . 15 ") == 42_015_000 and _version_int("42.") == 42_000_000, "情境13：每段先 trim"
    # NTFS 依大寫排序：'_'（0x5F）排在字母後，同值的 42.x 與 42._ 取 42._
    us = resolve_effective_branches([
        "translate_en|mods/U/42.x/media/lua/shared/Translate/EN/UI.json|K",
        "translate_en|mods/U/42._/media/lua/shared/Translate/EN/UI.json|K"])
    assert us["U"] == {"common", "42._"}, f"情境13：名稱序照 NTFS 大寫化，實得 {us['U']}"
    assert _version_int("42.23.0") <= GAME_VERSION_INT < _version_int("42.24"), "情境13：遊戲版本 42.23"
    # 同值的兩個夾（42.23 與 42.23.0）：引擎依名稱順序走、`>=` 取後者
    tie = resolve_effective_branches([
        "translate_en|mods/T/42.23.0/media/lua/shared/Translate/EN/UI.json|K",
        "translate_en|mods/T/42.23/media/lua/shared/Translate/EN/UI.json|K"])
    assert tie["T"] == {"common", "42.23.0"}, f"情境13：同值取名稱順序的後者，實得 {tie['T']}"
    ids = [
        "translate_en|mods/M/common/media/lua/shared/Translate/EN/UI.json|K_common",
        "translate_en|mods/M/42.12/media/lua/shared/Translate/EN/UI.json|K_old",
        "translate_en|mods/M/42.15/media/lua/shared/Translate/EN/UI.json|K_best",
        "translate_en|mods/M/42.99/media/lua/shared/Translate/EN/UI.json|K_future",
        "translate_en|mods/M/media/lua/shared/Translate/EN/UI.json|K_root",
        "translate_en|mods/M/42.15/media/lua/shared/Translate/EN/UI_EN.txt|K_legacy",
        "lua_gettext|mods/M/42.15/media/lua/client/X.lua|K_lua",
    ]
    eff = resolve_effective_branches(ids)
    assert eff["M"] == {"common", "42.15"}, f"情境13：應為 common+最佳版本夾，實得 {eff['M']}"
    got = {rid.rsplit("|", 1)[-1] for rid in ids if is_effective(rid, eff)}
    # K_old 舊版本夾、K_future 高於遊戲版本、K_root mod 根 media/ 都不載入；
    # K_legacy 在有效版本夾內但 Translator 只讀 .json，執行期不存在
    assert got == {"K_common", "K_best", "K_lua"}, f"情境13：有效集錯誤，實得 {got}"
    # 無合格版本夾時只剩 common（引擎的 versionDir 指向不存在的 42.0）
    only = resolve_effective_branches(["translate_en|mods/N/common/media/x/UI.json|K"])
    assert only["N"] == {"common"}, "情境13：無版本夾時只認 common"
    # 路徑不符 mods/<sub>/<tag>/ 形狀者放行——寧可高估也不要靜默丟棄
    assert is_effective("translate_en|generated/UI.json|K", eff), "情境13：非分支路徑應放行"
    print("  ✅ 情境13 B42 有效分支（common+最佳版本夾／排除 root 與 legacy .txt）")

    # --- 情境14：尾逗號容錯；真正壞損則整個 owner/wid fail-closed ---
    # 單檔略過會把同一 owner 的其餘檔永久寫成「完整 baseline」，因此 parse／非物件／空鍵
    # 都必須冒泡到 caller 的 per-wid 失敗邊界；非字串值照初版 str() 記成文字。
    with tempfile.TemporaryDirectory() as td:
        good_root = Path(td) / "good"
        tdir = good_root / "mods/M/42/media/lua/shared/Translate/EN"
        tdir.mkdir(parents=True)
        # 值裡刻意放 `[x,]` 與 `, }`；容錯只能刪結構性的尾逗號。
        body = '{{{nl} "Base.A": "list is [x,] here",{nl} "Base.B": "brace , }} inside",{nl}}}{nl}'
        (tdir / "ItemName.json").write_bytes(body.format(nl="\n").encode("utf-8"))
        (tdir / "ItemNameCRLF.json").write_bytes(body.format(nl="\r\n").encode("utf-8"))
        (tdir / "UI.json").write_bytes(b'{ "UI_X": "X" }')
        recs = {(r[2], r[3]) for r in _iter_translate_records(good_root, "EN")}
        assert ("Base.A", "list is [x,] here") in recs, "情境14：尾逗號檔的鍵被丟棄或值被竄改"
        assert ("Base.B", "brace , } inside") in recs, "情境14：末鍵漏抽或值被竄改"
        assert ("UI_X", "X") in recs, "情境14：正常檔受影響"
        want = {"Base.A": "list is [x,] here", "Base.B": "brace , } inside"}
        for fname in ("ItemName.json", "ItemNameCRLF.json"):
            data, lenient = load_upstream_json(tdir / fname)
            assert lenient, f"情境14：{fname} 應標記為走了容錯路徑"
            assert data == want, f"情境14：{fname} 容錯把字串值裡的逗號一起刪了"

        for case, payload, needle in (
            ("parse", b'{ "UI_Y": ', "無法解析"),
            ("array", b'["UI_Y"]', "頂層須為物件"),
            ("empty-key", b'{"": "X"}', "非空字串"),
        ):
            bad_root = Path(td) / f"bad-{case}"
            bad_dir = bad_root / "mods/B/42/media/lua/shared/Translate/EN"
            bad_dir.mkdir(parents=True)
            (bad_dir / "Broken.json").write_bytes(payload)
            try:
                _iter_translate_records(bad_root, "EN")
                raise AssertionError(f"情境14：{case} JSON 未讓整個 owner/wid 失敗")
            except ValueError as exc:
                assert needle in str(exc), f"情境14：{case} 失敗訊息不精確：{exc}"
        # 非字串值（含帶尾逗號的巢狀物件、list/bool/null/int）照 str() 記成文字，同 wid 的正常檔不受影響
        odd_root = Path(td) / "odd-value"
        odd_dir = odd_root / "mods/B/media/lua/shared/Translate/EN"
        odd_dir.mkdir(parents=True)
        (odd_dir / "UI.json").write_bytes(b'{"UI_OK": "ok"}')
        (odd_dir / "ENUMx.json").write_bytes(
            b'{"en": {"A": "None", "B": "Low",}, "n": 7, "arr": [1, 2], "b": true, "z": null,}')
        odd = {(r[2], r[3]) for r in _iter_translate_records(odd_root, "EN")}
        assert odd == {("UI_OK", "ok"), ("en", "{'A': 'None', 'B': 'Low'}"), ("n", "7"),
                       ("arr", "[1, 2]"), ("b", "True"), ("z", "None")}, f"情境14：非字串值表示法變了：{odd}"
        # 巢狀陣列＋物件各一個尾逗號，逐次修好；正常檔不得標記為容錯
        multi = Path(td) / "multi.json"
        multi.write_bytes(b'{"a": ["x", "y",], "b": "z",}')
        assert load_upstream_json(multi) == ({"a": ["x", "y"], "b": "z"}, True), "情境14：多處尾逗號未修好"
        # 負例：**不是**尾逗號的壞 JSON 一律拒絕，不可靜默「修」成另一份合法資料
        # （codex review 反例：舊版把 [1,,2] 修成 [1,2]、{,"a":1} 修成 {"a":1}＝偽造上游原文）
        for i, bad in enumerate((b'[1,,2]', b'{"a":1,,"b":2}', b'{,"a":1}', b'{"a":1,,}')):
            bp = Path(td) / f"bad{i}.json"
            bp.write_bytes(bad)
            try:
                load_upstream_json(bp)
                raise AssertionError(f"情境14：壞 JSON {bad!r} 被容錯靜默改成合法資料")
            except json.JSONDecodeError:
                pass
        clean = Path(td) / "clean.json"
        clean.write_bytes('{"K": "a, b} c", "L": "[x,]"}'.encode("utf-8"))
        assert load_upstream_json(clean) == ({"K": "a, b} c", "L": "[x,]"}, False), "情境14：正常檔誤走容錯"
    print("  ✅ 情境14 上游 JSON 尾逗號容錯（LF/CRLF 皆修、壞／非物件 JSON 使整個 wid 失敗、字串值不被竄改）")

    # --- 情境15（schema 9）：script 物品顯示名缺口（#221）---------------------
    # module 沒進 record 時 coverage 完全看不到這一類缺口：受影響的 mod 顯示
    # en_gap=0、甚至不出現在報表裡，而玩家在物品欄看到一整批英文物品名
    # （#184 是玩家附截圖才發現的個案；粗篩下限 6,758 鍵／108 個 mod）。
    with tempfile.TemporaryDirectory() as td:
        sdir = Path(td) / "common" / "media" / "scripts"
        sdir.mkdir(parents=True)
        (sdir / "items.txt").write_text(
            "module Base\n{\n"
            "    item Hammer\n    {\n        DisplayName = Big Hammer,\n    }\n"
            "    craftRecipe Make Hammer\n    {\n        Output { item Base.Hammer, }\n    }\n"
            "}\n"
            "module FrockinSplendor {\n"
            "    imports\n    {\n        Base\n    }\n"
            "    item Hammer {\n        DisplayName = Fancy Hammer,\n    }\n"
            "}\n"
            "item Orphan\n{\n    DisplayName = No Module,\n}\n"
            "module Dangling\n    Something = 1,\n{\n"
            "    item Late\n    {\n        DisplayName = Late Item,\n    }\n"
            "}\n"
            # 行內註解真實存在（`module Rotators /* Legacy */`、`item X /* Spawn */`）：
            # 連註解一起收進 key 會拼出不存在的 fullType＝虛報缺口（實測 67 筆／6 mod）
            "module Rotators /* Legacy */\n{\n"
            "    item Wheel /* Spawn */\n    {\n        DisplayName = Big Wheel,\n    }\n"
            "}\n"
            # `//` 形註解與「名字整個被註解吃掉」兩條路徑
            "module Slashed // legacy\n{\n"
            "    item Bolt // spawn\n    {\n        DisplayName = Steel Bolt,\n    }\n"
            "    item /* nameless */\n    {\n        DisplayName = Nameless,\n    }\n"
            "}\n"
            # `module X` 與 `{` 之間空行是常見寫法，**不得**作廢 pending
            "module Spaced\n\n{\n"
            "    item Nut\n    {\n        DisplayName = Hex Nut,\n    }\n"
            "}\n"
            # 成對 `/* … */` 內的 item 在引擎眼中不存在（ScriptParser.stripComments）；
            # 抽出來且落在 module 內就是**假缺口**（實測 Ahu_Blunt.txt 的 Sledgehammer_Broken）
            "module Ghosted\n{\n"
            "/*\n"
            "    item Commented\n    {\n        DisplayName = Should Not Exist,\n    }\n"
            "*/\n"
            "    item Real\n    {\n        DisplayName = Real Item,\n    }\n"
            "}\n"
            # 未閉合 `/*` 引擎**不刪**（lastIndexOf(\"*/\") == -1 → while 不進、原文保留），
            # 故其後的 item 照樣要抽到——遮到檔尾會憑空吃掉整批真 item
            "/* 這個註解沒有結尾\n"
            "module Unclosed\n{\n"
            "    item Kept\n    {\n        DisplayName = Kept Item,\n    }\n"
            "}\n"
            # 引擎按字元逗號 token、不按行：同列 `item X { … }` 與同列多 property 都合法，
            # 逐行版會整個漏掉（實測 192 筆／3 個 mod 的 item 連 record 都沒有＝假零缺口）
            "module Inline\n{\n"
            "    item Jacket01 { DisplayName = Inline Jacket, Hidden = true }\n"
            "    item Multi\n    {\n        Type = Normal, DisplayName = Multi Prop,\n    }\n"
            # 雙等號：`Item.Load` 取 split(\"=\")[1]（空字串）→ 引擎顯示空白，不是 `= Vepr`
            "    item DoubleEq\n    {\n        DisplayName == Vepr Mag,\n    }\n"
            # 沒有尾逗號＝引擎遇 `}` 直接 return，Value 從未建立 → 該 property 不套用
            "    item NoComma\n    {\n        DisplayName = Never Applied\n    }\n"
            "}\n"
            # 同一行第二個 item（`}item X {`）與巢狀層的 item：前者是真物品、後者不是
            # （ParseScriptPP 只把 module 頂層 token 交給 item bucket），depth gate 分得開
            "module Tight\n{\n"
            "    item First\n    {\n        DisplayName = First Blade,\n    }item Second\n"
            "    {\n        DisplayName = Second Blade,\n    }\n"
            "    craftRecipe Forge\n    {\n"
            "        inputs\n        {\n            item PhantomInput\n            {\n"
            "                DisplayName = Should Not Be A Product,\n            }\n"
            "        }\n    }\n"
            "}\n",
            encoding="utf-8",
        )
        recs = _iter_script_records(Path(td))
        dn = {r[2]: r[3] for r in recs if r[0] == "script_item_dn"}
        # 同名 item 分屬兩個 module＝兩個不同物品；只記裸名會塌成一筆而互相遮蔽
        assert dn.get("Base.Hammer") == "Big Hammer", f"情境15：module 歸屬錯誤：{dn}"
        assert dn.get("FrockinSplendor.Hammer") == "Fancy Hammer", \
            f"情境15：同檔第二個 module 未各自歸屬（不能只取檔內第一個）：{dn}"
        # module 外的 item 標記為不可判定；**不得**回退成裸名——裸名混進 fullType 集後，
        # 「解析漏判」與「該物品真的不存在」就再也分不開＝缺口又隱形
        assert dn.get("?.Orphan") == "No Module", f"情境15：module 外 item 未標記：{dn}"
        # `module Dangling` 沒接區塊 → pending 必須立刻作廢，否則後面第一個頂層 `{`
        # 會被誤認成它的起點，產出**看似有效卻錯誤**的 fullType（比未解出更糟）
        assert dn.get("?.Late") == "Late Item", f"情境15：懸空 module 標頭被誤配：{dn}"
        assert dn.get("Rotators.Wheel") == "Big Wheel", \
            f"情境15：區塊名／module 名的行內註解未剝除（會拼出不存在的 fullType）：{dn}"
        # 同一行第二個 item 必須抽到（行首錨定版會漏；實測 workshop 命中 1 筆）
        assert dn.get("Tight.First") == "First Blade" and dn.get("Tight.Second") == "Second Blade", \
            f"情境15：同一行第二個 item 漏抽（`}}item X {{`）：{dn}"
        # 巢狀層的 item 不是物品定義，拼成 fullType 就是 phantom（無 gate 會多收 6,190 筆）
        assert not any("PhantomInput" in r[2] for r in recs), \
            f"情境15：巢狀層的 item 被誤收成物品：{[r[2] for r in recs if 'Phantom' in r[2]]}"
        # `//` 依 CreateFromTokenPP 屬於名字的一部分，不得剝除
        assert dn.get("Slashed // legacy.Bolt // spawn") == "Steel Bolt", \
            f"情境15：`//` 被當成註解剝掉（引擎不認 `//`，剝了就偏離實際 fullType）：{dn}"
        # 配方名走 getRecipeName(裸區塊名)；加前綴會讓 verify_dist [16] 的上游實據對不上
        assert "Ghosted.Commented" not in dn and "Should Not Exist" not in dn.values(), \
            f"情境15：跨行 /* */ 內的 item 被抽成 record（會變成假缺口）：{dn}"
        assert dn.get("Ghosted.Real") == "Real Item", \
            f"情境15：註解遮蔽把同 module 的真 item 一起吃掉了：{dn}"
        # 未閉合的 `/*` 不遮，item 照樣抽到；但它黏在 `module Unclosed` 前面，token 不以
        # `module` 開頭，引擎不認那個 module（schema 11 起照實記 `?.`）
        assert dn.get("?.Kept") == "Kept Item", \
            f"情境15：未閉合 /* 被遮到檔尾（引擎不刪，這裡也不該刪）：{dn}"
        rel = "common/media/scripts/items.txt"
        assert ("script_craftRecipe", rel, "Make Hammer", "Make Hammer") in recs, \
            "情境15：craftRecipe 不得帶 module 前綴"
        assert all("." in r[2] for r in recs if r[0] == "script_item"), \
            "情境15：script_item 一律帶 module 段"
        assert not any(r[2].endswith(".") or r[2] == "?." for r in recs if r[0] == "script_item"), \
            f"情境15：`item /* x */` 解不出名字時不得記成空鍵：{[r[2] for r in recs]}"
        assert dn.get("Spaced.Nut") == "Hex Nut", \
            f"情境15：`module X` 與 `{{` 之間的空行被誤判為作廢：{dn}"
        # 引擎按字元逗號 token、不按行：同列 `{`、同列多 property 都要抽得到
        assert dn.get("Inline.Jacket01") == "Inline Jacket", \
            f"情境15：同列 `item X {{ … }}` 整個被漏掉（假零缺口的來源）：{dn}"
        assert dn.get("Inline.Multi") == "Multi Prop", \
            f"情境15：同列多 property 的 DisplayName 抽不到（regex 錨在行首）：{dn}"
        # `DisplayName == X` 的 split("=")[1] 是空字串 → 引擎顯示空白，不得抽成 `= X`
        assert "Inline.DoubleEq" not in dn, \
            f"情境15：雙等號的空值被誤抽成整段 RHS：{dn.get('Inline.DoubleEq')!r}"
        # 無尾逗號的 property 引擎不套用（遇 `}` 直接 return，Value 從未建立）
        assert "Inline.NoComma" not in dn, \
            f"情境15：無尾逗號的 DisplayName 仍被收錄（引擎其實不套用）：{dn.get('Inline.NoComma')!r}"
        assert ("script_item", rel, "Inline.NoComma", "Inline.NoComma") in recs, \
            "情境15：item 本身仍須有 record（只是沒有 DisplayName）"

    # 引擎以 equalsIgnoreCase 找 media／scripts（ZomboidFileSystem.getCanonicalFile）；
    # Frockin 系列改名 `media/Scripts` 後，大小寫敏感比對讓整批物品被判成上游刪除（#783）
    with tempfile.TemporaryDirectory() as td:
        cdir = Path(td) / "mods" / "M" / "42" / "Media" / "Scripts" / "clothing"
        cdir.mkdir(parents=True)
        (cdir / "c.txt").write_text(
            "module Base\n{\n    item Capped\n    {\n        DisplayName = Capped Dir,\n    }\n}\n",
            encoding="utf-8",
        )
        trim_download(Path(td))
        recs = _iter_script_records(Path(td))
        assert ("script_item_dn", "mods/M/42/media/scripts/clothing/c.txt", "Base.Capped",
                "Capped Dir") in recs, f"情境15：`Media/Scripts` 大小寫變體被裁掉或漏抽：{recs}"

    # schema 11：module 邊界照引擎的 token 切法（`_module_spans`）。合法寫法要解出 module；
    # 引擎不載入的寫法要留 `?.`（看得見的盲區），不能拼出引擎沒有的 fullType。
    shapes = {
        # 標頭同一行 `{` 後還有內容（EDP `EDP_ChristmasClothing.txt`）
        "inline_imports": ("module Base { imports { Base }\n    item SameLine\n    {\n"
                           "        DisplayName = Same Line,\n    }\n}\n", ["Base.SameLine"]),
        # 整個 module 壓成一行（BGWL `BGWL_9x39.txt`）
        "one_line": ("module Base { item OneLine { DisplayName = One Line, } }\n", ["Base.OneLine"]),
        "two_modules_one_line": ("module A { item J { } } module B { item K { } }\n", ["A.J", "B.K"]),
        # `module` 單獨一行、名字在下一行（More Traits `ToadTems.txt`）
        "bare_module": ("module\nMoreTraits {\n    imports {\n        Base\n    }\n"
                        "    item NextLine\n    {\n    }\n}\n", ["MoreTraits.NextLine"]),
        "bare_module_spaced": ("module\n\nSpacedName\n{\n    item ThirdLine\n    {\n    }\n}\n",
                               ["SpacedName.ThirdLine"]),
        "close_then_module": ("module A\n{\n    item J2\n    {\n    }\n} module B {\n"
                              "    item K2\n    {\n    }\n}\n", ["A.J2", "B.K2"]),
        # 落單 `}` 自成一個 token，不影響下一個 module
        "stray_brace_spaced": ("module A\n{\n    item X2\n    {\n    }\n}\n}\nmodule B\n{\n"
                               "    item Y2\n    {\n    }\n}\n", ["A.X2", "B.Y2"]),
        # 引擎的 replace 是全域的
        "name_has_module": ("module my_module_x {\n    item Sub\n    {\n    }\n}\n", ["my__x.Sub"]),
        # 以下引擎都不載入：留 `?.`
        "dmodule": ("dmodule Base\n{\n    item Typo\n    {\n    }\n}\n", ["?.Typo"]),
        "no_brace": ("module NoBrace\n\nitem TopA\n{\n}\nitem TopB\n{\n}\n", ["?.TopA", "?.TopB"]),
        # item 少了 `{`，它的 `}` 提早關掉 module（Authentic Z Backpacks+）
        "early_close": ("module Early\n{\n    item Broken\n        DisplayName = Broken,\n    }\n"
                        "    item After\n    {\n    }\n}\n", ["?.After"]),
        "bare_then_item": ("module\nitem Header {\n    DisplayName = Header,\n}\n", ["?.Header"]),
        # `//` 不是註解：token 以 `//` 開頭就不是 module
        "slash_before_header": ("// note\nmodule Base\n{\n    item Slashed\n    {\n    }\n}\n",
                                ["?.Slashed"]),
        "slash_brace": ("module Base\n{\n    item T1\n    {\n    }\n    // }\n    item T2\n    {\n    }\n}\n"
                        "module Next\n{\n    item T3\n    {\n    }\n}\n", ["?.T2", "Base.T1", "Next.T3"]),
        # 落單 `}` 緊貼上一個 token：引擎看不到它，黏在下一個 token 開頭
        "stray_brace_glued": ("module A\n{\n    item X1\n    {\n    }\n}}\nmodule B\n{\n"
                              "    item Y1\n    {\n    }\n}\n", ["?.Y1", "A.X1"]),
        # 大括號向上失準、module 沒收尾：不給 span，不得沿用 A 拼出錯 fullType
        "unbalanced_up": ("module A\n{\n    item X3\n    {\n        Tags = Foo, // 沒配對的 {\n"
                          "    }\n}\nmodule B\n{\n    item Y3\n    {\n    }\n}\n", ["?.X3"]),
    }
    with tempfile.TemporaryDirectory() as td:
        sdir = Path(td) / "media" / "scripts"
        sdir.mkdir(parents=True)
        for fname, (body, _) in shapes.items():
            (sdir / f"{fname}.txt").write_text(body, encoding="utf-8")
        got: dict[str, list[str]] = {}
        for kind, rel, key, _ in _iter_script_records(Path(td)):
            if kind == "script_item":
                got.setdefault(rel.rsplit("/", 1)[1][:-4], []).append(key)
        for fname, (_, want) in shapes.items():
            assert sorted(got.get(fname, [])) == sorted(want), \
                f"情境15：module 邊界（{fname}）應為 {sorted(want)}，實得 {sorted(got.get(fname, []))}"

    # record id 的分支 tag：決定同鍵在 common 與版本夾都定義時誰勝出
    assert _branch_tag("script_item_dn|mods/M/common/media/scripts/i.txt|Base.X") == "common"
    assert _branch_tag("script_item_dn|mods/M/42.15/media/scripts/i.txt|Base.X") == "42.15"
    assert _branch_tag("script_item_dn|generated/i.txt|Base.X") == "", "情境15：非分支路徑應回空"

    # 精確比對：前綴死鍵與無 module 段的鍵都不算覆蓋（getItemNameFromFullType 查不到）
    assert _is_runtime_item_key("Base.Dress"), "情境15：裸 fullType 應算覆蓋"
    assert not _is_runtime_item_key("ItemName_Base.Dress"), "情境15：B41 前綴死鍵不算覆蓋"
    assert not _is_runtime_item_key("Dress"), "情境15：無 module 段不可能是 fullType"
    dn_keys = {"Base.Hammer", "Base.Axe", "Base.Dress", "Base.Plain", "?.Orphan", "Base.NoText"}
    dn_text = {"Base.Hammer": "Big Hammer", "Base.Axe": "Fire Axe", "Base.Dress": "Red Dress",
               "Base.Plain": "Plain", "?.Orphan": "Orphan"}
    st = _item_dn_stats(EXTRACTOR_SCHEMA, dn_keys, dn_text, {"Base.Hammer"}, {"Base.Axe"})
    assert st["gap"] == {"Base.Dress"}, f"情境15：缺口判定錯誤（已出貨/vanilla/id-only 未扣）：{st}"
    assert st["idonly"] == 1, f"情境15：DisplayName 等於 item id 未扣除：{st}"
    assert st["blind"] == 2 and st["why"], f"情境15：盲區未計數或無可讀原因：{st}"
    # `kinds` 是 cmd_coverage 分流訊息的依據（schema／鏡像缺值可靠重抽消除，`?.` 不行）；
    # **每條回傳路徑都必須帶它**，缺一即 cmd_coverage 在混合 schema 實跑時 KeyError
    assert st["kinds"] == {"unknown_module", "mirror"}, f"情境15：kinds 分類錯誤：{st}"
    # 已出貨／vanilla 的鍵即使 DisplayName 等於 item id 也不得計入 idonly，否則報表的
    # 「另扣除 N 筆」會虛胖成「所有 id-only 鍵」而失去意義
    same = _item_dn_stats(EXTRACTOR_SCHEMA, {"Base.Same"}, {"Base.Same": "Same"},
                          {"Base.Same"}, set())
    assert same["gap"] == set() and same["idonly"] == 0, f"情境15：idonly 計數虛胖：{same}"
    # 舊 schema 的 key 沒有 module → **全判不可判定**，不得當成零缺口（backfill 會略過
    # 已下架項目、失敗項也保留舊 state，故混合 schema 必然存在）
    for stale in (ITEM_MODULE_SCHEMA - 1, None, "9"):
        old = _item_dn_stats(stale, dn_keys, dn_text, {"Base.Hammer"}, {"Base.Axe"})
        assert old["gap"] == set() and old["blind"] == len(dn_keys), \
            f"情境15：schema={stale} 應全判不可判定：{old}"
        assert old["kinds"] == {"schema"}, f"情境15：舊 schema 的 kinds 缺失：{old}"
    # 沒有 script 物品的舊基準 mod 不是盲區——對它們報「不可判定」會用數百筆雜訊
    # 把真正的 `?.` 與鏡像缺值擠出預覽（混合 schema 是常態，這種 mod 佔多數）
    empty = _item_dn_stats(ITEM_MODULE_SCHEMA - 1, set(), {}, set(), set())
    assert empty["why"] is None and empty["blind"] == 0 and empty["kinds"] == set(), \
        f"情境15：無 script 物品的舊基準 mod 被誤列為盲區：{empty}"
    # 上游 property 沒收尾逗號時，引擎的 split("=")[1] 會把下一欄名稱吃進值——那串垃圾
    # 不能當翻譯來源，須計為不可判定且**不得**被歸類成「重抽即消除」
    bad = _item_dn_stats(EXTRACTOR_SCHEMA, {"Base.Junk"},
                         {"Base.Junk": "junkname\n\t\tIcon"}, set(), set())
    assert bad["gap"] == set() and bad["kinds"] == {"malformed"}, \
        f"情境15：上游 DisplayName 夾帶下一欄未計為 malformed 不可判定：{bad}"
    # 上游把 DisplayName 留空＝沒有真英文名可譯，與「值等於 item id」同一條扣除線；
    # 判定必須留在共用函式，consumer 自行加濾網會讓 dn_gap 與 _gap 分岔。
    blank = _item_dn_stats(EXTRACTOR_SCHEMA, {"Base.Blank"}, {"Base.Blank": "  "},
                           set(), set())
    assert blank["gap"] == set() and blank["idonly"] == 1 and blank["kinds"] == set(), \
        f"情境15：空白 DisplayName 未併入 idonly 扣除：{blank}"
    # backfill 續跑判準：只看「檔案存在」會在鏡像已新、state 仍舊時判成永久完成，
    # 而 coverage 以舊 state 當宇宙 → 新增/改動的 item 既不進 gap 也不進 blind（#221）。
    with tempfile.TemporaryDirectory() as td:
        mp = Path(td) / "1.json"
        rid_a = "translate_en|mods/M/42.20/media/lua/shared/Translate/EN/UI.json|UI_A"
        rid_b = "script_item_dn|mods/M/42.20/media/scripts/i.txt|Base.X"
        texts = {rid_a: "Alpha", rid_b: "Big X"}
        good = {"extractor_schema": EXTRACTOR_SCHEMA, "records": records_to_map([
            ("translate_en", "mods/M/42.20/media/lua/shared/Translate/EN/UI.json", "UI_A", "Alpha"),
            ("script_item_dn", "mods/M/42.20/media/scripts/i.txt", "Base.X", "Big X"),
            ("script_item", "mods/M/42.20/media/scripts/i.txt", "Base.X", "Base.X"),
        ])}
        assert not backfill_done(good, mp), "情境15：鏡像缺檔不得判完成"
        write_json(mp, texts)
        assert backfill_done(good, mp), "情境15：state 與鏡像一致卻判未完成"
        # 值變、鍵集不變——只比鍵集會漏掉這種（上游只改文本的情形佔多數）
        write_json(mp, {**texts, rid_b: "Bigger X"})
        assert not backfill_done(good, mp), "情境15：值 hash 不符仍判完成（只比了鍵集）"
        # 鍵集不符
        write_json(mp, {rid_a: "Alpha"})
        assert not backfill_done(good, mp), "情境15：鏡像少一個 rid 仍判完成"
        assert not backfill_done({**good, "extractor_schema": EXTRACTOR_SCHEMA - 1}, mp), \
            "情境15：舊 schema 不得判完成"
        # 純 script_item/craftRecipe 的 mod 合法無鏡像檔；語料整個為空亦然
        only_ids = {"extractor_schema": EXTRACTOR_SCHEMA,
                    "records": {"script_item|mods/M/42.20/media/scripts/i.txt|Base.X": "aa"}}
        assert backfill_done(only_ids, Path(td) / "nope.json"), \
            "情境15：全是不進鏡像的 kind 時無鏡像檔是合法完成狀態"
        assert backfill_done({"extractor_schema": EXTRACTOR_SCHEMA, "records": {},
                              "empty_corpus": True}, Path(td) / "nope.json"), \
            "情境15：empty_corpus 是合法完成狀態"
        # 上游把文本全數移除時，殘留的舊鏡像必須讓判定退回未完成（否則永遠不會被清）
        assert not backfill_done(only_ids, mp), \
            "情境15：state 宣告無文本卻有殘留舊鏡像，仍被判完成"
        # 新增的容器／rid 守衛：壞損 state 被判「已完成」會鎖死修復路徑——prep 的
        # `_unchecked` 叫人跑 backfill-en，這裡又跳過，不加 `--force` 永遠修不好。
        # **每條的其餘條件都要與「會判完成」的形狀一致**，守衛才是唯一的失敗原因：
        #   * 容器守衛：`records` 非 dict 且**鏡像不存在**——退化成 `recs or {}` 時
        #     `bool(recs)` 為真、`want` 為空，就會回 True（判完成）。
        #   * rid 守衛：壞 rid 是 text-bearing、且**鏡像內容與它完全對齊**——退化成不驗
        #     形狀時 `want == set(mir)` 且 hash 相符，就會回 True。
        # 外層容器也要驗：`st` 非 dict 會在 `.get()` 拋 AttributeError；鏡像頂層為
        # `null` 會在 `set(mir)` 拋 TypeError。兩者都發生在 `cmd_backfill_en` 建 `todo`
        # 時＝per-mod 失敗處理之前，整批直接中止。
        for _bad_st in (None, ["x"], "s", 3):
            assert not backfill_done(_bad_st, mp), f"情境15：st={_bad_st!r} 竟判完成"
        _nulm = Path(td) / "nullmirror.json"
        _nulm.write_text("null", encoding="utf-8")
        assert not backfill_done(good, _nulm), "情境15：鏡像頂層為 null 竟判完成（會拋 TypeError）"
        _nope = Path(td) / "nope2.json"
        assert not backfill_done({"extractor_schema": EXTRACTOR_SCHEMA,
                                  "records": ["not", "a", "dict"]}, _nope), \
            "情境15：records 非 dict 竟判完成（壞損 state 會被永久略過）"
        for _bad_rid in ("translate_en|only-two-segments",
                         f"bogus_kind|mods/M/42.20/media/scripts/i.txt|Base.X",
                         "translate_en|mods/M/42.20/media/lua/shared/Translate/EN/UI.json|"):
            _bp = Path(td) / "badrid.json"
            write_json(_bp, {_bad_rid: "V"})
            assert not backfill_done({"extractor_schema": EXTRACTOR_SCHEMA,
                                      "records": {_bad_rid: value_hash("V")}}, _bp), \
                f"情境15：壞損 rid 竟判完成（{_bad_rid!r}）"
        # schema 10 對歷史 Lua kind fail-closed，即使 state/mirror 彼此一致也必須重抽清理。
        write_json(mp, {**texts, "lua_literal|mods/M/42.20/media/lua/a.lua|abc": "Old Lua"})
        polluted = {"extractor_schema": EXTRACTOR_SCHEMA, "records": {
            **good["records"],
            "lua_literal|mods/M/42.20/media/lua/a.lua|abc": value_hash("Old Lua"),
        }}
        assert not backfill_done(polluted, mp), "情境15：schema 10 Lua 污染被判完成"
        write_json(mp, texts)
        plus_script = {**good, "records": {
            **good["records"],
            "script_item|mods/M/42.20/media/scripts/i.txt|Base.New": "cc",
        }}
        assert backfill_done(plus_script, mp), \
            "情境15：合法非鏡像 script kind 增量被誤判未完成"
        # state↔鏡像 coherence：鏡像領先（backfill 中斷殘跡）會讓宇宙少鍵、缺口低報成零
        assert mirror_incoherent_rids(good["records"], {**texts, "script_item_dn|p|Base.New": "N"}) \
            == {"script_item_dn|p|Base.New"}, "情境15：未偵測到鏡像領先 state"
        assert mirror_incoherent_rids(good["records"], texts) == set(), \
            "情境15：一致的 state/鏡像被誤報為不一致"
        assert mirror_incoherent_rids(plus_script["records"], texts) == set(), \
            "情境15：state 有而鏡像沒有的合法非鏡像 kind 被誤報"
        # **同 rid 值 hash 不符**是 state-first 唯一還開著的窗口（鏡像寫入失敗／人工改檔），
        # 只驗鍵集會放行過期英文當翻譯來源，且 id-only／malformed 判定也會用錯值。
        assert mirror_incoherent_rids(good["records"], {**texts, rid_b: "Bigger X"}) == {rid_b}, \
            "情境15：同 rid 值 hash 不符未被偵測（只比了鍵集）"
        assert mirror_incoherent_rids(good["records"], {**texts, rid_b: 123}) == {rid_b}, \
            "情境15：鏡像值非字串未被偵測"
    # winner 語意：勝出 rid 由 state 決定（同 owner 內 common 先、版本夾後），勝出者缺值
    # 即整鍵不入——**絕不回退 common 舊值**（否則拿低優先序的過期英文當翻譯來源）。
    # coverage 側沒有其他測試碰到這支 helper，改壞了 prep 的 4s/4t 才會紅，太遠。
    _c = "mods/M/common/media/scripts/i.txt"
    _v = "mods/M/42.20/media/scripts/i.txt"
    _recs = {f"script_item_dn|{_c}|Base.X": "h1", f"script_item_dn|{_v}|Base.X": "h2"}
    _eff = resolve_effective_branches(_recs)
    assert winning_dn_text(_recs, {f"script_item_dn|{_c}|Base.X": "Common",
                                   f"script_item_dn|{_v}|Base.X": "Versioned"},
                           _eff) == {("M", "Base.X"): "Versioned"}, \
        "情境15：版本夾未疊在 common 之上"
    assert winning_dn_text(_recs, {f"script_item_dn|{_c}|Base.X": "Common"}, _eff) == {}, \
        "情境15：勝出 rid 缺值卻回退用 common 的舊值"
    assert winning_dn_text(_recs, {f"script_item_dn|{_c}|Base.X": "Common",
                                   f"script_item_dn|{_v}|Base.X": 123}, _eff) == {}, \
        "情境15：勝出 rid 值非字串卻回退"
    # 同 wid 兩個 mod root 各自獨立（跨 root 選單一 winner 會讓 A 遮掉 B 的缺值判定）
    _n = "mods/N/42.20/media/scripts/i.txt"
    assert winning_dn_text({**_recs, f"script_item_dn|{_n}|Base.X": "h3"},
                           {f"script_item_dn|{_v}|Base.X": "V",
                            f"script_item_dn|{_n}|Base.X": "N"},
                           resolve_effective_branches(
                               {**_recs, f"script_item_dn|{_n}|Base.X": "h3"})) == {
        ("M", "Base.X"): "V", ("N", "Base.X"): "N"}, "情境15：owner 未分開"
    print("  ✅ 情境15 script 物品名 fullType（多 module／懸空標頭／盲區計數／精確比對／winner）")

    # 情境 16：gen-watchlist 的 registry 併入。新 MOD 在 EN 落地前沒有任何 metadata，
    # 只認 sources/mods 就鎖成 bootstrap 死結（沒進 watchlist → 不抓 EN → split 無第一手
    # 鍵證據 → 永遠進不了 sources/mods）。此處**刻意用隔離 fixture**：真 repo 的名冊是
    # 會天天長大的資料，測試綁上去就會隨資料變紅／變綠，等於沒有測。
    with tempfile.TemporaryDirectory() as td:
        root = Path(td)
        mods_root = root / "mods"
        for wid, mod_ids in (("700", ["ModMeta"]), ("800", []), ("901", ["RetiredMeta"])):
            (mods_root / wid).mkdir(parents=True)
            write_json(mods_root / wid / "metadata.json",
                       {"workshop_id": wid, "mod_ids": mod_ids})
        reg, out = root / "reg.json", root / "wl.json"
        write_json(reg, {"_comment": "fixture", "mods": {
            "700": {"status": "active", "source": "s", "verified": "2026-08-30", "mod_ids": ["ModReg"]},
            "800": {"status": "active", "source": "s", "verified": "2026-08-30", "mod_ids": ["ModFill"]},
            "900": {"status": "active", "source": "s", "verified": "2026-08-30", "mod_ids": ["ModNew"]},
            "901": {"status": "retired", "source": "s", "verified": "2026-08-30", "mod_ids": ["ModGone"]},
            AS1_WORKSHOP_ID: {"status": "active", "source": "s", "verified": "2026-08-30"},
        }})
        assert gen_watchlist(mods_root, reg, out) == 0, "情境16：合法 fixture 應成功"
        wl = load_json(out)["items"]
        # registry-only active → 進 watchlist（bootstrap 入口；沒有這條新 MOD 永遠追不到）
        assert wl["900"] == {"mod_ids": ["ModNew"], "role": "mod"}, "情境16：registry-only active 未進 watchlist"
        # retired 即使仍有 split metadata，也必須排除
        assert "901" not in wl, "情境16：retired metadata 仍進了 watchlist"
        # 重複 wid 冪等：metadata mod_ids 為主，registry 不得覆蓋、不得長成兩筆
        assert wl["700"] == {"mod_ids": ["ModMeta"], "role": "mod"}, "情境16：registry 蓋掉 metadata mod_ids"
        # metadata mod_ids 為空 → 由 registry 補（否則追得到卻認不出衍生目錄）
        assert wl["800"] == {"mod_ids": ["ModFill"], "role": "mod"}, "情境16：metadata 空未由 registry 補"
        # As1 固定項的 role 不可被 registry 降級成 mod（layer-B 主力靠 role=as1 辨識）
        assert wl[AS1_WORKSHOP_ID] == {"mod_ids": [AS1_MOD_ID], "role": "as1"}, "情境16：As1 固定項被 registry 覆蓋"
        assert sorted(wl) == sorted(["700", "800", "900", AS1_WORKSHOP_ID]), \
            f"情境16：items 集合不符（{sorted(wl)}）"
        assert load_json(out)["count"] == len(wl), "情境16：count 與 items 不一致"
        assert load_watchlist(out, mods_root, reg)["items"] == wl, \
            "情境16：來源未變卻被 freshness gate 誤擋"

        def stale_must_fail(label: str) -> None:
            before = out.read_bytes()
            try:
                load_watchlist(out, mods_root, reg)
                raise AssertionError(f"情境16：{label} 未被 freshness gate 擋下")
            except SystemExit:
                pass
            assert out.read_bytes() == before, f"情境16：{label} 時 consumer 偷改 watchlist"

        orphan_cn = mods_root / "777" / "CN"
        orphan_cn.mkdir(parents=True)
        stale_must_fail("source mod 目錄缺 metadata")
        orphan_cn.rmdir()
        orphan_cn.parent.rmdir()

        reg_doc = load_json(reg)
        reg_doc["mods"]["903"] = {
            "status": "active", "source": "s", "verified": "2026-08-30",
            "mod_ids": ["NewAfterGenerate"],
        }
        write_json(reg, reg_doc)
        stale_must_fail("生成後新增 active registry")
        assert gen_watchlist(mods_root, reg, out) == 0

        reg_doc["mods"]["900"]["status"] = "retired"
        write_json(reg, reg_doc)
        stale_must_fail("生成後改 retired")
        reg_doc["mods"]["900"]["status"] = "active"
        write_json(reg, reg_doc)
        assert gen_watchlist(mods_root, reg, out) == 0

        meta700 = mods_root / "700" / "metadata.json"
        meta_doc = load_json(meta700)
        meta_doc["workshop_id"] = "999"
        write_json(meta700, meta_doc)
        stale_must_fail("metadata workshop_id 與目錄名不一致")
        meta_doc["workshop_id"] = "700"
        write_json(meta700, meta_doc)
        assert gen_watchlist(mods_root, reg, out) == 0
        reg_doc["mods"].pop("903")
        write_json(reg, reg_doc)
        assert gen_watchlist(mods_root, reg, out) == 0
        # 純 registry bootstrap：尚無任何 metadata 時也必須能建立 watchlist。
        empty_root, out0 = root / "empty-mods", root / "wl0.json"
        empty_root.mkdir()
        assert gen_watchlist(empty_root, reg, out0) == 0, "情境16：零 metadata 無法由名冊 bootstrap"
        wl0 = load_json(out0)["items"]
        assert sorted(wl0) == sorted(["700", "800", "900", AS1_WORKSHOP_ID]), \
            f"情境16：純名冊 watchlist 集合不符（{sorted(wl0)}）"
        # 缺 registry 檔 → 非零退出且**不得寫出** out。registry 是正式人工真相，缺檔當空
        # 集合放行會把「名冊還沒建／被誤刪」偽裝成「沒有待 bootstrap 的 wid」，而舊
        # watchlist 還在，追蹤面就靜默縮水（這正是本情境唯一不可回退的邊界）。
        out2 = root / "wl2.json"
        assert gen_watchlist(mods_root, root / "missing.json", out2) == 1, "情境16：缺 registry 未 fail-closed"
        assert not out2.exists(), "情境16：缺 registry 竟寫出了 watchlist"
        # 非法 status → 非零退出，且**不得留下**新 watchlist。假成功比壞掉更貴：
        # 追蹤面靜默縮水而三道 gate 全綠，缺口要等玩家回報才會被發現。
        bad, out3 = root / "bad.json", root / "wl3.json"
        write_json(bad, {"_comment": "fixture", "mods": {
            "902": {"status": "bogus", "source": "s", "verified": "2026-08-30"}}})
        assert gen_watchlist(mods_root, bad, out3) == 1, "情境16：非法 status 未 fail"
        assert not out3.exists(), "情境16：非法 registry 竟寫出了 watchlist"
    print("  ✅ 情境16 watchlist canonical union＋runtime freshness（active/retired/identity 漂移皆 fail-closed）")

    # 情境 17：既有非空語料抽取為空＝疑下載殘缺，不得推進（#575：1050 筆被一輪空下載清成空 baseline）
    g = globals()
    saved = {n: g[n] for n in ("steamcmd_download", "trim_download", "extract_corpus",
                               "extract_mod_ids")}
    try:
        g["steamcmd_download"] = lambda *a, **k: Path(".")
        g["trim_download"] = lambda *a, **k: None
        g["extract_corpus"] = lambda *a, **k: []
        g["extract_mod_ids"] = lambda *a, **k: []
        st17 = {"mods": {"555": {"extractor_schema": EXTRACTOR_SCHEMA, "records": {"r": "h"}},
                         "556": {"extractor_schema": EXTRACTOR_SCHEMA, "records": {}, "empty_corpus": True}}}
        wl17 = {"items": {"555": {"mod_ids": ["M"]}, "556": {"mod_ids": ["N"]}}}
        p17, ok17, cu17, f17, _ = _diff_changed(["555", "556"], wl17, None, None, st17, set())
        assert f17 == ["555"] and "555" not in cu17 and not p17, "情境17：非空→空竟被當合法空語料推進"
        assert ok17 == ["556"] and cu17["556"].get("empty_corpus"), "情境17：既有空 baseline 應照常推進"
    finally:
        g.update(saved)
    print("  ✅ 情境17 既有非空語料抽取為空 → 視為下載殘缺、不推進")

    # 情境 18：As1 名單擷取→名冊補登＋mod.info 取 mod ID。名冊是我方唯一的支援名單：
    # As1 支援的 MOD 由 as1-list 補登（只增不減，retired 不復活、原創 lane 不歸 As1）；
    # 回應或名冊一壞就整批拒寫（快照與名冊都不動）；mod ID 只認引擎會讀的分支。
    def as1_api(n_ok: int, **extra) -> dict:
        data = [{"ModId": 10_000 + i, "ModName": f" M{i} ", "ModType": 3, "ModStatesType": 5}
                for i in range(n_ok)]
        data.append({"ModId": 9, "ModName": "Gone", "ModType": 7, "ModStatesType": 1})
        return {"code": 200, "message": "ok", "data": data, **extra}

    ok = parse_as1_api(as1_api(500))
    assert len(ok) == 501 and ok["10000"] == {"name": "M0", "type": 3, "state": 5}, "情境18：名單解析錯誤"
    assert as1_supported(ok) == {str(10_000 + i) for i in range(500)}, "情境18：正常集合錯誤"
    bad_docs = {
        "低於下限": as1_api(499),
        "code 非 200": as1_api(500, code=500),
        "列舉外的 ModType": {**as1_api(500), "data": as1_api(500)["data"] + [
            {"ModId": 1, "ModName": "X", "ModType": 8, "ModStatesType": 5}]},
        "bool 冒充列舉": {**as1_api(500), "data": as1_api(500)["data"] + [
            {"ModId": 1, "ModName": "X", "ModType": True, "ModStatesType": 5}]},
        "ModId 重複": {**as1_api(500), "data": as1_api(500)["data"] + [
            {"ModId": 10_000, "ModName": "Dup", "ModType": 3, "ModStatesType": 5}]},
    }
    for label, doc in bad_docs.items():
        try:
            parse_as1_api(doc)
            raise AssertionError(f"情境18：{label} 未 raise")
        except ValueError:
            pass
    with tempfile.TemporaryDirectory() as td:
        snap, reg = Path(td) / "as1_modlist.json", Path(td) / "reg.json"
        mods_root = Path(td) / "mods"
        for wid, meta in (("500", {"workshop_id": "500"}), ("501", {"origin": "own"}),
                          ("10003", {"workshop_id": "10003"})):
            (mods_root / wid).mkdir(parents=True)
            write_json(mods_root / wid / "metadata.json", meta)
        write_json(reg, {"_comment": "fixture", "mods": {
            "10001": {"status": "active", "source": "manual", "verified": "2026-09-01"},
            "10002": {"status": "retired", "source": "manual", "verified": "2026-09-01"},
            "77": {"status": "active", "source": "as1-modlist", "verified": "2026-09-01"},
        }})
        assert cmd_as1_list(fetch=lambda: as1_api(500), out_path=snap, registry_path=reg,
                            mods_root=mods_root) == 0, "情境18：合法擷取失敗"
        assert set(load_json(snap)["mods"]) == set(ok), "情境18：快照與解析結果不符"
        r18 = load_json(reg)["mods"]
        listed = {str(10_000 + i) for i in range(500)}
        assert listed - {"10002"} <= {w for w, s in r18.items() if s["status"] == "active"}, \
            "情境18：As1「正常」未全數補登"
        assert r18["10000"]["source"] == "as1-modlist" and r18["10000"]["name"] == "M0", "情境18：補登欄位錯誤"
        assert r18["10001"]["source"] == "manual", "情境18：既有登記被覆寫"
        assert r18["10002"]["status"] == "retired", "情境18：retired 被 As1 名單復活"
        assert r18["500"]["source"] == "as1-split", "情境18：split 已歸屬者未補登"
        assert "501" not in r18, "情境18：原創 lane 被當成 As1 支援"
        assert "9" not in r18, "情境18：非「正常」項被補登"
        assert r18["77"]["status"] == "active", "情境18：名冊被 As1 名單縮水（應只增不減）"
        before = (snap.read_bytes(), reg.read_bytes())
        assert cmd_as1_list(fetch=lambda: as1_api(500), out_path=snap, registry_path=reg,
                            mods_root=mods_root) == 0
        assert reg.read_bytes() == before[1], "情境18：重跑不冪等（名冊被改寫）"
        before = (snap.read_bytes(), reg.read_bytes())

        def boom():
            raise urllib.error.URLError("offline")
        for label, fetch, reg_path in (("網路錯誤", boom, reg),
                                       ("截斷回應", lambda: as1_api(10), reg),
                                       ("名冊缺檔", lambda: as1_api(500), Path(td) / "missing.json")):
            assert cmd_as1_list(fetch=fetch, out_path=snap, registry_path=reg_path,
                                mods_root=mods_root) == 1, f"情境18：{label}未 fail"
            assert (snap.read_bytes(), reg.read_bytes()) == before, f"情境18：{label}時改寫了快照或名冊"

        item = Path(td) / "item"
        for rel, mod_id in (("mods/A/common/mod.info", "A"), ("mods/A/42.21/mod.info", "A"),
                            ("mods/A/42.99/mod.info", "Future"), ("mods/B/mod.info", "B41Only"),
                            ("mods/C/42/mod.info", "C")):
            (item / rel).parent.mkdir(parents=True, exist_ok=True)
            (item / rel).write_text(f"name=x\nid={mod_id}\nposter=p.png\n", encoding="utf-8")
        assert extract_mod_ids(item) == ["A", "C"], f"情境18：mod ID 抽取錯誤（{extract_mod_ids(item)}）"
    print("  ✅ 情境18 As1 名單→名冊補登（只增不減、fail-closed）＋mod.info 只認有效分支")

    # 情境 19：owner 裁決過時是待人工裁決、不是故障——開成全庫單張 issue，不讓排程轉紅；
    # census 盲區（`_unchecked` 不在 `_stale_decisions`）則過時清單本身不可信，不得開／關 issue。
    msg = "IG_UI|IGUI_X：裁決簽名已過時（owner 增減或上游改值）"
    rep = {"_stale_decisions": [msg], "_unchecked": [],
           "_owner_conflicts_other": {"IG_UI|IGUI_X": {"222/ModB": {}, "999/ModZ": {}}}}
    unship = "ItemName|Base.Y：owner 衝突已消失，unship 裁決應退役並恢復出貨"
    rep_unship = {**rep, "_stale_decisions": [msg, unship], "_unchecked": [unship]}
    assert owner_report_verdict(1, rep) is rep, "情境19：只有裁決過時卻判成不可信"
    assert owner_report_verdict(1, rep_unship) is rep_unship, \
        "情境19：unship 裁決過時（check mode 同列 _unchecked）被當成 census 盲區"
    assert owner_report_verdict(1, {**rep, "_unchecked": ["2（非本批）：缺鏡像"]}) is None, \
        "情境19：census 盲區仍信任過時清單（少 owner 也會讓簽名不符）"
    assert owner_report_verdict(1, {**rep, "_stale_decisions": []}) is None, \
        "情境19：rc=1 卻無過時裁決，竟判可信"
    assert owner_report_verdict(0, {"_stale_decisions": []}) is None, "情境19：缺欄 artifact 竟判可信"
    assert owner_report_verdict(0, ["not", "a", "dict"]) is None, "情境19：頂層非 dict 竟判可信"
    gh19 = FakeGh()
    gh19.issues[7] = {"number": 7, "title": "[可能過時] ModB",
                      "body": make_marker(ISSUE_TYPE_STALE, "222", "H")}
    idx19 = index_issues([gh19.issues[7]])
    assert sync_decision_issue(rep, idx19, gh19), "情境19：開 issue 失敗"
    opened = [n for n, i in gh19.issues.items() if n != 7]
    assert len(opened) == 1, f"情境19：應新開一張裁決過時 issue：{gh19.issues}"
    body19 = gh19.issues[opened[0]]["body"]
    assert parse_markers(body19)[0][:2] == (ISSUE_TYPE_DECISION, DECISION_ISSUE_ID), "情境19：marker 身分錯誤"
    assert msg in body19 and "#7" in body19, f"情境19：body 缺過時鍵或相關 owner issue：{body19}"
    assert sync_decision_issue(rep, idx19, gh19) and len(gh19.issues) == 2 and not gh19.comments, \
        "情境19：清單不變卻重開或留言"
    assert sync_decision_issue(rep_unship, idx19, gh19) and len(gh19.issues) == 2, \
        "情境19：清單變動應更新同一張"
    assert unship in gh19.issues[opened[0]]["body"], "情境19：清單變動後 body 未更新"
    assert sync_decision_issue({**rep, "_stale_decisions": []}, idx19, gh19), "情境19：關 issue 失敗"
    assert opened[0] not in gh19.issues and (ISSUE_TYPE_DECISION, DECISION_ISSUE_ID) not in idx19, \
        "情境19：過時清單清空後 issue 未關閉"
    print("  ✅ 情境19 owner 裁決過時 → 單張 issue 開／更／關，census 盲區不信任過時清單")

    # 情境 20：API result=9 但更新紀錄頁可讀＝不公開，照常追蹤（不開「已下架」、已標下架者恢復）；
    # 錯誤頁維持下架；頁面讀不到（429）＝本輪不判，不得新標下架。
    page = '<div class="workshopItemTitle">A &amp; B</div><p id="1792348357"></p><p id="1792236999">x</p>'

    def fake_get(url):
        if url.endswith("/91"):
            return page
        if url.endswith("/92"):
            return "<h3>There was a problem accessing the item.</h3>"
        raise urllib.error.HTTPError(url, 429, "Too Many Requests", None, None)

    probed = probe_unlisted({"90": {"result": 1, "time_updated": 5}, "91": {"result": 9},
                             "92": {"result": 9}, "93": {"result": 9}}, get=fake_get)
    assert probed["90"] == {"result": 1, "time_updated": 5}, "情境20：公開項目被改動"
    assert probed["91"]["result"] == RESULT_OK and probed["91"]["time_updated"] == 1792348357, \
        f"情境20：不公開項目未換成 result=1＋最新時間：{probed['91']}"
    assert probed["91"]["title"] == "A & B", "情境20：標題未解 HTML 跳脫"
    assert probed["92"]["result"] == RESULT_NOT_FOUND, "情境20：錯誤頁被當成不公開"
    assert "93" not in probed, "情境20：讀取失敗未改成本輪不判"
    ts20 = {"items": {"91": {"time_updated": 1792348357, "removed": True, "removed_at": "2026-10-01T00:00:00Z"},
                      "92": {"time_updated": 1}, "93": {"time_updated": 1}}}
    ch20, rm20, new20, meta20 = classify_changes(["91", "92", "93"], probed, ts20)
    assert ch20 == [] and rm20 == ["92"] and new20 == ["92"], f"情境20：分類錯誤 {ch20} {rm20} {new20}"
    assert not meta20["91"]["removed"] and meta20["91"]["removed_at"] is None, "情境20：不公開項目未恢復追蹤"
    assert not meta20["93"]["removed"] and "last_result" not in meta20["93"], "情境20：讀不到頁面卻判了結果"
    print("  ✅ 情境20 不公開（result=9＋更新紀錄頁可讀）照常追蹤，錯誤頁維持下架，429 本輪不判")

    # 情境 21：steamcmd 卡住逾時＝該次嘗試失敗、照常重試；三次都逾時回 None（進 failed_ids），
    # 不得把 TimeoutExpired 丟出去中止整輪排程（2026-11-08 手動複驗時 3812456765 的下載卡住）。
    saved21 = (subprocess.run, time.sleep)
    plan21: list[str] = []
    try:
        with tempfile.TemporaryDirectory() as td:
            inst21 = Path(td)
            got21 = inst21 / "steamapps" / "workshop" / "content" / STEAM_APPID / "777"

            def fake_run21(cmd, **kw):
                if plan21.pop(0) == "hang":
                    raise subprocess.TimeoutExpired(cmd, kw.get("timeout"))
                got21.mkdir(parents=True, exist_ok=True)
                (got21 / "mod.info").write_text("id=X", encoding="utf-8")
                return subprocess.CompletedProcess(cmd, 0, STEAMCMD_SUCCESS_SIGNAL, "")

            subprocess.run, time.sleep = fake_run21, (lambda _s: None)
            plan21[:] = ["hang", "ok"]
            assert steamcmd_download("777", Path("steamcmd"), inst21) == got21, "情境21：逾時後重試成功卻沒回內容"
            shutil.rmtree(got21)
            plan21[:] = ["hang"] * 3
            assert steamcmd_download("777", Path("steamcmd"), inst21) is None, "情境21：三次都逾時應回 None"
            assert not plan21, "情境21：逾時後沒有照常重試到第三次"
    finally:
        subprocess.run, time.sleep = saved21
    print("  ✅ 情境21 steamcmd 逾時算一次失敗、照常重試，三次都逾時回 None（不中止整輪）")

    # 情境 22（schema 12）：script 引用鍵 `script_key`——item 參數拼出、引擎會查的翻譯鍵；
    # 舊 schema 11 基準只多這個 kind 時不得開 issue，同輪真變更照開。
    with tempfile.TemporaryDirectory() as td:
        root22 = Path(td)
        sf = root22 / "mods/M/42/media/scripts/items.txt"
        sf.parent.mkdir(parents=True)
        sf.write_text(
            "module Base {\n"
            "    item A { DisplayName = Dress A, DisplayCategory = FrockinDresses, }\n"
            "    item B { displaycategory = X, CLOTHINGEXTRASUBMENU = Up, }\n"
            "    item C { clothingItemExtraOption = A;B;, Tooltip = Tooltip_M_X, CustomContextMenu = Sip, }\n"
            "    item D { DisplayCategory = Old, DisplayCategory = New, }\n"
            "    item E { DisplayCategory = , Tooltip = Tooltip_NoComma }\n"
            "    item F { DisplayCategory = Line1\n        Icon = F, }\n"
            "    item G {\n        component C {\n            DisplayCategory = Inner,\n        },\n"
            "        DisplayCategory = Outer,\n    }\n"
            "    item H { DisplayCategory = FrockinDresses, }\n"
            "    item K { DisplayCategory = K1, }\n"
            "    item K { DisplayCategory = K2, }\n"
            "    /* item Z { DisplayCategory = Commented, } */\n"
            "}\n"
            "item Loose { DisplayCategory = Loose, }\n", encoding="utf-8")
        recs22 = extract_corpus(root22)
    sk22 = [r for r in recs22 if r[0] == "script_key"]
    want22 = ["ContextMenu_A", "ContextMenu_B", "ContextMenu_Sip", "ContextMenu_Up",
              "IGUI_ItemCat_FrockinDresses", "IGUI_ItemCat_K2", "IGUI_ItemCat_New",
              "IGUI_ItemCat_Outer", "IGUI_ItemCat_X", "Tooltip_M_X"]
    assert [r[2] for r in sk22] == want22 and all(r[2] == r[3] for r in sk22), \
        f"情境22：script_key 抽取錯誤 {[r[2] for r in sk22]}"
    assert recs22[-len(sk22):] == sk22, "情境22：script_key 須排在既有 record 之後（扣掉後順序不變）"
    assert ("script_item_dn", "mods/M/42/media/scripts/items.txt", "Base.A", "Dress A") in recs22, \
        "情境22：DisplayName 抽取被參數表改寫弄壞"
    rel22 = "mods/M/42/media/scripts/items.txt"
    json22 = "mods/M/42/media/lua/shared/Translate/EN/IG_UI.json"
    old22 = [r for r in recs22 if r[0] != "script_key"] + [rec("translate_en", json22, "IGUI_T", "Old")]
    st11 = {"mods": {"22": {"corpus_hash": "schema11-hash", "extractor_schema": 11,
                            "records": records_to_map(old22)}}}
    p22, ns22 = build_layer_a_plan("22", ["M22"], old22 + sk22, st11, set())
    assert p22 is None and ns22["extractor_schema"] == EXTRACTOR_SCHEMA \
        and any(r.startswith("script_key|") for r in ns22["records"]), \
        "情境22：11→12 只多 script_key 卻開 issue，或新 kind 沒進 baseline"
    chg22 = [r for r in old22 if r[0] != "translate_en"] + [rec("translate_en", json22, "IGUI_T", "New")]
    p22, _ = build_layer_a_plan("22", ["M22"], chg22 + sk22, st11, set())
    assert p22 is not None and "script_key|" not in p22["body"], \
        "情境22：11→12 吞掉同輪真變更，或把新 kind 當新增"
    st12 = {"mods": {"22": {"corpus_hash": corpus_hash(old22 + sk22), "extractor_schema": 12,
                            "records": records_to_map(old22 + sk22)}}}
    ren22 = [r if r[2] != "IGUI_ItemCat_X" else rec("script_key", rel22, "IGUI_ItemCat_Y", "IGUI_ItemCat_Y")
             for r in old22 + sk22]
    p22, _ = build_layer_a_plan("22", ["M22"], ren22, st12, set())
    assert p22 is not None and "- 新增鍵：1" in p22["body"] and "- 刪除鍵：1" in p22["body"], \
        "情境22：schema 12 類別改名應一增一刪"
    with tempfile.TemporaryDirectory() as td:
        no_mirror = Path(td) / "none.json"
        sk_st = {"extractor_schema": EXTRACTOR_SCHEMA,
                 "records": records_to_map([r for r in recs22 if r[0] != "script_item_dn"])}
        assert backfill_done(sk_st, no_mirror), "情境22：schema 12 含 script_key 的 state 應判完成"
        assert not backfill_done({**sk_st, "extractor_schema": 11}, no_mirror), \
            "情境22：schema 11 應判未完成（要重抽）"
    dead22 = "mods/M/42.12/media/lua/shared/Translate/EN/IG_UI_EN.txt"
    leg22 = "mods/M/42.20/media/lua/shared/Translate/EN/IG_UI_EN.txt"
    eff_rel = "mods/M/42.20/media/scripts/items.txt"
    dead_rel = "mods/M/42.12/media/scripts/items.txt"
    sk_recs22 = {f"script_key|{eff_rel}|K_txt": "", f"translate_en|{leg22}|K_txt": "",
                 f"script_key|{eff_rel}|K_none": "",
                 f"script_key|{eff_rel}|K_def": "",
                 f"translate_en|{eff_rel.replace('scripts/items.txt', 'lua/shared/Translate/EN/IG_UI.json')}|K_def": "",
                 f"script_key|{dead_rel}|K_dead": "", f"translate_en|{dead22}|K_dead": ""}
    mir22 = {f"translate_en|{leg22}|K_txt": "Legacy Text",
             f"translate_en|{eff_rel.replace('scripts/items.txt', 'lua/shared/Translate/EN/IG_UI.json')}|K_def": ""}
    got22 = script_key_gaps(sk_recs22, mir22, resolve_effective_branches(sk_recs22))
    assert got22 == {"K_txt": ["Legacy Text"], "K_none": []}, f"情境22：script_key_gaps 錯誤 {got22}"
    print("  ✅ 情境22 script_key：五參數抽取、11→12 不開假 issue、backfill_done、缺口 helper")

    # 情境 23（schema 13）：rid 路徑的 media／scripts／lua／shared 段正規化成小寫；root 與檔名不動，
    # owner 與檔名路由不變；12→13 只差大小寫不開 issue，同輪真變更照開。
    table23 = {
        "mods/M/42/Media/Scripts/Clothing/C.txt": "mods/M/42/media/scripts/Clothing/C.txt",
        "mods/Media/42/media/Lua/Shared/Translate/EN/UI.json": "mods/Media/42/media/lua/shared/Translate/EN/UI.json",
        "mods/M/Media/Scripts/Scripts.txt": "mods/M/media/scripts/Scripts.txt",
        "x/y/Media/Scripts/z.txt": "x/y/Media/Scripts/z.txt",
    }
    for raw, want in table23.items():
        got = canon_relpath(raw)
        assert got == want and canon_relpath(got) == got, f"情境23：canon_relpath({raw!r}) = {got!r}"
        r = f"translate_en|{raw}|K"
        assert owner_of(canon_rid(r)) == owner_of(r) and rid_file_key(canon_rid(r)) == rid_file_key(r), \
            f"情境23：正規化改到 owner 或檔名路由：{raw}"
    with tempfile.TemporaryDirectory() as td:
        root23 = Path(td)
        sf23 = root23 / "mods/M/42/Media/Scripts/Clothing/c.txt"
        sf23.parent.mkdir(parents=True)
        sf23.write_text("module Base {\n    item Cap { DisplayName = Cap, DisplayCategory = Hats, }\n}\n",
                        encoding="utf-8")
        tf23 = root23 / "mods/M/42/media/lua/Shared/Translate/EN/UI.json"
        tf23.parent.mkdir(parents=True)
        tf23.write_text('{"UI_A": "Alpha"}', encoding="utf-8")
        (tf23.parent / "UI_EN.txt").write_text('UI_EN = {\n    UI_B = "Beta",\n}\n', encoding="utf-8")
        recs23 = extract_corpus(root23)
    rels23 = {r[1] for r in recs23}
    assert rels23 == {"mods/M/42/media/scripts/Clothing/c.txt",
                      "mods/M/42/media/lua/shared/Translate/EN/UI.json",
                      "mods/M/42/media/lua/shared/Translate/EN/UI_EN.txt"}, f"情境23：抽取 relpath 未正規化 {rels23}"
    raw23 = [(k, rel.replace("media/scripts", "Media/Scripts").replace("lua/shared", "lua/Shared"), key, v)
             for k, rel, key, v in recs23]
    st23 = {"mods": {"23": {"corpus_hash": corpus_hash(raw23), "extractor_schema": 12,
                            "records": records_to_map(raw23)}}}
    p23, ns23 = build_layer_a_plan("23", ["M23"], recs23, st23, set())
    assert p23 is None and ns23["extractor_schema"] == EXTRACTOR_SCHEMA \
        and all(canon_rid(r) == r for r in ns23["records"]), "情境23：12→13 只差大小寫卻開 issue，或 rid 未正規化"
    chg23 = [r if r[2] != "UI_A" else (r[0], r[1], r[2], "Alpha 2") for r in recs23]
    p23, _ = build_layer_a_plan("23", ["M23"], chg23, st23, set())
    assert p23 is not None and "- 新增鍵：0" in p23["body"] and "- 刪除鍵：0" in p23["body"] \
        and "- 修改鍵：1" in p23["body"], "情境23：12→13 吞掉同輪真變更，或大小寫差異被當成增刪"
    st23_11 = {"mods": {"23": {"corpus_hash": "x", "extractor_schema": 11,
                               "records": records_to_map([r for r in raw23 if r[0] != "script_key"])}}}
    p23, _ = build_layer_a_plan("23", ["M23"], recs23, st23_11, set())
    assert p23 is None, "情境23：11→13 只多 script_key 且只差大小寫卻開 issue"
    print("  ✅ 情境23 rid 路徑大小寫正規化：owner／檔名不變、12→13 與 11→13 不開假 issue、真變更照開")

    # 情境 24：MOD 自己讀檔回答的鍵不進語料；同 MOD 的其他鍵、別的 MOD 的同名鍵照收。
    recs24 = [rec("translate_en", json22, "UI_PRPGE_A", "A"),
              rec("translate_en", json22, "Tooltip_RPGSkillTree_A", "A"),
              rec("translate_en", json22, "Sandbox_UOS_A", "A"),
              rec("script_key", rel22, "Tooltip_RPGSkillTree_A", "Tooltip_RPGSkillTree_A")]
    assert drop_self_read("3848809191", recs24) == recs24[2:], "情境24：自讀鍵沒濾掉，或濾過頭"
    assert drop_self_read("3826426915", recs24) == recs24, "情境24：濾到別的 MOD"
    print("  ✅ 情境24 自讀鍵：Umbrella PDA 等 MOD 自己讀檔的文字不進語料，其他鍵與其他 MOD 不受影響")

    # 情境 25：LOS 雜湊鍵的英文從 Lua 字面值對回；EN 檔已寫的鍵、沒有任何語言用到的字面值不收。
    with tempfile.TemporaryDirectory() as td25:
        media25 = Path(td25) / "mods/L/42/media/lua"
        tr25 = media25 / "shared/Translate"
        for lang25, body25 in {
            "CN": {_los_hash_key(t): "譯" for t in ("Stay down.", "It's \"ok\" — %d", "Hi", "In EN")},
            "EN": {_los_hash_key("In EN"): "In EN"},
        }.items():
            (tr25 / lang25).mkdir(parents=True)
            (tr25 / lang25 / "IG_UI.json").write_text(json.dumps(body25), encoding="utf-8")
        (media25 / "server").mkdir()
        (media25 / "server/a.lua").write_text(
            'x = { "!Stay down.", "It\'s \\"ok\\" — %d", \'~Hi\', "In EN", "Unused", "\\²" }', encoding="utf-8")
        got25 = {v for _, _, k, v in extract_corpus(Path(td25)) if k.startswith(_LOS_KEY)}
        rows25 = _iter_los_hash_records(Path(td25))
    assert got25 == {"Stay down.", "It's \"ok\" — %d", "Hi", "In EN"}, f"情境25：LOS 雜湊鍵抽錯 {got25}"
    assert len(rows25) == 3 and {r[1] for r in rows25} == {
        "mods/L/42/media/lua/shared/Translate/EN/IG_UI.json"}, "情境25：EN 檔已有的鍵重複收，或 relpath 不對"
    print("  ✅ 情境25 LOS 雜湊鍵：英文從 Lua 對回，標記字元、跳脫與非 ASCII 正確，不重複收")

    # 情境 26：只存雜湊的模組——增改刪照樣發現，plan 與 state 都不得出現原文；替代鏡像只給代號，
    # 但空字串／純空白／等於 item id／壞形要還原得出來（缺口判定靠它們）。
    ui26, sc26 = "mods/H/42/media/lua/shared/Translate/EN/UI.json", "mods/H/42/media/scripts/a.txt"
    old26 = [rec("translate_en", ui26, "UI_H_A", "Secret alpha line"),
             rec("translate_en", ui26, "UI_H_B", "Secret beta line"),
             rec("translate_en", ui26, "UI_H_Blank", " "), rec("translate_en", ui26, "UI_H_Empty", ""),
             rec("script_item_dn", sc26, "Base.Rag", "Rag"),
             rec("script_item_dn", sc26, "Base.Bad", "Secret name\nIcon = X"),
             rec("script_key", sc26, "Secret free tooltip", "Secret free tooltip"),
             rec("script_key", sc26, "Tooltip_H_Ok", "Tooltip_H_Ok")]
    _, st26 = build_layer_a_plan("26", ["H"], old26, {"mods": {}}, set(), True)
    new26 = [rec("translate_en", ui26, "UI_H_A", "Secret alpha changed"),
             rec("translate_en", ui26, "UI_H_C", "Secret gamma line")] + old26[2:]
    p26, _ = build_layer_a_plan("26", ["H"], new26, {"mods": {"26": st26}}, set(), True)
    assert p26 is not None and all(f"- {k}鍵：1" in p26["body"] for k in ("新增", "刪除", "修改")), \
        "情境26：新增、刪除、修改沒有各發現一筆"
    assert "Secret" not in json.dumps([p26, st26], ensure_ascii=False), "情境26：issue 或 state 夾帶原文"
    assert st26[HASH_ONLY] is True and hash_only_state_problem(st26) is None, "情境26：基準不合格"
    assert f"script_key|{sc26}|Tooltip_H_Ok" in st26["records"], "情境26：真的翻譯鍵被遮掉"
    mir26 = {rid.rpartition("|")[2]: v for rid, v in hash_only_mirror(st26).items()}
    assert (mir26["UI_H_Blank"], mir26["UI_H_Empty"], mir26["Base.Rag"]) == (" ", "", "Rag"), \
        "情境26：空白或 id-only 沒還原，會被當成缺口"
    assert mir26["Base.Bad"].endswith("\n") and mir26["UI_H_A"] == as_hash_token("Secret alpha line"), \
        "情境26：壞形或代號不對"
    print("  ✅ 情境26 只存雜湊：增改刪都發現，issue 與 state 零原文，替代鏡像還原空白與壞形")

    print("\n✅ self-test 二十六情境全通過。")
    return 0


# ============================================================
# 入口
# ============================================================
def main() -> None:
    parser = argparse.ArgumentParser(
        description="MinidoracatModLangFor42 雙上游追蹤器",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
使用範例：
  uv run scripts/tracker.py as1-list               # 擷取 As1 網站名單（參考快照），As1 支援的 MOD 補登進名冊
  uv run scripts/tracker.py gen-watchlist          # metadata ∪ registry active → watchlist.json（含 As1）
  uv run scripts/tracker.py --dry-run --limit 5    # 真打 API 查 5 個時間戳，不下載/不開 issue
  uv run scripts/tracker.py self-test              # 二十六情境 mock 測試
  uv run scripts/tracker.py check  --out c.json    # workflow check job
  uv run scripts/tracker.py diff   --in c.json --out d.json --steamcmd <path>
  uv run scripts/tracker.py issue  --in d.json     # workflow issue+state job
  uv run scripts/tracker.py fetch-en --only <wid> --steamcmd <path>
  uv run scripts/tracker.py check-leak --only <wid> --since origin/main --files <要外送的檔…>
        """,
    )
    parser.add_argument(
        "command", nargs="?", default="run",
        choices=["as1-list", "gen-watchlist", "run", "check", "diff", "issue", "self-test",
                 "backfill-en", "fetch-en", "check-leak", "coverage"],
        help="執行的命令（預設：run）",
    )
    parser.add_argument("--files", nargs="*", default=[], help="check-leak：另外要查的檔案")
    parser.add_argument("--since", default=None,
                        help="fetch-en：改拿哪個 commit 的雜湊基準比（預設 metadata 的 en_reviewed 那版）；"
                             "check-leak：另查這之後的 commit")
    parser.add_argument(
        "--only", default=None,
        help="backfill-en：只處理這些 workshop_id（逗號分隔），供抽查／重跑失敗清單；"
             "fetch-en／check-leak：一個只存雜湊的 workshop_id",
    )
    parser.add_argument(
        "--force", action="store_true",
        help="backfill-en：已完成者也重抽（schema 未變但想強制重建時用）",
    )
    parser.add_argument("--dry-run", action="store_true", help="只印計畫，零 issue 零 commit")
    parser.add_argument(
        "--bootstrap", action="store_true",
        help="本機首建 baseline：允許空 state 起跑，並豁免 CI 缺 baseline fail-fast",
    )
    parser.add_argument("--limit", type=int, default=0, help="只處理前 N 個 workshop_id（0=全部）")
    parser.add_argument("--batch", type=int, default=18, help="API 批次大小（預設 18）")
    parser.add_argument("--steamcmd", default=None, help="steamcmd 執行檔路徑（diff/run 非 dry-run 需要）")
    parser.add_argument("--install-dir", default=None, help="steamcmd 下載目錄（預設 tracker-state/_dl）")
    parser.add_argument("--in", dest="inp", default=None, help="輸入 artifact 路徑（diff/issue）")
    parser.add_argument("--out", default=None, help="輸出 artifact 路徑（check/diff）")
    args = parser.parse_args()

    try:
        if args.command == "as1-list":
            sys.exit(cmd_as1_list())
        elif args.command == "gen-watchlist":
            sys.exit(cmd_gen_watchlist())
        elif args.command == "run":
            sys.exit(cmd_run(args))
        elif args.command == "check":
            sys.exit(cmd_check(args))
        elif args.command == "diff":
            sys.exit(cmd_diff(args))
        elif args.command == "issue":
            sys.exit(cmd_issue(args))
        elif args.command == "self-test":
            sys.exit(cmd_self_test())
        elif args.command == "backfill-en":
            sys.exit(cmd_backfill_en(args))
        elif args.command == "fetch-en":
            sys.exit(cmd_fetch_en(args))
        elif args.command == "check-leak":
            sys.exit(cmd_check_leak(args))
        elif args.command == "coverage":
            sys.exit(cmd_coverage(args))
    except HashOnlyPolicyError as exc:
        sys.exit(f"❌ {exc}")


if __name__ == "__main__":
    main()
