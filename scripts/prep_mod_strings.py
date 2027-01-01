# /// script
# requires-python = ">=3.11"
# ///
"""把一或多個 mod 的有效缺口抽成「相異字串清單」，供補譯流程使用。

    uv run scripts/prep_mod_strings.py <wid> [<wid> ...] --out <檔案>

本支提**所有落點檔對得上的 JSON／script 物品名有效缺口**；物品名走專用 getter，
不依賴 MOD Lua consumer。

兩類來源：上游 `Translate/EN` 的鍵（`translate_en`），以及 script 定義的物品顯示名
（`script_item_dn`，落點固定 `ItemName`、鍵為完整 fullType `Module.Item`）。後者需
per-mod `extractor_schema >= 9` 才有 module 可精確比對；不可判定者逐類計數列出，
**不靜默跳過**（#221 的病因就是靜默：報表報 0、玩家看到一整批英文物品名）。

`shipped` 取 **dist**（已套 vanilla／unshipped 出貨抑制），`tracker.py coverage` 取
**真相層**；兩者對缺口的結論相同——差集實測 146 鍵全是 vanilla 鍵，而 vanilla 在兩邊
都另外扣掉。問的問題不同（「dist 出貨了嗎」vs「真相層收了嗎」），別把差集當成矛盾。

輸出每項：
    en / keys（連動出貨鍵數）/ files（落點檔）/ key_samples / wid
並附 `_gap`：`"<落點檔>|<鍵>" -> en`，落地時用它把譯文展開回所有鍵。
`_langfor42_keys`：和本機本體翻譯包 LangFor42 同鍵、又沒登記 `langfor42_shared_keys.json` 的缺口，
已移出 `_gap`／`strings`（`{"<落點檔>|<鍵>": {en, wid}}`；`null`＝沒比對，例如找不到 LangFor42）。
這些多半是 MOD 另寫英文的原版名稱鍵，要使用者裁決登記 `unshipped_keys.json` 第三類或可共存。

`_owner_conflicts`／`_owner_conflicts_other`／`_owner_conflicts_resolved` 的每個 owner
條目帶 `{en, has_json_en, en_source}`（見 `annotate`）：`has_json_en` 決定「抑制後這個
owner 的玩家看到自己 mod 的英文，還是字面鍵名」，是 translate／unship 裁決的承重事實。

`--check-decisions`（`--owner-report*` 隱含）另建 vanilla-inclusive census `census_v`（同一套
收斂、不扣本體鍵），驗 `sources/owner_variants.json`（條件譯文）的簽名與 owner 分組；
`--owner-report` 另寫 `sources/owner_conflicts.tsv`（census_v 的衝突鍵，衝突提醒資料）。

有效性判準見 tracker.resolve_effective_branches：`common` ＋唯一最佳版本夾。
此處**只濾分支不濾副檔名**——`_EN.txt` 的鍵在執行期沒有 EN 定義，但我方譯文
照樣生效（Translator 按鍵查譯文），把它們算進缺口才對。
"""
from __future__ import annotations

import argparse
import collections
import hashlib
import json
import os
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tracker  # noqa: E402
from coverage_survey import DIST_CH, WHITELIST, target_file  # noqa: E402
import test_vanilla_no_override as base_gate  # noqa: E402  ⑦ [4] 的本體翻譯包讀法與可共存清單，同一把尺

ROOT = Path(__file__).resolve().parent.parent


def _jload(p):
    with open(p, encoding="utf-8") as f:
        return json.load(f)


def branch_ok(rid: str, eff: dict[str, set[str]]) -> bool:
    _, _, rest = rid.partition("|")
    relpath, _, _ = rest.partition("|")
    parts = relpath.split("/")
    if len(parts) < 3 or parts[0] != "mods":
        return True
    return parts[2] in eff.get(parts[1], set())


# owner 粒度（mod root）的定義以 tracker 為準（`coverage` 同一把尺），勿在此再實作一份。
owner_of = tracker.owner_of


_QUOTES = str.maketrans({"\u2019": "'", "\u2018": "'", "\u201c": '"', "\u201d": '"'})


def norm_en(s: str) -> str:
    """衝突比對用的**保守**正規化：彎引號折成直引號 ＋ 同行空白收斂。

    逐字元相等會讓同一個 workshop 項目底下的**變體 mod**（`Firearms` vs `FirearmsBETA`、
    `vlmainquest1` vs `..._legacy_42_12`、`GaelGunStore` vs `..._Legacy`）因排版級漂移全部
    升格成 blocking：實測 wid `3620552991` 的 `IGUI_VLQ_2_Task_q1s038` 兩側只差
    `Dr. Venter's` 的 `’`(U+2019) vs `'`。那種「衝突」對譯文沒有語意差別，卻讓 prep 對整個
    mod 恆非零退出且無自動出路。正規化後全等即不算衝突；**原值照樣寫進 artifact** 供人核。

    **刻意不用 NFKC**：它會把全形字母與相容字元（`Ⅳ`、`㎜`、上標）折成普通字元，而那些
    在型號／單位文案裡是有語意的差異，折掉就是把真 owner 衝突靜默合併——與 census 的
    fail-closed 取向相反。空白只收斂「行內」的連續空白，不把多行合成一行；行的切法用
    `str.splitlines()`，故 `\v`／`\f`／`U+2028/2029` 等也算換行並統一改寫成 `\n`、行首尾
    空白（含 NBSP）被剝除——`"a\u2028b"` 與 `"a\nb"` 正規化後同值。實務影響≈0（值含
    換行者早被 `malformed` 擋在 census 外），列出是讓邊界可查。
    """
    return "\n".join(" ".join(line.split())
                     for line in s.translate(_QUOTES).splitlines())


def census_signature(owners: dict[str, str]) -> str:
    """該鍵完整 census 的簽名：`sorted((owner, raw_en))` 的 canonical JSON sha256[:16]。

    **必須錨定完整的 owner→原值對映**，不能只記「這個鍵已裁決過」：只標一次的話，日後
    新增 owner 或上游改值都會被永久放行，而那正是需要重新裁決的時機。用**原值**而非
    `norm_en` 正規化值——裁決是對著實際上游文本做的。

    **序列化必須是 canonical JSON，不可用 `f"{o}={v}"` 串接**：EN 值本身可含 `=` 與換行
    （`malformed` 那類上游值就是），`{"a": "b\\nc=d"}` 與 `{"a": "b", "c": "d"}` 會壓成同一
    字串，造成裁決錯誤命中而放行一個從未裁決過的衝突。
    """
    return hashlib.sha256(
        json.dumps(sorted(owners.items()), ensure_ascii=False,
                   separators=(",", ":")).encode("utf-8")
    ).hexdigest()[:16]


# `has_json_en` 用的來源標記：script DisplayName 不是 Translate 檔，走的是
# `getItemNameFromFullType()` → `Item.getDisplayName()` 的 fallback 路徑。
EN_SOURCE_SCRIPT = "script"


def loadable_json(basename: str) -> bool:
    """這個上游來源檔在 B42 會被 `Translator` 載入嗎？

    **兩個條件都要滿足**，缺一即取不到 EN：
      * 副檔名是 `.json`——`Translator.tryFillMapFromFile()` 的路徑寫死 `.json`
        （`Translator.java:354`），legacy `_EN.txt` 在 B42 永不被讀取。
      * 檔名 stem 在 `Translator.BY_NAME` 的 31 個白名單內——故 `UI_EN.json`
        這種「是 json 但檔名不對」的死檔同樣不算（As1 上游就有這樣出貨的）。
    """
    stem, _, ext = basename.rpartition(".")
    return ext == "json" and stem in WHITELIST


def _src_rank(base: str) -> int:
    """`src`（抑制後 runtime fallback 來源）的載入優先序：可載入 JSON > script > 死檔。

    **與值（`out`）的分支優先序正交**——兩者回答的是不同問題：
      * `out` 是「上游語意值」：`_EN.txt` 的值同樣代表上游怎麼寫，故照引擎的分支
        優先序（`common` → 版本夾）覆寫，census 比 owner 衝突用的就是它。
      * `src` 是「抑制這個鍵之後玩家看到什麼」：`_EN.txt` 與非白名單檔名**永不被
        `Translator` 載入**（`tryFillMapFromFile()` 路徑寫死 `.json`）。

    沿用分支優先序覆寫 `src` 會在「`common` 有可載入 json、有效版本夾只有 `_EN.txt`」
    時把來源降級成死檔——**錯告的方向是「把有英文底層的說成沒有」**：`annotate` 對死檔
    basename 判 `has_json_en=False`，`OWNER_CONFLICTS.md` 於是渲染成 `_(死檔 …)_`，
    讓維護者以為「unship 後玩家看到字面鍵名」，而實際上 `common` 的可載入 json 仍會
    顯示該 mod 自己的英文，unship 的代價被高估。實例：`3437429771/Injectors` 的
    `ContextMenu_Inject` 有 `common/…/ContextMenu.json` 與 `42/…/ContextMenu_EN.txt`，
    後者覆蓋前者後被錯標成死檔。故此處只在**同等級**才沿分支優先序覆寫（後遇到的勝出）。

    **已知界限（未修，動它會改到 census 語意）**：`converge_owner` 的三個撤銷分支
    （鏡像缺值／首次即空值／純空白）仍無條件 `out.pop` ＋ `src.pop`，與 rank 無關。
    死檔 rid 不影響執行期，嚴格說它不該觸發撤銷；但 `out` 的撤銷語意牽動 census 的
    owner 集合（進而是既有裁決的 `census_signature`），故不在此處一併改。需要三個
    同鍵 rid 的特定組合才會顯性化（可載入 json → 死檔缺值 → 死檔有值），實務罕見。
    """
    if base == EN_SOURCE_SCRIPT:
        return 1
    return 2 if loadable_json(base) else 0


def annotate(owners: dict[str, str], srcs: dict[str, str]) -> dict[str, dict]:
    """把 `{owner: en}` 加註成 `{owner: {en, has_json_en, en_source}}`，供裁決用。

    裁決 `translate` 還是 `unship` 的關鍵是「抑制後這個 owner 的玩家看到什麼」：
      * `has_json_en: true` → 看到該 mod 自己的英文（Translator map 有 EN 底層）。
      * `has_json_en: false` 且 `en_source` 是死檔（`*_EN.txt`／非白名單檔名）
        → 看到 `getTextInternal()` 回傳的**字面鍵名**（`Translator.java:495`）。
        unship 對這個 owner 是有可見代價的，要在 reason 裡記為已接受殘留。
      * `has_json_en: false` 且 `en_source == EN_SOURCE_SCRIPT` → 仍看到英文，但走
        `getItemNameFromFullType()` → `Item.getDisplayName()` 的 fallback，不經
        Translator。**不可與死檔混為一談**，故 `en_source` 必須一起輸出。

    `srcs` 缺該 owner 時 `en_source` 為 `None`、`has_json_en` 為 `False`——那是
    en_src 與 census 不同步（不該發生），保守當成沒有 EN 底層而非靜默放行。
    """
    return {o: {"en": en,
                "has_json_en": bool(srcs.get(o)) and loadable_json(srcs[o]),
                "en_source": srcs.get(o)}
            for o, en in owners.items()}


OWNER_CONFLICTS_MD = ROOT / "OWNER_CONFLICTS.md"


def _md_pipe(s: str) -> str:
    """轉義表格用的 `|`。**backtick 內也要轉**：GFM 的表格切欄發生在 inline 解析之前，
    code span 不保護 `|`（規範明文要求「including inside other inline spans」）。
    落點鍵本身就是 `IG_UI|IGUI_X` 這種形狀，漏轉會讓整列往右錯位一格。
    """
    return s.replace("|", "\\|")


def _md_cell(s: str, limit: int = 600) -> str:
    """把上游英文／裁決摘要塞進 Markdown 表格單元格。

    上游值可含 `|`（會拆斷表格）、換行、以及 `<br>`／`<RGB:..>` 這類 PZ 標記（`<`
    在 Markdown 裡會被當 HTML 起始）。全部轉義；換行折成空白以維持單列。

    `limit` 預設放寬到 600：`reason` 是這份公開紀錄的核心價值（MOD 作者要據此判斷
    該不該改自己的鍵名），截短到看不出結論就失去意義。
    """
    s = (s.replace("\\", "\\\\").replace("|", "\\|")
          .replace("<", "&lt;").replace(">", "&gt;"))
    s = " ".join(s.split())
    return s if len(s) <= limit else s[:limit - 1] + "…"


def _owner_cell(owners: dict[str, str], srcs: dict[str, str]) -> str:
    """owner 欄：各 owner 的上游英文＋「抑制後看得到什麼」標記（json／script／死檔）。"""
    ann = annotate(owners, srcs)
    parts = []
    for o in sorted(ann):
        a = ann[o]
        tag = ("json" if a["has_json_en"]
               else "script" if a["en_source"] == EN_SOURCE_SCRIPT
               else f"死檔 {a['en_source']}" if a["en_source"] else "來源未知")
        parts.append(f"`{_md_pipe(o)}` = {_md_cell(a['en'], 60)} _({tag})_")
    return "<br>".join(parts) or "_census 查無 owner_"


def render_owner_report(decided: dict, census: dict[str, dict[str, str]],
                        en_src: dict[str, dict[str, str]],
                        pending: dict[str, dict[str, str]] | None = None,
                        shipped_ch: dict[str, str] | None = None) -> str:
    """把裁決台帳與未裁決衝突渲染成公開紀錄 `OWNER_CONFLICTS.md`。

    **為什麼放在本檔而不是 `build_mod.py`**（#245 項目 2 原本建議比照 `manifest`）：
    表格要的「owner 清單與各自上游英文」只存在於 census（tracker state ＋
    `sources/en` 鏡像），`owner_conflict_decisions.json` 只有 `signature` hash。
    讓 build 去算 census 就是把本檔的收斂邏輯複製第二份，違反「不要另寫第二套」。

    `pending` 是全庫**尚未裁決**的衝突（台帳沒有條目者；已登記但過時的仍列在原裁決節）。
    它們同樣公開：譯文可能只符合其中一個 MOD，玩家要能查到「為什麼這裡怪怪的」
    （2026-09-27 使用者裁決）。該節附目前出貨的繁中（`shipped_ch`，缺＝未出貨）。
    """
    rows = {"unship": [], "translate": []}
    for fk, d in sorted(decided.items()):
        if not isinstance(d, dict):
            continue
        action = d.get("action", "translate")
        if action not in rows:
            continue
        up = d.get("upstream_report")
        up_cell = _md_cell(str(up), 60) if up else "—"
        rows[action].append(
            f"| `{_md_pipe(fk)}` | {_owner_cell(census.get(fk) or {}, en_src.get(fk) or {})} | "
            f"{_md_cell(d.get('reason') or '')} | {up_cell} |")
    pend = {fk: o for fk, o in (pending or {}).items() if fk not in decided}
    pend_rows = [
        f"| `{_md_pipe(fk)}` | {_owner_cell(o, en_src.get(fk) or {})} | "
        f"{_md_cell((shipped_ch or {}).get(fk) or '（未出貨）', 60)} |"
        for fk, o in sorted(pend.items())]

    n_uns, n_tr = len(rows["unship"]), len(rows["translate"])
    tally: collections.Counter = collections.Counter()
    for fk in decided:
        for o, a in annotate(census.get(fk) or {}, en_src.get(fk) or {}).items():
            tally["json" if a["has_json_en"]
                  else "script" if a["en_source"] == EN_SOURCE_SCRIPT else "dead"] += 1
    out = [
        "# owner 衝突裁決紀錄",
        "",
        "**本檔由 `uv run scripts/prep_mod_strings.py --owner-report` 生成，勿手改。**",
        "裁決理由的真相層是 `sources/owner_conflict_decisions.json`。",
        "",
        "PZ 的 `Translator` 把每個 mod 的翻譯檔載入**同一張全域字串表**，沒有「只在某個",
        "mod 啟用時生效」這種機制。因此當兩個 MOD 用同一個代號指向不同的東西時，任一譯名",
        "都會讓另一批玩家看到錯的內容。本檔記錄這些衝突各自怎麼處理，以及為什麼；"
        "**尚未處理的衝突也列在最後一節**，遇到譯名跟自己的 MOD 對不上時，"
        "可用 MOD 的 Workshop ID 在本頁搜尋。",
        "",
        "| 處理方式 | 說明 |",
        "|---|---|",
        "| `translate` | 找到對每個 MOD 都成立的中性譯名，照常出貨中文。 |",
        "| `unship` | 不同實體、沒有誠實的中性譯名，該鍵不出貨中文。 |",
        "| 尚未裁決 | 還沒查證。若已有中文，那是照其中一個 MOD 的英文翻的，"
        "另一個 MOD 的玩家可能看到對不上的譯名。 |",
        "",
        "`unship` 之後玩家看到什麼，取決於該 MOD 自己有沒有 B42 讀得到的英文：",
        "",
        "| 標記 | 意義 |",
        "|---|---|",
        "| _(json)_ | 該 MOD 有可載入的 `.json` 英文檔 → 顯示它自己的英文。 |",
        "| _(script)_ | 物品名寫在 `media/scripts` → 引擎 fallback 到 script，仍顯示英文。 |",
        "| _(死檔 …)_ | 英文只放在 B42 已不讀取的檔（`*_EN.txt`、非白名單檔名）→ "
        "**顯示代號而非英文**。要解決得請該 MOD 作者改用 `.json`。 |",
        "",
        "**上游回報責任**：本包負責把可驗證的檔名、鍵名、上游原文與機制原因查清楚並"
        "記錄在本檔，但**不代為向 MOD 作者回報，也不代為追蹤上游是否修復**。"
        "需要該 MOD 中文化的玩家（實際使用者或翻譯申請者）請自行拿本檔資訊向原作者反映。"
        "上游把文字改成標準的 JSON 翻譯機制、或把撞名的代號改開之後，本包就能接手翻譯；"
        "在那之前維持現行裁決。「已回報上游」欄僅在有人回報並提供連結時才會填寫。",
        "",
        f"現況：已裁決 **{n_uns + n_tr}** 個鍵（`unship` {n_uns}、`translate` {n_tr}）。"
        f"這些鍵的 owner 條目共 {sum(tally.values())} 筆："
        f"可載入 `.json` {tally['json']}、script {tally['script']}、死檔 {tally['dead']}。"
        f"另有 **{len(pend_rows)}** 個鍵尚未裁決。",
    ]
    for action, title, lead in [
        ("unship", "不出貨的鍵", "這些鍵沒有中文。上游英文與各 MOD 的顯示行為如下。"),
        ("translate", "採中性譯名的鍵", "這些鍵有中文，且該譯名對每個 MOD 都成立。"),
    ]:
        out += ["", f"## {title}（{len(rows[action])}）", "", lead, "",
                "| 鍵 | owner 與上游英文 | 裁決摘要 | 已回報上游 |",
                "|---|---|---|---|"] + rows[action]
    out += ["", f"## 尚未裁決的衝突（{len(pend_rows)}）", "",
            "這些鍵被多個 MOD 定義成不同的英文，還沒查證出對每個 MOD 都成立的譯名。"
            "「目前出貨的繁中」通常是照其中一個 MOD 的英文翻的，不一定符合你裝的那一個。", "",
            "| 鍵 | owner 與上游英文 | 目前出貨的繁中 |",
            "|---|---|---|"] + pend_rows
    return "\n".join(out) + "\n"


# 條件譯文真相檔（人工真相 #16，`references/variants.md`）。環境變數可改指拋棄式測試檔；
# 路徑在執行期由 ROOT 算，測試 harness 改指 ROOT 時才不會穿透讀到真 repo。
OWNER_VARIANTS_ENV = "MODLANG_OWNER_VARIANTS"


def owner_variants_path(root: Path) -> Path:
    return Path(os.environ.get(OWNER_VARIANTS_ENV) or root / "sources/owner_variants.json")


def _variant_shape_problem(fk: str, e) -> str | None:
    """條目結構不合 schema 的理由，合格則 None（與 census 無關的部分）。"""
    fname, sep, key = fk.partition("|")
    if not (sep and fname and key) or not isinstance(e, dict):
        return "條目鍵或形狀壞損"
    kind = e.get("kind")
    if kind not in ("conflict", "vanilla"):
        return f"未知 kind={kind!r}（只接受 conflict／vanilla）"
    if not isinstance(e.get("signature"), str) or not e["signature"]:
        return "缺 signature"
    groups = e.get("groups")
    if not isinstance(groups, list) or not groups:
        return "groups 須為非空清單"
    seen: list[str] = []
    for g in groups:
        if not isinstance(g, dict) or not isinstance(g.get("owners"), list) or not g["owners"]:
            return "每個 group 須有非空 owners 清單"
        if not all(isinstance(g.get(f), str) for f in ("en", "ch", "cn")):
            return "每個 group 須有字串 en／ch／cn"
        if tracker.is_hash_token(g["en"]):
            return "en 是指紋代號（只存雜湊的模組），不能當條件譯文的英文"
        if "approved" in g and (kind != "vanilla" or not isinstance(g["approved"], str)):
            return ("group 的 approved 只限 kind=vanilla，且須為字串"
                    "（逐 MOD 核准本體鍵條件譯文的紀錄）")
        seen += g["owners"]
    if kind == "vanilla":
        skip = e.get("skip_owners", [])
        if not isinstance(e.get("vanilla_en"), str) or not isinstance(skip, list):
            return "kind=vanilla 須有字串 vanilla_en 與 skip_owners 清單"
        if not isinstance(e.get("approved", ""), str):
            return "approved 須為字串"
        seen += skip
    elif any(f in e for f in ("skip_owners", "vanilla_en", "approved")):
        return "kind=conflict 不得有 skip_owners／vanilla_en／approved（本體鍵改用 kind=vanilla）"
    if not all(isinstance(o, str) and "/" in o for o in seen):
        return "owner 須為 `<wid>/<root>` 字串"
    if len(set(seen)) != len(seen):
        return "同一 owner 出現在多個 group／skip_owners"
    return None


def variant_grouping(owners: dict[str, str], vanilla_en: str | None
                     ) -> tuple[list[dict], list[str]]:
    """census owner 的條件譯文分組（唯一實作：檢查、`_stale_variants` 建議、K 列組號共用）。

    同 `norm_en` 同組；組序依排序後 owner 先見順序，組內 owner 排序，`en` 取組內第一個
    owner 的原值。給 `vanilla_en` 時，英文與本體相同的 owner 拆成 `skip_owners`。
    回 ([{"owners", "en"}], skip_owners)。
    """
    by: dict[str, list[str]] = {}
    for o in sorted(owners):
        by.setdefault(norm_en(owners[o]), []).append(o)
    vn = norm_en(vanilla_en) if vanilla_en is not None else None
    return ([{"owners": os_, "en": owners[os_[0]]} for n, os_ in by.items() if n != vn],
            by.get(vn, []) if vn is not None else [])


def check_owner_variants(entries: dict, census_v: dict[str, dict[str, str]],
                         scoped: dict, blind: set[str]
                         ) -> tuple[list[str], list[str], dict[str, dict]]:
    """驗 `owner_variants.json` 對 vanilla-inclusive census。

    回 (`_unchecked`, `_stale_decisions`, `_stale_variants`)：形狀壞損與 census 盲區列第一個；
    簽名過時與分組和 census 不符列第二個（需人工重新裁決），並在第三個附重新分組的建議
    （新簽名、`variant_grouping` 的分組，譯文欄留給維護者重譯）。
    """
    bad: list[str] = []
    stale: list[str] = []
    proposals: dict[str, dict] = {}
    for fk, e in entries.items():
        if fk.startswith("_"):
            continue
        if why := _variant_shape_problem(fk, e):
            bad.append(f"{fk}：owner_variants 條目形狀壞損（{why}）")
            continue
        if fk in blind:
            bad.append(f"{fk}：相關 owner 鏡像缺值或上游格式壞損，census 不可判定"
                       "（先修鏡像，不得據此改條件譯文）")
            continue
        owners = census_v.get(fk, {})
        fname, _, key = fk.partition("|")
        in_vanilla = key in set(scoped.get(f"{fname}.json", ()))
        vanilla_en = e.get("vanilla_en") if in_vanilla else None
        groups, skip_want = variant_grouping(
            {o: vanilla_en if vanilla_en is not None and v == tracker.as_hash_token(vanilla_en) else v
             for o, v in owners.items()}, vanilla_en)
        problems: list[str] = []
        if e["signature"] != census_signature(owners):
            message = f"{fk}：條件譯文過時（owner 或上游英文變了）"
        else:
            skip = e.get("skip_owners", [])
            listed = {o for g in e["groups"] for o in g["owners"]} | set(skip)
            if listed != set(owners):
                problems.append(f"owner 集合不符（多 {sorted(listed - set(owners))}、"
                                f"少 {sorted(set(owners) - listed)}）")
            elif (sorted(sorted(g["owners"]) for g in e["groups"])
                  != sorted(g["owners"] for g in groups) or sorted(skip) != skip_want):
                problems.append("owner 分組與英文異同不符（同英文同組；本體鍵與本體同英文者列"
                                " skip_owners）")
            for g in e["groups"]:
                gn = norm_en(g["en"])
                problems += [f"{o} 的英文與所屬 group 的 en 不同" for o in g["owners"]
                             if o in owners and norm_en(owners[o]) != gn]
            if e["kind"] == "conflict":
                if in_vanilla:
                    problems.append("是本體鍵，須改 kind=vanilla 並逐案核准")
                if len({norm_en(v) for v in owners.values()}) < 2:
                    problems.append("census 已無英文衝突，條件譯文應退役")
            elif not in_vanilla:
                problems.append("不在 vanilla_keys.json 的 scoped 基準內，不是本體鍵")
            if not problems:
                continue
            message = f"{fk}：條件譯文分組與 census 不符（{'；'.join(problems)}）"
        stale.append(message)
        proposals[fk] = {"kind": "vanilla" if in_vanilla else "conflict",
                         "signature": census_signature(owners), "vanilla_en": vanilla_en,
                         "groups": groups, "skip_owners": skip_want, "reason": message}
    return bad, stale, proposals


def tsv_escape(s: str) -> str:
    """資料檔欄位跳脫（注入器逆轉）：`\\`→`\\\\`、TAB→`\\t`、LF→`\\n`、CR→`\\r`，反斜線先轉。"""
    return s.replace("\\", "\\\\").replace("\t", "\\t").replace("\n", "\\n").replace("\r", "\\r")


OWNER_CONFLICTS_TSV_HEADER = (
    "# Generated by scripts/prep_mod_strings.py --owner-report; do not edit.\n"
    "# K<TAB>file|key<TAB>group:wid/root ... (same group number = same English;"
    " numbered by sorted owner order; fields escape \\\\ \\t \\n \\r)"
)


def render_owner_conflicts_tsv(census_v: dict[str, dict[str, str]]) -> str:
    """`sources/owner_conflicts.tsv`：census_v 中 ≥2 種 `norm_en` 的鍵，一鍵一列 K。"""
    rows = [OWNER_CONFLICTS_TSV_HEADER]
    for fk in sorted(census_v):
        groups, _ = variant_grouping(census_v[fk], None)
        if len(groups) < 2:
            continue
        gid = {o: i for i, g in enumerate(groups, 1) for o in g["owners"]}
        rows.append("\t".join(["K", tsv_escape(fk),
                               *(f"{gid[o]}:{tsv_escape(o)}" for o in sorted(census_v[fk]))]))
    return "\n".join(rows) + "\n"


def converge_owner(recs: dict, mirror: dict, eff: dict, *, vanilla: set[str],
                   dn_gap: dict[str, set[str]],
                   src: dict[tuple[str, str], str] | None = None
                   ) -> dict[tuple[str, str], str]:
    """把一個 wid 的 record 收斂成 `{(owner, "檔|鍵"): en}`，**不扣 shipped**。

    兩層優先序都在同一個 owner 內套（跨 owner 是衝突，不是覆寫）：
      * 分支層：`common` 先、有效版本夾後覆寫（引擎讓版本夾疊在 common 之上）。
      * 來源層：`translate_en` 勝過 `script_item_dn`（引擎先查 ItemName map，查不到才
        退回 `Item.getDisplayName()`）。上游留白的 `translate_en` 同樣參與——它會把
        同鍵的 script DisplayName 頂掉，只 `continue` 會留下無據的英文。
    `dn_gap` 是 `_item_dn_stats` 判出的可補物品名，形狀 `{owner: {fullType}}`。
    `src` 是選配 out-param：填入每個 `(owner, "檔|鍵")` **勝出來源**的檔名
    （`"UI.json"`／`"UI_EN.txt"`）或 `EN_SOURCE_SCRIPT`。做成 out-param 而非改回傳
    型別，是為了讓既有呼叫端零改動——而勝出優先序只能在這裡決定，另寫一份判定就會
    與本函式分岔（`AGENTS.md`「不要另寫第二套」）。
    """
    out: dict[tuple[str, str], str] = {}
    # **dn 值一律走 `tracker.winning_dn_text`**：勝出 rid 由 state 決定（同 owner 內
    # common 先、版本夾後覆寫），勝出 rid 缺值即整鍵不入——直接迭代 mirror rows 會在
    # 「版本夾那筆缺值」時回退用 common 的舊英文（backfill 中斷殘跡可達），拿低優先序
    # 的過期值當翻譯來源，census 也用它比 owner 衝突＝與引擎執行期相反。
    dn_val = tracker.winning_dn_text(recs, mirror, eff, is_eff=lambda r, e: branch_ok(r, e))
    for owner, keys in dn_gap.items():
        for k in keys:
            if (owner, k) in dn_val:
                out[(owner, f"ItemName|{k}")] = dn_val[(owner, k)]
                if src is not None:
                    src[(owner, f"ItemName|{k}")] = EN_SOURCE_SCRIPT
    en_rids = [r for r in recs if r.startswith("translate_en|") and branch_ok(r, eff)]
    # **空值的語意由 `tryFillMapFromFile():362` 的 put 條件決定**：
    # `if (!map.containsKey(k) || !isNullOrEmpty(v))`，且 `isNullOrEmpty` 是
    # `s == null || s.isEmpty()`（`StringUtils.java:11`）——**只認長度零，純空白 `"  "` 是
    # 非空值、照常 put／覆寫**。三種形狀，不可混為一談：
    #   * 首次就是 `""` → put（該鍵存在、值為空）。`getItemNameFromFullType():601` 只對
    #     `null` 才 fallback 到 script DisplayName，空字串不是 null，故 **script 被抑制、
    #     顯示空白** → 該鍵不是缺口，且要把同鍵的 script 值移除。
    #   * 已有非空值後才遇到 `""`（common 非空、版本夾留空）→ 引擎**不覆寫**，執行期仍是
    #     那個非空值 → 保留，否則真缺口會從 census／`_gap` 消失。
    #   * 值是**純空白**（`"  "`）→ 不是 isEmpty，引擎**一律 put／覆寫**——不論先後，
    #     執行期都顯示空白 → 不是缺口，移除同鍵值。誤用 `.strip()` 判空會把這支走成
    #     「不覆寫」，census 留著 common 的非空值＝與引擎相反的結論。
    seen_en: set[tuple[str, str]] = set()
    for rid in sorted(en_rids, key=lambda r: tracker._branch_tag(r) != "common"):
        relpath, _, key = rid.partition("|")[2].partition("|")
        if key in vanilla:
            continue
        base = os.path.basename(relpath)
        tgt = target_file(base.rsplit(".", 1)[0], key)
        if not tgt:
            continue
        val = mirror.get(rid)
        ok = (owner_of(rid), f"{tgt}|{key}")
        if rid not in mirror:
            # **鏡像缺該筆值 ≠ 上游把它定義成空**（引擎的 put 語意只適用後者），但也
            # **不能保留先前寫入的低優先值**：迭代順序 common 先、版本夾後，走到這裡的
            # 缺值 rid 若是版本夾那筆，它才是 runtime 勝出者——執行期值未知，回退用
            # common 的舊英文＝拿過期值當翻譯來源。整鍵撤銷，交給呼叫端的 `en_missing`
            # 通報（mirror 盲區）。不標 seen：後續若另有同鍵 rid（不同檔）仍可重建。
            out.pop(ok, None)
            if src is not None:
                src.pop(ok, None)
            continue
        if not isinstance(val, str) or val == "":
            if ok not in seen_en:
                out.pop(ok, None)
                if src is not None:
                    src.pop(ok, None)
                seen_en.add(ok)
            continue
        if not val.strip():
            out.pop(ok, None)   # 純空白：引擎一律覆寫，執行期顯示空白＝不是缺口
            if src is not None:
                src.pop(ok, None)
            seen_en.add(ok)
            continue
        out[ok] = val
        if src is not None:
            # **只在同等級才沿分支優先序覆寫**（見 `_src_rank`）：`out` 的值必須照引擎
            # 的 common→版本夾覆寫，但 `src` 是「抑制後 runtime 顯示什麼」，死檔不得
            # 蓋掉同鍵的可載入 json。
            prev = src.get(ok)
            if prev is None or _src_rank(base) >= _src_rank(prev):
                src[ok] = base
        seen_en.add(ok)
    return out


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("wids", nargs="*")
    ap.add_argument("--out", required=True)
    ap.add_argument("--check-decisions", action="store_true",
                    help="只驗全庫 owner conflict decision／unship registry，不產生翻譯待辦")
    ap.add_argument("--owner-report", action="store_true",
                    help="由裁決台帳＋census 渲染 OWNER_CONFLICTS.md（隱含全庫模式）")
    ap.add_argument("--owner-report-check", action="store_true",
                    help="只驗 OWNER_CONFLICTS.md 是否與來源同步，不寫檔（不同步即退出 1）")
    args = ap.parse_args()
    # `--owner-report*` 需要完整 census（owner 清單與各自上游英文只在那裡），與
    # `--check-decisions` 同一個資料範圍，故隱含它——否則只給 report 旗標會走進
    # 「需要 wid」的分支而 error out。
    want_report = args.owner_report or args.owner_report_check
    if want_report:
        args.check_decisions = True
    if not args.wids and not args.check_decisions:
        ap.error("至少給一個 wid；若只驗裁決台帳，使用 --check-decisions")

    from build_mod import fold_glyphs as fold  # 裁決錨點記真相值、dist 是代換後的出貨值
    shipped_ch = {f"{p[:-5]}|{k}": v
                  for p in os.listdir(DIST_CH) if p.endswith(".json")
                  for k, v in _jload(DIST_CH / p).items()}
    shipped = set(shipped_ch)
    # **CN 側也要錨定**：本包是雙語出貨，人工裁決的產物包含兩邊；只驗 CH 的話 CN 被改成
    # 偏向某個 owner 時，decision 仍會靜默放行。**目錄缺席即炸**（同本函式其他基準檔的
    # fail-closed 慣例）：靜默退化成空 dict 會讓 `shipped_cn.get(fk)` 恆為 None，與台帳
    # 缺 `cn` 欄的 None 相等——正確登記的條目反被判漂移，錯的反而放行。
    dist_cn = DIST_CH.parent / "CN"
    shipped_cn = {f"{p[:-5]}|{k}": v
                  for p in os.listdir(dist_cn) if p.endswith(".json")
                  for k, v in _jload(dist_cn / p).items()}
    # 物品名的出貨集**不做正規化**：引擎以裸 `Module.Item` 查 ItemName map，B41 前綴形
    # 是死鍵（見 tracker._is_runtime_item_key）。缺檔即炸——fail-closed。
    shipped_items = {k for k in _jload(DIST_CH / "ItemName.json")
                     if tracker._is_runtime_item_key(k)}
    vjson = _jload(ROOT / "sources/vanilla_keys.json")
    vraw = set(vjson["keys"])
    vanilla = vraw | {k.split("_", 1)[1] for k in vraw if "_" in k}
    # 物品名只查 ItemName map，用檔域基準；扁平聯集會把其他檔的同名鍵也當本體鍵。
    # 下標存取＝欄位缺失即炸，同 repo 對這份基準的 fail-closed 慣例（verify_dist
    # `_load_vanilla_basis`／lint_ch／build_mod 皆然）：靜默退化成空集合會讓本體鍵
    # 被當成缺口送進補譯管線，違反「不得覆寫本體」鐵律的第一道防線。
    vanilla_items = set(vjson["scoped_keys"]["ItemName.json"])
    state = tracker.load_corpus_hashes(ROOT / "tracker-state" / "en_corpus_hashes",
                                       missing_ok=False)["mods"]

    unchecked: list[str] = []                 # 整個 wid 沒被檢查（≠ 零缺口）
    try:
        tracker.check_hash_only({"mods": state}, tracker.hash_only_required(ROOT / "sources/mods"))
    except tracker.HashOnlyPolicyError as exc:
        Path(args.out).unlink(missing_ok=True)  # 舊 artifact 不得留著被誤用
        sys.exit(f"❌ {exc}")
    # 只存雜湊的模組：census 一律用指紋代號（本機與 CI 的簽名才會相同），送譯的英文只取本機
    # `tracker.py fetch-en` 抓的那份。沒有或和基準不符就不當本批處理，不拿代號去送譯。
    private_dir = ROOT / ".omc/tmp/en_private"
    private: dict[str, dict[str, str]] = {}
    hidden: set[str] = set()
    for wid in args.wids:
        entry = state.get(wid)
        if not isinstance(entry, dict) or not entry.get(tracker.HASH_ONLY):
            continue
        hidden.add(wid)
        try:
            texts = _jload(private_dir / wid / "en.json")
        except (OSError, ValueError):
            texts = None
        if (tracker.hash_only_state_problem(entry) is None
                and tracker.texts_match(entry["records"], texts)):
            private[wid] = texts
        else:
            unchecked.append(f"{wid}：只存雜湊，而本機沒有和基準相符的英文（先跑 tracker.py fetch-en）")
    if hidden:
        if not Path(args.out).resolve().is_relative_to(private_dir.resolve()):
            ap.error(f"{'、'.join(sorted(hidden))} 的英文不得散布，--out 必須放在 {private_dir} 底下")
        try:
            tracker._git_text("check-ignore", "-q", str(Path(args.out).resolve()))
        except tracker.HashOnlyPolicyError:
            ap.error(f"{args.out} 沒有被 git 忽略（或已受版控），不寫入英文")
    args.wids = [w for w in args.wids if w not in hidden or w in private]
    undecidable: dict[str, dict] = {}         # wid → 部分鍵不可判定的成因
    idonly_total = 0
    # 「檔|鍵」→ {owner → en}。**census 掃全庫、不扣 shipped**：只比本批 wid 會讓
    # 「先 apply A、日後才處理 B」的衝突永久消失（B 的鍵已 shipped 而被過濾掉）；而
    # 「已出貨」只證明當時有譯文，不證明對**後來才進 tracker 的 owner** 裁決過。
    census: dict[str, dict[str, str]] = collections.defaultdict(dict)
    # 平行於 census 的「勝出來源檔名」索引，形狀 `{檔|鍵: {owner: 檔名｜"script"}}`。
    # **刻意不併進 census**：`census_signature()` 對 census 的值做 hash，混進來源就會讓
    # 全部既有裁決的 signature 一次失效、382 條台帳全部要重簽。
    en_src: dict[str, dict[str, str]] = collections.defaultdict(dict)
    # 只在 `--check-decisions` 建（條件譯文驗證與 `owner_conflicts.tsv` 用），形狀同 census。
    census_v: dict[str, dict[str, str]] = collections.defaultdict(dict)
    blind_v: set[str] = set()                 # census_v 的盲區身分（鏡像缺值／格式壞損）
    batch_owners: set[str] = set()            # 本批 wid 底下的 owner（決定 blocking 範圍）
    gap: dict[str, tuple[str, str]] = {}      # "<file>|<key>" -> (en, wid)

    # prep 仍需讀 schema 9 歷史 state，故用 current＋legacy 聯集；schema 10 起的
    # `backfill_done` 另用 CURRENT_EXTRACTOR_KINDS，刻意不共用。
    KNOWN_KINDS = tracker.EXTRACTOR_KINDS

    def rid_ids(rids) -> set[str] | None:
        """rid 集 → 可能的出貨落點身分集（「檔|鍵」）；**壞損 rid 回 `None`**。

        身分無法還原時不能推論「無交集」：缺 key 段的 `script_item_dn|.../items.txt`
        會被寬鬆 partition 解析成 `ItemName|`（空鍵），與任何本批鍵都不相交＝靜默放行。
        回 `None` 讓呼叫端直接 fail-closed（`_unchecked`），不做交集。
        """
        out: set[str] = set()
        for rid in rids:
            kind, s1, rest = rid.partition("|")
            relpath, s2, key = rest.partition("|")
            if kind not in KNOWN_KINDS or not s1 or not s2 or not relpath:
                return None
            # 空 key 的豁免只給 `lua_gettext`（唯一已證實的合法空 key，且不參與身分推導）
            if not key:
                if kind != "lua_gettext":
                    return None
                continue
            if kind == "script_item_dn":
                out.add(f"ItemName|{key}")
            elif kind == "translate_en":
                tgt = target_file(os.path.basename(relpath).rsplit(".", 1)[0], key)
                if tgt:
                    out.add(f"{tgt}|{key}")
        return out

    def load_wid(wid: str):
        """回 (recs, mirror, eff)；不可用時回 None（呼叫端決定是否記 `_unchecked`）。"""
        # **state 條目本身也要先驗**：`state[wid]` 若是 list／字串／None，`.get()` 直接拋
        # AttributeError 逃出 `main()`＝artifact 不被重寫、舊的成功檔留在原地被誤用。
        if not isinstance(state[wid], dict):
            return None, f"tracker state 條目形狀壞損（{type(state[wid]).__name__}）"
        recs = state[wid].get("records")
        if not isinstance(recs, dict):
            return None, f"tracker state 的 records 形狀壞損（{type(recs).__name__}）"
        # **rid 三段形狀也要驗**：容器是 dict 不代表 rid 合法。壞損 rid（未知 kind、缺
        # 分隔符、空 relpath/key）會被下游一路寬鬆的 `partition()` 吃掉——解析成空鍵或
        # 錯的落點檔，既不進 census 也無從與本批交集＝靜默放行。**驗法用兩次 partition、
        # 不限總段數**：key 本身可含 `|`（producer 直接拼接，consumer 一貫只切前兩刀）。
        for rid in recs:
            kind, s1, rest = rid.partition("|")
            relpath, s2, key = rest.partition("|")
            if kind not in KNOWN_KINDS or not s1 or not s2 or not relpath:
                return None, f"records 含壞損 rid（{rid[:60]!r}）"
            # **空 key 的豁免只給 `lua_gettext`**：它是唯一已證實合法的空 key——上游真的
            # 寫了 `getText("")`，抽取器忠實記錄（實測 3 筆／2 個 mod）。其餘 kind 的
            # producer 都不產生空 key，而它們**並非惰性**：空 `script_item` 會進
            # `owners_item`（schema 盲區計數）、空 `lua_literal` 進 coverage 計數、空
            # `script_craftRecipe` 進 verify_dist [16] 的上游實據。放行就是讓壞損 state
            # 污染那些判定。
            if not key and kind != "lua_gettext":
                return None, f"records 含壞損 rid（{rid[:60]!r}）"
        eff = tracker.resolve_effective_branches(recs)
        mp = ROOT / "sources/en" / f"{wid}.json"
        has_text = any(r.partition("|")[0] in tracker.TEXT_BEARING_KINDS for r in recs)
        if state[wid].get(tracker.HASH_ONLY):
            if why := tracker.hash_only_state_problem(state[wid]):
                return None, why
            if mp.is_file():
                return None, "只存雜湊的模組不得有 sources/en 鏡像"
            return (recs, tracker.hash_only_mirror(state[wid]), eff), None
        if not mp.is_file():
            # 「無鏡像」是**合法狀態**：無 text-bearing record 時 backfill 會刪掉鏡像檔。
            # 一律早退會把「schema 3、只有 `script_item`」的 mod（實測 3633899582，6 筆）
            # 從 `_item_dn_stats` 的 schema 盲區裡整個抹掉——它本該被列出來。
            if has_text:
                return None, "state 有文本 record 卻無 sources/en 鏡像"
            return (recs, {}, eff), None
        # **parse 失敗必須轉成 `(None, why)`，不能讓例外逃出去**：`main()` 拋例外時
        # artifact 根本不會被重寫，於是**舊的成功檔留在原地**——下游 `apply_wf_result`
        # 讀到 `{"strings":[],"_gap":{},"_unchecked":[],"_owner_conflicts":{}}` 會判「機械
        # 檢查全過」rc=0，整個 fail-closed contract 被繞過（本檔的設計前提正是「失敗也要
        # 寫出 artifact」）。
        try:
            mirror = _jload(mp)
        except (ValueError, OSError) as exc:
            return None, f"sources/en 鏡像無法解析（{type(exc).__name__}）"
        if not isinstance(mirror, dict):
            return None, f"sources/en 鏡像頂層形狀壞損（{type(mirror).__name__}）"
        bad = tracker.mirror_incoherent_rids(recs, mirror)
        if bad:
            # 鏡像領先 → 宇宙（取自 state）少鍵＝缺口低報；值 hash 不符 → 拿過期英文當
            # 翻譯來源。兩者都是 #221 的失效模式，不可套用。
            return None, f"{len(bad)} 筆 record 的鏡像與 state 不一致（backfill 中斷殘跡）"
        return (recs, mirror, eff), None

    # **本批 wid 缺 tracker 基準要先檢出**：下面的主迴圈跑的是**全庫** state（census 需要
    # 完整 owner universe），不在 state 裡的 wid 根本不會進迴圈，於是靜默變成「零缺口」。
    for wid in args.wids:
        if wid not in state:
            unchecked.append(f"{wid}：無 tracker 基準（先跑 backfill-en）")
    # load 失敗的 wid：**不能只是 continue**。census 少了它的 owner，若它剛好也定義了本批
    # 的某個鍵，blocking conflict 就變成假陰性。值取不到，但**身分（檔|鍵）從 rid 就算得
    # 出來**，故先收下來，等本批缺口算完再取交集。
    skipped: list[tuple[str, str, set[str]]] = []   # (wid, 原因, 該 wid 的落點身分集)
    # script 引用鍵（tracker `script_key`）→ {引用它、本 wid 卻沒有效定義的 wid: 候選 EN}；全庫收，
    # 本批 wid 的鍵才處理（候選要看所有引用者）。
    sk_refs: dict[str, dict[str, list[str]]] = collections.defaultdict(dict)
    for wid in sorted(state):
        loaded, why = load_wid(wid)
        if loaded is None:
            if wid in args.wids:
                unchecked.append(f"{wid}：{why}（重抽該 mod）")
                continue
            r = state[wid].get("records") if isinstance(state[wid], dict) else None
            if not isinstance(r, dict):
                # 連身分都取不出來＝無法判斷它有沒有參與本批的鍵，一律 fail-closed。
                unchecked.append(f"{wid}：{why}——連落點身分都取不出，無法排除它與本批衝突")
                continue
            # **身分集必須含鏡像側的 rid**：「鏡像領先 state」正是 load 失敗的一種成因，
            # 領先的那批 rid 只存在於鏡像——若其中就有與本批共鍵的新 owner，只掃 state
            # 會漏掉它，交集為空＝靜默放行（假陰性）。鏡像檔還在，讀它的 key 不需要值
            # 可信。頂層不是 dict 就只能靠 state。
            ids = rid_ids(r)
            mp = ROOT / "sources/en" / f"{wid}.json"
            if ids is not None and mp.is_file():
                try:
                    mdata = _jload(mp)
                except (ValueError, OSError):
                    # 捕捉集要與 `load_wid` 一致：`is_file()` 後檔案被鎖／權限變更會拋
                    # OSError，只捉 ValueError 就讓例外逃出 `main()`、抵銷這道防線。
                    mdata = None
                # 鏡像檔**存在但壞損**（parse 失敗／頂層非 dict）＝鏡像側身分不可還原，
                # 不能當成「沒有額外 identity」——mirror-only 的共鍵可能就藏在裡面。
                m_ids = rid_ids(mdata) if isinstance(mdata, dict) else None
                ids = None if m_ids is None else ids | m_ids
            if ids is None:
                # 壞損 rid＝身分不可還原，不能推論「無交集」，直接 fail-closed。
                unchecked.append(f"{wid}：{why}——rid 壞損、身分不可還原，"
                                 "無法排除它與本批衝突（重抽該 mod）")
                continue
            skipped.append((wid, why, ids))
            continue
        recs, mirror, eff = loaded
        for key, cands in tracker.script_key_gaps(
                recs, private.get(wid, mirror), eff, is_eff=lambda r, e: branch_ok(r, e)).items():
            sk_refs[key][wid] = cands
        # 物品名走 getItemNameFromFullType()：落點固定 ItemName、鍵為完整 fullType。
        # 判定一律委給 tracker._item_dn_stats——把 schema<9／`?.`／鏡像缺值／id-only 的
        # 判定在這裡重寫一次，兩支腳本遲早分岔。**宇宙取自 state records，值才取自鏡像**：
        # `dn_keys` 若也從鏡像建，鏡像少一個 rid 時該鍵會同時從宇宙消失，`missing` 永遠是
        # 空集合＝盲區偵測整條失效（#221 的病：報表報 0，玩家看到英文）。
        #
        # **必須逐 owner 各算一次**：跨 owner 把 fullType 合併只算一次，A 的值等於 item id
        # 而 B 有真英文時（或 A 缺鏡像、B 有值），收斂順序會讓 B 的真缺口被整體扣掉，或
        # 把 A 的「沒有英文」誤列成 conflict。owner 才是引擎的載入單位。
        owners_dn: dict[str, set[str]] = collections.defaultdict(set)
        owners_item: dict[str, set[str]] = collections.defaultdict(set)
        owners_txt: dict[str, dict[str, str]] = collections.defaultdict(dict)
        for rid in recs:
            if not branch_ok(rid, eff):
                continue
            if rid.startswith("script_item_dn|"):
                owners_dn[owner_of(rid)].add(rid.rpartition("|")[2])
            elif rid.startswith("script_item|"):
                owners_item[owner_of(rid)].add(rid.rpartition("|")[2])
        # **值一律走 `tracker.winning_dn_text`**（勝出 rid 由 state 決定、缺值不回退
        # common 舊值——理由見 `converge_owner`），不直接迭代 mirror rows。
        for (o, k), v in tracker.winning_dn_text(
                recs, mirror, eff, is_eff=lambda r, e: branch_ok(r, e)).items():
            owners_txt[o][k] = v
        schema = state[wid].get("extractor_schema")
        stats = {o: tracker._item_dn_stats(schema, owners_dn.get(o, set()),
                                           owners_txt.get(o, {}), shipped_items,
                                           vanilla_items, len(owners_item.get(o, set())))
                 for o in set(owners_dn) | set(owners_item)}
        # **census 需要自己的一套 stats**：它不扣 shipped（見上），但 id-only／malformed／
        # 鏡像缺值一樣要扣——那些 owner「沒有真英文」或值是壞的，塞進 census 就會製造
        # 假 conflict。故同一份輸入跑兩次，只差 `shipped_items`；vanilla 兩邊都扣（那是
        # 「不得覆寫本體」鐵律，不是裁決）。
        census_stats = {o: tracker._item_dn_stats(schema, owners_dn.get(o, set()),
                                                  owners_txt.get(o, {}), set(),
                                                  vanilla_items,
                                                  len(owners_item.get(o, set())))
                        for o in stats}
        census_dn = {o: st_c["gap"] for o, st_c in census_stats.items()}
        cen_src: dict[tuple[str, str], str] = {}
        cen = converge_owner(recs, mirror, eff, vanilla=vanilla, dn_gap=census_dn,
                             src=cen_src)
        for (owner, fk), en in cen.items():
            census[fk][f"{wid}/{owner}"] = en
            en_src[fk][f"{wid}/{owner}"] = cen_src[(owner, fk)]
        if args.check_decisions:
            # **vanilla-inclusive census `census_v`**（條件譯文的 owner universe）：同一套
            # 收斂，只是不扣本體鍵——本體同名鍵的 MOD 英文也要能逐 owner 套用。既有 census
            # 與裁決一字不動（它的 signature 錨著 382 條台帳）。
            stats_v = {o: tracker._item_dn_stats(schema, owners_dn.get(o, set()),
                                                 owners_txt.get(o, {}), set(), set(),
                                                 len(owners_item.get(o, set())))
                       for o in stats}
            for (owner, fk), en in converge_owner(
                    recs, mirror, eff, vanilla=set(),
                    dn_gap={o: st_v["gap"] for o, st_v in stats_v.items()}).items():
                census_v[fk][f"{wid}/{owner}"] = en
            # 盲區同 census 的 `blind_ids`，但不扣本體鍵（條件譯文涵蓋它們）。
            blind_v |= {f"ItemName|{k}" for st_v in stats_v.values()
                        for k in st_v["blind_keys"]} | {
                f"{tgt}|{key}"
                for rid in recs if rid.startswith("translate_en|") and branch_ok(rid, eff)
                and rid not in mirror
                for relpath, key in [rid.partition("|")[2].partition("|")[::2]]
                for tgt in [target_file(os.path.basename(relpath).rsplit(".", 1)[0], key)]
                if tgt}
        if wid not in args.wids:
            # **非本批 wid 的 census 盲區也要 fail-closed**：`load_wid` 成功不代表這個 wid
            # 的每個 owner 都進了 census——落入 `mirror` 缺值／`malformed` 桶的鍵不進
            # census，而 `mirror_incoherent_rids` 依設計不驗「state 有而鏡像沒有」，那些
            # 缺值不會在別處被攔下。若它與本批同鍵，衝突判定就是假陰性。
            # **盲區明細必須取 `_item_dn_stats` 的 `blind_keys` 桶，不可用「不在 census 的
            # 都算」反推**：id-only 與上游留白也不在 census，那是合法扣除——誤列會讓完全
            # 正常的批次被卡死（實測 `Base.M249`：本批 translate_en "FN M249"、非本批
            # script id-only "M249"，後者不是衝突 owner，「重抽」也是 no-op）。
            blind_ids = {f"ItemName|{k}"
                         for st_c in census_stats.values() for k in st_c["blind_keys"]} | {
                f"{tgt}|{key}"
                for rid in recs if rid.startswith("translate_en|") and branch_ok(rid, eff)
                and rid not in mirror   # 鏡像缺值＝取不到 EN；留白（在鏡像但空值）是合法扣除
                for relpath, key in [rid.partition("|")[2].partition("|")[::2]]
                for tgt in [target_file(os.path.basename(relpath).rsplit(".", 1)[0], key)]
                if tgt and key not in vanilla}
            if blind_ids:
                skipped.append((wid, "部分 owner 的鍵未進 census"
                                     "（鏡像缺值／上游格式壞損）", blind_ids))
            continue
        batch_owners |= {f"{wid}/{o}" for o in stats} | {
            f"{wid}/{owner_of(r)}" for r in recs
            if r.startswith("translate_en|") and branch_ok(r, eff)}
        for o, st in stats.items():
            idonly_total += st["idonly"]
            if st["why"]:
                prev = undecidable.get(wid, {})
                undecidable[wid] = {
                    "why": "；".join(filter(None, [prev.get("why"), f"[{o}] {st['why']}"])),
                    "kinds": sorted(set(prev.get("kinds", [])) | st["kinds"]),
                }
        if (not (isinstance(schema, int) and schema >= tracker.SCRIPT_KEY_SCHEMA)
                and (owners_dn or owners_item)):
            prev = undecidable.get(wid, {})
            undecidable[wid] = {
                "why": "；".join(filter(None, [
                    prev.get("why"), f"extractor_schema {schema} < {tracker.SCRIPT_KEY_SCHEMA}："
                                     "script 引用鍵（script_key）未抽，重抽即消除"])),
                "kinds": sorted(set(prev.get("kinds", [])) | {"schema"}),
            }
        # 本批缺口＝逐 owner 的有效 gap 收斂後扣 shipped（已出貨的鍵不用再翻）
        local = converge_owner(recs, private.get(wid, mirror), eff, vanilla=vanilla,
                               dn_gap={o: st["gap"] for o, st in stats.items()})
        # 與 `_undecidable` 其餘計數同口徑：先扣無落點檔與 vanilla（兩者只需 rid 本身即可
        # 判定，缺鏡像值不妨礙過濾），否則數字系統性偏大、kinds 可能只因 vanilla 鍵就掛上
        # `mirror`——這份報表存在的理由就是別失真（#221 的病）。
        en_missing = sum(
            1 for r in recs
            if r.startswith("translate_en|") and branch_ok(r, eff) and r not in mirror
            for relpath, key in [r.partition("|")[2].partition("|")[::2]]
            if key not in vanilla
            and target_file(os.path.basename(relpath).rsplit(".", 1)[0], key))
        # 與 `_undecidable` 其餘計數同口徑：先扣無落點檔與 vanilla，否則數字系統性偏大。
        # **`""` 與純空白要分開計**：兩者的引擎語意相反（前者「已有值則不覆寫」、後者一律
        # put／覆寫）。實測 `sources/en/3403870858.json` 同時有 16 個 `""` 與 4 個純空白。
        # **這裡計的是 raw rows、不是勝出者**：純空白若被後載入的非空值蓋掉（`common="  "`
        # ＋版本夾 `"Real Name"`），最終值非空、該鍵仍是缺口。文案必須說「若它是勝出者」，
        # 不能寫成「一定不是缺口」。
        def _blank_kind(v) -> str | None:
            if not isinstance(v, str):
                return "bad"
            return "empty" if v == "" else ("ws" if not v.strip() else None)

        blanks = collections.Counter(
            _blank_kind(v) for r, v in mirror.items()
            if r.startswith("translate_en|") and branch_ok(r, eff)
            and _blank_kind(v) is not None
            for relpath, key in [r.partition("|")[2].partition("|")[::2]]
            if key not in vanilla
            and target_file(os.path.basename(relpath).rsplit(".", 1)[0], key))
        en_blank = sum(blanks.values())
        if en_missing or en_blank:
            reasons = ([f"{en_missing} 筆 translate_en 鏡像缺值"] if en_missing else []) + \
                      ([f"{blanks['empty']} 筆 translate_en 空字串（首次即空＝抑制 script；"
                        f"同鍵已有非空值則引擎不覆寫、不影響缺口）"] if blanks["empty"] else []) + \
                      ([f"{blanks['ws']} 筆 translate_en 純空白（引擎一律 put／覆寫；**若它是該鍵的"
                        f"勝出者**執行期就顯示空白＝不是缺口，被後載入的非空值蓋掉則不影響）"]
                       if blanks["ws"] else []) + \
                      ([f"{blanks['bad']} 筆 translate_en 鏡像值非字串"] if blanks["bad"] else [])
            prev = undecidable.get(wid, {})
            undecidable[wid] = {
                "why": "；".join(filter(None, [prev.get("why"), *reasons])),
                "kinds": sorted(set(prev.get("kinds", []))
                                | ({"mirror"} if en_missing else set())
                                | ({"upstream_blank"} if en_blank else set())),
            }
        # `local` 已扣過 shipped（它走本批 stats），故 `batch_keys` 不從這裡累加——見下方
        # 由 census 反推的版本。
        for (owner, fk), en in local.items():
            # B41 `ItemName_<fullType>` 鍵 B42 不讀（只查裸 fullType），補了只是死鍵、
            # 還會被 verify [15] 擋下；真物品名由 script_item_dn 口徑的裸鍵負責。
            # 只在出缺口時跳過——census 仍需這些前綴孿生鍵做 unship 雙抑制判定。
            if fk in shipped or fk.startswith("ItemName|ItemName_"):
                continue
            gap.setdefault(fk, (en, wid))

    # 只存雜湊的 owner：和同鍵某個公開 owner 逐字相同時，改記那句已公開的英文，異同才比得出來；
    # 其餘維持代號（和誰都算不同，偏嚴）。公開 owner 的值、分組與簽名都不動。
    for cen_any in (census, census_v):
        for owners in cen_any.values():
            if any(map(tracker.is_hash_token, owners.values())):
                public = {tracker.as_hash_token(v): v for v in owners.values()
                          if not tracker.is_hash_token(v)}
                owners.update({o: public.get(v, v) for o, v in owners.items()})

    # `ItemName` 等落點都是**全域字串表**、後載入者覆寫，同一鍵被多個 owner 定義成不同
    # 英文時，譯文必須對每個 owner 都成立（AGENTS.md 多 owner 共用鍵原則）。
    # **blocking 的判準是「衝突是否涉及本批 owner」，不是「有沒有出貨過」**：已出貨 A、
    # 這次處理新 B 時，正是 B 的玩家會拿到照 A 的英文翻的譯文。
    # 人工裁決台帳：signature 相符**且該鍵已出貨**才放行。缺檔＝空台帳（漸進登記）；
    # 但形狀壞損一律炸——靜默退化成空會讓所有裁決失效，人會以為 gate 壞了而繞過它。
    # 台帳是**人工逐條手編**的真相檔，壞損機率遠高於原子寫出的鏡像。故壞損時**不 raise**
    # ——那會讓 artifact 不被重寫、上一輪的成功檔留在原地，接著被 `apply_wf_result` 判「機械
    # 檢查全過」rc=0（本檔的設計前提是「失敗也要寫出 artifact」）。改列 `_unchecked`：同樣
    # 達成「不靜默退化成空台帳」，又保住 artifact 必寫的不變量。
    dec_p = ROOT / "sources/owner_conflict_decisions.json"
    decided: dict = {}
    if dec_p.is_file():
        reported = False
        try:
            raw_dec = _jload(dec_p)
        except (ValueError, OSError) as exc:
            raw_dec, reported = None, True
            unchecked.append(f"{dec_p.name} 無法解析（{type(exc).__name__}）"
                             "——裁決台帳不可用，所有 owner 衝突維持 blocking")
        cand = raw_dec.get("entries") if isinstance(raw_dec, dict) else None
        # **任何一種壞損都要 append**：頂層非 dict、缺 `entries`、`entries` 非 dict，三種
        # 都會退成空台帳；漏報就等於靜默把所有裁決作廢卻讓無衝突批次 rc=0。
        if isinstance(cand, dict):
            decided = cand
        elif not reported:
            unchecked.append(f"{dec_p.name} 的 entries 形狀壞損或缺失"
                             "——裁決台帳不可用，所有 owner 衝突維持 blocking")
    # `action: "unship"` 的裁決需與 `unshipped_keys.json` **雙向背書**：台帳與 registry
    # 的 `owner_signature` 共同錨定 owner census；build 另以 `as1_value` 監看抑制前有效
    # CN 值漂移。缺任一邊都維持 blocking。
    unship_p = ROOT / "sources/unshipped_keys.json"
    unship_entries: dict = {}
    if unship_p.is_file():
        try:
            raw_unship = _jload(unship_p)
        except (ValueError, OSError):
            raw_unship = None
        cand_unship = raw_unship.get("entries") if isinstance(raw_unship, dict) else None
        if isinstance(cand_unship, dict):
            unship_entries = cand_unship
        else:
            unchecked.append(f"{unship_p.name} 無法解析或 entries 形狀壞損"
                             "——不出貨裁決不可用，相關 owner 衝突維持 blocking")
    conflicts: dict[str, dict[str, str]] = {}
    conflicts_other: dict[str, dict[str, str]] = {}
    resolved: dict[str, dict[str, str]] = {}
    stale_dec: list[str] = []
    # 需人工重新裁決的訊息（格式 `<落點檔|鍵>：<原因>`），寫進 artifact `_stale_decisions`。
    # 與 census 盲區（owner 載入失敗）分開：排程 tracker 把前者開成 issue、後者才算故障。
    redo: list[str] = []

    # **unship 裁決即使「衝突已消失」也必須重審**：build 本身不讀 owner census，會繼續
    # 抑制；故 check mode 全庫 blocking。一般 prep 只在該 owner 涉及本批時 blocking，
    # 非本批則降為 stale report——否則任一無關 mod 更新都會凍結全庫所有補譯工作。
    skipped_ids = {fk for _, _, ids in skipped for fk in ids}

    def unship_issue(message: str, owners: dict | None, *, blind: bool = False) -> None:
        if not blind:
            redo.append(message)
        if args.check_decisions or (owners and set(owners) & batch_owners):
            unchecked.append(message)
        else:
            stale_dec.append(message)

    for fk, d in decided.items():
        if not isinstance(d, dict) or d.get("action") != "unship":
            continue
        owners = census.get(fk)
        if not owners:
            if fk in skipped_ids:
                unship_issue(f"{fk}：相關 owner 載入失敗，census 不可判定；"
                             "先修基準／鏡像，不得據此退役 unship", owners, blind=True)
            else:
                unship_issue(f"{fk}：unship 裁決鍵已不在 census，應退役／重查", owners)
            continue
        if len({norm_en(v) for v in owners.values()}) < 2:
            unship_issue(f"{fk}：owner 衝突已消失，unship 裁決應退役並恢復出貨", owners)
        signature = census_signature(owners)
        fname, _, key = fk.partition("|")
        bare = unship_entries.get(f"{fname}.json|{key}")
        if not isinstance(bare, dict) or bare.get("owner_signature") != signature:
            unship_issue(f"{fk}：unship 裸鍵 owner_signature 已過時或缺失", owners)
        if fname == "ItemName" and not key.startswith("ItemName_"):
            twin_fk = f"ItemName|ItemName_{key}"
            twin = unship_entries.get(f"ItemName.json|ItemName_{key}")
            if isinstance(twin, dict):
                twin_owners = census.get(twin_fk)
                # 前綴孿生鍵可能只存在 As1 真相層、不在 upstream census；仍需抑制，
                # 不可因 census 缺席要求退役。只有能算出 census 時才驗 owner_signature。
                if twin_owners and twin.get("owner_signature") != census_signature(twin_owners):
                    unship_issue(f"{twin_fk}：unship 前綴孿生鍵 owner_signature 已過時", owners)
    resolved_unship_keys: set[str] = set()
    for fk, owners in census.items():
        # 比對用 `norm_en`（排版級漂移不算衝突，見該函式），**列出的仍是原值**供人核對。
        if len({norm_en(v) for v in owners.values()}) < 2:
            continue
        # **裁決要有可機讀的完成狀態**，否則 census 不扣 shipped 會讓同一組 owner/value 永遠
        # 報衝突、相關 wid 連無關的新缺口都無法 apply（工具實質不可用）。條件缺一即過時：
        #   * signature 相符（owner 增減或上游改值都會讓它不符＝該重新裁決）；
        #   * `reason` 是非空**字串**（`str()` 硬轉會讓 `123`／`["x"]` 混過去）；
        #   * `ch`／`cn` 都是**字串**且等於現行出貨值——**缺欄不是「不驗」**：台帳缺 `cn`
        #     而該鍵又不在 CN dist 時，`None == None` 會把從未裁決過的東西放行；
        #   * 該鍵已出貨——裁決的產物是譯文，沒出貨等於沒裁完，而 `gap.setdefault` 的
        #     first-wins 會把某一個 owner 的語意直接落地。
        # 後兩條是 `action: "translate"` 的出貨錨點；`action: "unship"`（不同實體撞同一鍵、
        # 無中性譯名）改錨 `unshipped_keys.json` 雙向背書＋dist 已抑制，見下方分支。
        # 「沒登記」與「登記成 null」由下方的 `elif fk in decided` 分開（**承重的是那一行**，
        # 不是這裡的取值方式）：null 是壞損條目，要具名報出來而非靜默當成沒登記。
        d = decided[fk] if fk in decided else None
        if isinstance(d, dict):
            why = None
            signature = census_signature(owners)
            action = d.get("action", "translate")
            if d.get("signature") != signature:
                why = "裁決簽名已過時（owner 增減或上游改值）"
            elif not isinstance(d.get("reason"), str) or not d["reason"].strip():
                why = "裁決缺 reason（無從得知當初怎麼裁的）"
            elif action == "unship":
                # ledger key 不含 `.json`；unshipped registry 沿用 `<檔名.json>|<鍵>` schema。
                fname, _, key = fk.partition("|")
                pair = f"{fname}.json|{key}"
                spec = unship_entries.get(pair)
                twin_fk = (f"ItemName|ItemName_{key}"
                           if fname == "ItemName" and not key.startswith("ItemName_") else None)
                # 只有真相層／census 真的存在 B41 前綴孿生鍵才強制雙抑制；不存在時不要逼
                # registry 塞幽靈條目，否則 build 每輪都報「未命中、可退役」假警報。
                twin_exists = bool(twin_fk and twin_fk in census)
                twin_pair = (f"ItemName.json|ItemName_{key}" if twin_exists else None)
                twin_spec = unship_entries.get(twin_pair) if twin_pair else None
                twin_signature = census_signature(census[twin_fk]) if twin_exists else None
                if not isinstance(spec, dict):
                    why = f"裁決為 unship，但 {pair} 未登記於 unshipped_keys.json"
                elif not isinstance(spec.get("as1_value"), str):
                    why = "unshipped_keys 裸鍵缺 as1_value（抑制前有效 CN 錨點）"
                elif spec.get("owner_signature") != signature:
                    why = "unshipped_keys 的 owner_signature 已過時"
                elif twin_exists and not isinstance(twin_spec, dict):
                    why = f"ItemName 不出貨須同步登記舊式前綴鍵 ItemName_{key}"
                elif twin_exists and not isinstance(twin_spec.get("as1_value"), str):
                    why = "ItemName 前綴孿生鍵缺 as1_value（抑制前有效 CN 錨點）"
                elif twin_exists and twin_spec.get("owner_signature") != twin_signature:
                    # 孿生條目錨**自己的** census，不是裸鍵 census。否則孿生 owner／EN 漂移
                    # 偵測不到，且孿生自己成為衝突時無法以自身 signature 完成裁決。
                    why = "ItemName 前綴孿生鍵的 owner_signature 已過時或缺失"
                elif fk in shipped_ch or fk in shipped_cn:
                    why = "裁決為 unship，但裸鍵仍在 CH/CN dist（先跑 build_mod.py build）"
                elif twin_fk and (twin_fk in shipped_ch or twin_fk in shipped_cn):
                    # 前綴舊鍵若留在 dist，裸鍵被抑制後 verify [15] 會判為無裸鍵死鍵。
                    why = "裁決為 unship，但 ItemName 前綴孿生鍵仍在 CH/CN dist"
            elif action == "translate":
                if not isinstance(d.get("ch"), str) or not isinstance(d.get("cn"), str):
                    why = "裁決缺 ch／cn 出貨錨點（兩側都是裁決產物，缺一即不完整）"
                elif fk not in shipped:
                    why = "已登記中性譯名裁決但譯文尚未出貨"
                elif (fold(d["ch"]) != shipped_ch.get(fk)
                      or fold(d["cn"]) != shipped_cn.get(fk)):
                    # 錨點記真相值，出貨值已過字元代換（build_mod.fold_glyphs），比對前先同樣代換
                    why = (f"出貨譯文已漂移（登記 ch={d['ch']!r} cn={d['cn']!r}，"
                           f"現況 ch={shipped_ch.get(fk)!r} cn={shipped_cn.get(fk)!r}）")
            else:
                why = f"未知 action={action!r}（只接受 translate／unship）"
            if why is None:
                resolved[fk] = owners
                if action == "unship":
                    resolved_unship_keys.add(fk)
                    if twin_fk:
                        resolved_unship_keys.add(twin_fk)
                continue
            stale_dec.append(f"{fk}：{why}")
            redo.append(stale_dec[-1])
        elif fk in decided:
            # 條目存在但形狀壞損（含明確的 `null`）：**必須具名**，否則操作者只看到
            # 「owner 衝突」，不知道自己登記的那條被整條忽略，會以為 gate 壞了而繞過它。
            stale_dec.append(f"{fk}：裁決條目形狀壞損（{type(d).__name__}），已忽略")
            redo.append(stale_dec[-1])
        # **裁決驗證是全庫規則，必須在 batch 分流之前跑**：否則 `_owner_conflicts_other`
        # 先 `continue`，台帳永遠不生效，已裁的 66 鍵會永久留在 708 待辦裡。
        # 合格者已在上方 `continue`；未裁決／裁決過時者才依是否涉及本批 owner 分流。
        (conflicts if set(owners) & batch_owners else conflicts_other)[fk] = owners
    # 條件譯文真相檔（`--check-decisions` 才驗，`--owner-report*` 隱含）。缺檔＝空（同裁決
    # 台帳的漸進登記；出貨端 build 另以缺檔即 fail 把關）；壞損列 `_unchecked`、不 raise。
    variant_keys: set[str] = set()
    stale_variants: dict[str, dict] = {}
    if args.check_decisions:
        var_p = owner_variants_path(ROOT)
        var_entries: dict = {}
        if var_p.is_file():
            try:
                raw_var = _jload(var_p)
            except (ValueError, OSError) as exc:
                raw_var = exc
            cand = raw_var.get("entries") if isinstance(raw_var, dict) else None
            if isinstance(cand, dict):
                var_entries = cand
            else:
                unchecked.append(f"{var_p.name} 無法解析或 entries 形狀壞損"
                                 "——條件譯文全部未驗")
        var_bad, var_stale, stale_variants = check_owner_variants(
            var_entries, census_v, vjson["scoped_keys"], blind_v)
        unchecked += var_bad
        stale_dec += var_stale
        redo += var_stale
        variant_keys = {k for k in var_entries if not k.startswith("_")}
    # **`batch_keys` 由 census 反推**：census 不扣 shipped，才涵蓋「本批 owner 的鍵已出貨、
    # 而被跳過的 wid 是新 owner」這個形狀——用扣過 shipped 的 `local`／`gap` 取交集會漏掉。
    batch_keys = {fk for fk, owners in census.items() if set(owners) & batch_owners}
    if args.check_decisions:
        # check mode 沒有 batch_owners；把**所有 decision key**當成必驗 identity，讓下方
        # skipped 交集把相關 owner 的鏡像／state 盲區轉成 non-zero，避免台帳假綠。
        # 條件譯文鍵同理（census_v 少一個 owner＝分組與簽名都不可信）。
        batch_keys |= set(decided) | variant_keys
    # 被跳過的 wid 若與本批身分集有交集，它可能就是另一個 owner——census 少了它，衝突
    # 判定即為假陰性。故列 `_unchecked` 讓退出碼與消費端都攔住。
    for wid, why, ids in skipped:
        hit = ids & batch_keys
        if hit:
            unchecked.append(f"{wid}（非本批）：{why}——它與本批共用 {len(hit)} 個鍵"
                             f"（如 {sorted(hit)[0]}），無法判定是否 owner 衝突；重抽該 mod")

    # 這四類鍵**必須在建 by_en 之前**自 `_gap` 移除：留著就是 first-wins 的譯文，忽略
    # 退出碼時照樣落地；反之若只從 `_gap` 移除卻已進 `strings`，下游會拿到沒有落點的
    # 孤兒字串。已裁決 unship 若殘留，下一步 `apply_wf_result` 會把「無誠實中性譯名」的
    # first-wins 英文重新寫回真相層；已裁決不補譯者殘留則會被送去翻譯。`unshipped_keys.json`
    # 的其他類（原版名稱鍵歸本體翻譯包等）沒有 owner 衝突裁決，dist 已抑制，不扣就每次都列成
    # 缺口（#1065 `IGUI_VehicleNameVanSeats_Mural`）；照登記的檔名與鍵精確比對，不做前綴正規化。
    # registry 的解析、fail-closed 驗證與 `prefixes` 前綴規則共用 `tracker.untranslatable_matcher()`，
    # 避免 consumer 分岔；路徑同其他 registry 走 `ROOT`，否則測試 harness 的臨時 repo 會讀到真 repo 的登記。
    try:
        untr = tracker.untranslatable_matcher(ROOT / "sources/untranslatable_keys.json")
    except (ValueError, OSError) as exc:
        # **producer 失敗也必須重寫 artifact**：例外逃逸發生在下方 json.dump 之前，
        # 舊成功檔會留在 `--out`，`apply_wf_result` 讀到那份安全形狀仍可放行——與
        # load_wid／裁決台帳壞損的既有 fail-closed contract 完全相同。故轉 `_unchecked`、
        # 用空扣除集繼續到 artifact 寫出，最後由統一 rc 判定回 1。
        unchecked.append(f"untranslatable registry 不可用：{type(exc).__name__}: {exc}")
        untr = lambda stem, canon: False  # noqa: E731
    for fk in set(conflicts) | resolved_unship_keys:
        gap.pop(fk, None)
    for fk in list(gap):
        stem, _, key = fk.partition("|")
        if (untr(stem, tracker._canon_key(f"{stem}.json", key))
                or f"{stem}.json|{key}" in unship_entries):
            gap.pop(fk)
    # script 引用鍵：本批 wid 有引用、全庫沒有任何有效定義（census 是全庫、不扣 shipped）、
    # 也沒出貨的鍵。所有引用者的候選英文 norm_en 後恰一個才進 `_gap`；0 個（上游沒英文）或
    # 2 個以上（引用者的英文不同，要人挑）只列 `_script_keys`，不改 rc。
    batch = set(args.wids)
    script_keys: dict[str, dict] = {}
    for key in sorted(k for k, refs in sk_refs.items() if batch & set(refs)):
        tgt = target_file("", key)
        fk = f"{tgt}|{key}"
        if (not tgt or fk in shipped or fk in census or key in vanilla
                or untr(tgt, tracker._canon_key(f"{tgt}.json", key))
                or f"{tgt}.json|{key}" in unship_entries):
            continue
        refs = sk_refs[key]
        cands = [en for w in sorted(refs) for en in refs[w]]
        # 代號和某句真英文是同一句時用真英文；只剩代號就不送譯
        real = {tracker.as_hash_token(en): en for en in cands if not tracker.is_hash_token(en)}
        by_norm = {norm_en(en): en for en in (real.get(c, c) for c in cands)}
        if len(by_norm) == 1 and not tracker.is_hash_token(next(iter(by_norm.values()))):
            gap.setdefault(fk, (next(iter(by_norm.values())), min(batch & set(refs))))
        script_keys[fk] = {"wids": sorted(refs),
                           "en": sorted({en for c in refs.values() for en in c})}
    # 本體翻譯包同鍵：本包排在它之後，同鍵出貨會改到原版名稱（⑦ [4] 擋），要使用者裁決，不送譯者。
    # 路徑在執行期由 ROOT 推導，測試 harness 的臨時 repo 不會讀到真的 LangFor42。讀不到就不扣、
    # 寫 null 明示沒比對（CI 沒有 LangFor42；正確性仍由收尾的 ⑦ [4] 把關）。
    base_keys: dict[str, dict] | None = {}
    base_why = None
    if gap:
        try:
            base_pairs = base_gate.base_pack_pairs(ROOT.parent / base_gate.BASE_PACK_REL)
            shared_allow = base_gate.load_shared_allow(ROOT / "sources/langfor42_shared_keys.json")
        except (OSError, ValueError) as exc:
            base_keys, base_why = None, f"{type(exc).__name__}: {exc}"
        else:
            for fk in list(gap):
                stem, _, key = fk.partition("|")
                pair = f"{stem}.json|{key}"
                if pair in base_pairs and pair not in shared_allow:
                    en, wid = gap.pop(fk)
                    base_keys[fk] = {"en": en, "wid": wid}
    by_en: dict[str, list[str]] = collections.defaultdict(list)
    wid_of: dict[str, set[str]] = collections.defaultdict(set)
    for fk, (en, wid) in gap.items():
        by_en[en].append(fk)
        wid_of[en].add(wid)
    rows = [{"en": en,
             "keys": len(fks),
             "files": sorted({f.split("|")[0] for f in fks}),
             "key_samples": sorted(f.split("|", 1)[1] for f in fks)[:4],
             "wid": sorted(wid_of[en])}
            for en, fks in by_en.items()]
    rows.sort(key=lambda r: (r["wid"][0], r["key_samples"][0]))

    out = Path(args.out)
    out.parent.mkdir(parents=True, exist_ok=True)
    with open(out, "w", encoding="utf-8") as f:
        json.dump({**({"_hash_only": sorted(hidden)} if hidden else {}),
                   "strings": rows, "_gap": {k: v[0] for k, v in gap.items()},
                   "_langfor42_keys": base_keys,
                   "_unchecked": unchecked, "_undecidable": undecidable,
                   # script 引用鍵缺口（含已進 `_gap` 者，`in_gap` 標示；沒進的要人補英文或挑一個）
                   "_script_keys": {fk: {**v, "in_gap": fk in gap}
                                    for fk, v in script_keys.items()},
                   "_stale_decisions": redo,
                   # 條件譯文過時／分組不符者的重新分組建議（新簽名＋分組，譯文欄留給維護者重譯）
                   "_stale_variants": stale_variants,
                   # 三個衝突欄位都帶 `has_json_en`／`en_source` 加註（見 `annotate`）：
                   # 裁決 translate vs unship 全靠它，先前得逐一人工翻 `sources/en/<wid>.json`
                   # 的 rid 路徑，是最容易判錯的環節（#245 項目 1）。
                   "_owner_conflicts": {fk: annotate(o, en_src.get(fk, {}))
                                        for fk, o in conflicts.items()},
                   # 不涉及本批 owner 的歷史衝突：report-only，但**必須寫進 artifact**，
                   # 否則它們只存在於某次 stdout，下一個人無從知道有這批待辦。
                   "_owner_conflicts_other": {fk: annotate(o, en_src.get(fk, {}))
                                              for fk, o in conflicts_other.items()},
                   # 已由 `sources/owner_conflict_decisions.json` 背書者：report-only，
                   # 但寫進 artifact 讓「放行了哪些」可稽核。
                   "_owner_conflicts_resolved": {fk: annotate(o, en_src.get(fk, {}))
                                                 for fk, o in resolved.items()}},
                  f, ensure_ascii=False, indent=1)
    print(f"{len(gap)} 鍵 → {len(rows)} 條相異字串"
          f"（重複率 {(1 - len(rows) / max(len(gap), 1)) * 100:.1f}%）→ {out}")
    print("  落點:", dict(collections.Counter(k.split("|")[0] for k in gap).most_common(8)))
    if base_keys:
        print(f"  ⚠️ {len(base_keys)} 個缺口和本體翻譯包 LangFor42 同鍵，已移出缺口、不送譯者"
              "（要使用者裁決：原版會顯示就登記 sources/unshipped_keys.json 第三類，"
              "不會顯示就登記 sources/langfor42_shared_keys.json 後重跑）：")
        for fk, v in list(base_keys.items())[:20]:
            print(f"    {fk}  {'（英文見 artifact）' if hidden else repr(v['en'][:60])}  ({v['wid']})")
        if len(base_keys) > 20:
            print(f"    ...（還有 {len(base_keys) - 20} 個）")
    elif base_keys is None:
        print(f"  ⚠️ 未比對本體翻譯包（{base_why}）——原版名稱鍵可能仍在缺口裡；收尾 ⑦ [4] 會擋")
    if idonly_total:
        print(f"  · 另扣除 {idonly_total} 筆物品名 DisplayName 等於 item id 或為空白（上游沒給真英文名）")
    if undecidable:
        print(f"  ⚠️ {len(undecidable)} 個 mod 有部分缺口不可判定"
              "（未列入缺口，也不算已覆蓋）:")
        for wid, info in list(undecidable.items())[:8]:
            print(f"    {wid}：{info['why']}")
        if len(undecidable) > 8:
            print(f"    ...（還有 {len(undecidable) - 8} 個）")
    sk_out = [fk for fk in script_keys if fk not in gap and fk not in (base_keys or {})]
    if sk_out:
        print(f"  ⚠️ {len(sk_out)} 個 script 引用鍵全庫沒有可直接用的英文"
              "（上游沒英文或引用者英文不同；未列入缺口，見 artifact `_script_keys`）:")
        for fk in sk_out[:8]:
            en = "（英文見 artifact）" if hidden else script_keys[fk]["en"][:3]
            print(f"    {fk}  {en}  ({', '.join(script_keys[fk]['wids'][:3])})")
    if conflicts:
        print(f"  ⚠️ {len(conflicts)} 個鍵被多個 mod 定義成不同英文（`ItemName` 是全域表，"
              "譯文須對每個 owner 都成立）:")
        for fk, owners in list(conflicts.items())[:8]:
            srcs = en_src.get(fk, {})
            print(f"    {fk}: " + " | ".join(
                f"{w}={e[:40]!r}"
                f"[{'json' if srcs.get(w) and loadable_json(srcs[w]) else srcs.get(w) or '?'}]"
                for w, e in owners.items()))
        if len(conflicts) > 8:
            print(f"    ...（還有 {len(conflicts) - 8} 個）")
    if resolved:
        print(f"  ✓ {len(resolved)} 個衝突已由 sources/owner_conflict_decisions.json 背書放行")
    for s in stale_dec:
        print(f"  ⚠️ {s}", file=sys.stderr)
    if conflicts_other:
        print(f"  ℹ️ 另有 {len(conflicts_other)} 個鍵在**本批之外**的 owner 間就已衝突"
              "（report-only，不阻斷本批；已出貨者需人工重新核對 `_note`）")
    report_drift = False
    if want_report:
        # **報告在退出碼判定之前產生**：它的來源是裁決台帳＋census，與 `conflicts`
        # 是否為空無關；擺在 `return 1` 之後會讓「有待裁決衝突」順帶讓報告永遠不更新。
        page = render_owner_report(decided, census, en_src,
                                   pending={**conflicts_other, **conflicts},
                                   shipped_ch=shipped_ch)
        # `owner_conflicts.tsv`（注入器旁的衝突清單資料，build 照抄進 conflicts.tsv）與
        # 報告同一個生成時機；路徑在執行期由 ROOT 算（測試 harness 改指 ROOT）。
        for path, text in ((OWNER_CONFLICTS_MD, page),
                           (ROOT / "sources" / "owner_conflicts.tsv",
                            render_owner_conflicts_tsv(census_v))):
            old = path.read_bytes().decode("utf-8") if path.exists() else None
            if text == old:
                print(f"  ℹ️ {path.name} 內容未變動")
            elif args.owner_report_check:
                report_drift = True
                print(f"❌ {path.name} 與來源不同步"
                      "（需重跑 --owner-report）", file=sys.stderr)
            else:
                path.write_text(text, encoding="utf-8", newline="\n")
                print(f"  ✅ 已更新 {path.name}")
    if unchecked or conflicts or report_drift or (args.check_decisions and stale_dec):
        # **非零退出**：wid 級跳過會讓 artifact 長得跟「這個 mod 沒缺口」一模一樣，
        # 下游 apply_wf_result 只讀 strings/_gap，於是整個 mod 的物品名再次隱形（#221）。
        # 多 owner 衝突同理——first-wins 會把另一方的語意靜默丟掉，必須人工裁決。
        for u in unchecked:
            print(f"❌ 未檢查：{u}", file=sys.stderr)
        for fk, owners in conflicts.items():
            # stderr 一樣帶加註：這是人裁決時唯一會看的輸出，缺了它就得再開 artifact。
            print(f"❌ owner 衝突：{fk} → "
                  f"{annotate(owners, en_src.get(fk, {}))}", file=sys.stderr)
        return 1
    return 0

if __name__ == "__main__":
    sys.exit(main())
