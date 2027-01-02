# /// script
# requires-python = ">=3.11"
# ///
"""只存雜湊的模組（名冊 `en_hash_only`）：照常追蹤與補翻，但英文原文不得離開本機忽略目錄。

在臨時 git repo 放兩個假模組——`1` 標了 `en_hash_only`、`2` 是一般模組——真的跑抽取與各命令，
只把下載、GitHub 與 commit 換成假的。`1` 的每句英文都含 `SECRET`，於是「沒有外洩」可以直接
掃：畫面、artifact、issue、repo 裡除了 `.omc/` 以外的每個檔都不得出現它。

最後對真的 repo 核對一次：名冊、state、`sources/en` 三方一致，公開真相檔沒有夾帶這類英文。

執行：uv run scripts/test_en_hash_only.py
"""
from __future__ import annotations

import contextlib
import html
import io
import json
import subprocess
import sys
import tempfile
import types
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import apply_translations  # noqa: E402
import apply_wf_result  # noqa: E402
import jev_scan  # noqa: E402
import mod_registry  # noqa: E402
import prep_mod_strings  # noqa: E402
import tracker  # noqa: E402
import verify_dist  # noqa: E402

REPO = Path(__file__).resolve().parent.parent
SECRET = "zebraquilt"
A, B = f"The {SECRET} waits under seven lanterns", f"Never wake the {SECRET} before dawn"
A2, D = f"The {SECRET} left under nine lanterns", f"Don't feed the {SECRET} after midnight"
SHARED = f"One {SECRET} shared by two authors"
LUA = f"Only the code says {SECRET} is hungry"
UI = "media/lua/shared/Translate/EN/UI.json"
CHECKS = 0


def check(cond: object, msg: str) -> None:
    global CHECKS
    CHECKS += 1
    if not cond:
        raise AssertionError(msg)


def put(path: Path, data: object) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8", newline="\n")


def git(root: Path, *args: str) -> str:
    return subprocess.run(["git", "-c", "user.name=t", "-c", "user.email=t@t", "-c",
                           "core.autocrlf=false", *args], cwd=root, check=True,
                          capture_output=True, encoding="utf-8").stdout.strip()


class FakeGh:
    """記下每一段送往 GitHub 的文字。"""
    sent: list[str] = []

    def ensure_label(self): ...
    def list_tracker_issues(self): return []

    def create_issue(self, title, body):
        self.sent += [title, body]
        return 1


def run(fn, **kw) -> tuple[object, str]:
    """跑一個命令，回 (結果, 畫面全文)；中途結束回例外本身。"""
    ns = types.SimpleNamespace(**{
        "only": None, "since": None, "files": [], "steamcmd": "x", "install_dir": None, "inp": None,
        "out": None, "limit": None, "batch": 50, "bootstrap": False, "dry_run": False, "force": False} | kw)
    buf = io.StringIO()
    with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
        try:
            rc: object = fn(ns)
        except (tracker.HashOnlyPolicyError, SystemExit) as exc:
            rc = exc
    return rc, f"{buf.getvalue()}{rc}"


with tempfile.TemporaryDirectory() as td:
    root = Path(td).resolve() / "repo"
    items = Path(td).resolve() / "upstream"
    state_dir, en_dir = root / "tracker-state/en_corpus_hashes", root / "sources/en"
    registry, private = root / "sources/mod_registry.json", root / ".omc/tmp/en_private"
    work_dir = root / ".omc/tmp"

    def upstream(ui1: dict, ui2: dict, tooltip: str) -> None:
        put(items / f"1/mods/H/42/{UI}", ui1)
        put(items / f"2/mods/P/42/{UI}", ui2)
        script = items / "1/mods/H/42/media/scripts/a.txt"
        script.parent.mkdir(parents=True, exist_ok=True)
        script.write_text(f"module Base {{\n item Cup {{ Tooltip = {tooltip}, }}\n}}\n", encoding="utf-8")
        (items / "1/mods/H/42/media/lua/a.lua").write_text(f'say("{LUA}")\n', encoding="utf-8")

    def set_registry(**over) -> None:
        mods = {w: {"status": "active", "source": "test", "verified": "2027-01-02", "mod_ids": [m]}
                for w, m in (("1", "H"), ("2", "P"))}
        mods["1"]["en_hash_only"] = True
        for k, v in over.items():
            mods["1"].pop(k) if v is None else mods["1"].update({k: v})
        put(registry, {"mods": mods})

    def rewatch() -> None:
        with contextlib.redirect_stdout(io.StringIO()):
            check(tracker.gen_watchlist(root / "sources/mods", registry, tracker.WATCHLIST_JSON) == 0,
                  "watchlist 產生失敗")

    def no_leak(what: str, *texts: str) -> None:
        """`.omc/` 以外的檔、給定的文字都不得出現原文。"""
        for text in texts:
            check(SECRET not in text.lower(), f"{what}：輸出夾帶英文原文")
        for p in root.rglob("*"):
            rel = p.relative_to(root)
            if p.is_file() and rel.parts[0] not in (".omc", ".git"):
                check(SECRET not in p.read_text(encoding="utf-8").lower(), f"{what}：{rel} 夾帶英文原文")

    put(root / "sources/mods/1/metadata.json", {"workshop_id": "1", "mod_ids": ["H"]})
    put(root / "sources/mods/2/metadata.json", {"workshop_id": "2", "mod_ids": ["P"]})
    put(root / "sources/vanilla_keys.json", {"keys": [], "scoped_keys": {"ItemName.json": []}})
    for lang in ("CH", "CN"):
        put(root / f"dist/{lang}/ItemName.json", {})
    put(root / "sources/mods/1/CN/UI.json", {"UI_H_A": "中文甲"})
    (root / ".gitignore").write_text(".omc/\n", encoding="utf-8")
    en_dir.mkdir()
    set_registry()

    tracker.PROJECT_ROOT, tracker.SOURCES, tracker.EN_TEXT_DIR = root, root / "sources", en_dir
    tracker.TRACKER_STATE, tracker.EN_CORPUS_HASHES_DIR = root / "tracker-state", state_dir
    tracker.WATCHLIST_JSON = root / "tracker-state/watchlist.json"
    tracker.TIMESTAMPS_JSON = root / "tracker-state/timestamps.json"
    tracker.REGISTRY_JSON, tracker.EN_PRIVATE_DIR = registry, private
    tracker.BACKFILL_PLANS_JSON = work_dir / "backfill_plans.json"
    tracker.steamcmd_download = lambda wid, *a, **k: items / wid
    tracker.trim_download = lambda _: None
    tracker.resolve_install_dir = lambda _: work_dir
    tracker.load_attribution_keys = lambda: set()
    tracker.refresh_manifest = lambda: (True, None)
    tracker.state_add_paths = lambda: []
    tracker.commit_state_with_retry = lambda *a: tracker.COMMIT_OK
    tracker.GhClient = FakeGh
    rewatch()
    tracker.write_corpus_hashes({"mods": {}}, state_dir)
    put(tracker.TIMESTAMPS_JSON, {"items": {}})

    # 1. 首建只能點名：一般指令遇到「標了卻沒有雜湊」要失敗，不靜默建立或略過。
    upstream({"UI_H_A": A, "UI_H_B": B, "UI_Both": SHARED}, {"UI_P": "Public words", "UI_Both": SHARED},
             f"Sip the {SECRET} tea slowly now")
    for fn in (tracker.cmd_check, tracker.cmd_backfill_en):
        rc, out = run(fn)
        check(isinstance(rc, tracker.HashOnlyPolicyError) and "1：" in out, f"1. 缺雜湊沒有擋下：{out}")
    upstream({"UI_H_A": A, "UI_H_B": B, "UI_Both": SHARED}, {"UI_P": "Public words"},
             f"Sip the {SECRET} tea slowly now")
    rc, out = run(tracker.cmd_backfill_en, only="1,2")
    check(rc == 0 and not (en_dir / "1.json").exists() and (en_dir / "2.json").is_file(), f"1. 首建：{out}")
    base_state = tracker.load_json(state_dir / "1.json")
    check(base_state["en_hash_only"] is True, "1. state 沒有標記")
    no_leak("1. 首建", out)
    rc, out = run(tracker.cmd_backfill_en)
    check(rc == 0 and "待處理 0" in out, f"1. 續跑應判定已完成：{out}")
    git(root, "init", "-q")
    git(root, "add", "-A")
    git(root, "commit", "-qm", "base")
    base = git(root, "rev-parse", "HEAD")

    # 2. 上游新增、改過、刪掉各一句：三種都發現，artifact、issue、畫面、repo 都沒有英文。
    upstream({"UI_H_A": A2, "UI_H_D": D, "UI_Both": SHARED}, {"UI_P": "Public words two"},
             f"Sip the {SECRET} tea slowly now")
    put(work_dir / "changed.json", {"changed": ["1", "2"], "meta": {}})
    rc, out = run(tracker.cmd_diff, inp=str(work_dir / "changed.json"), out=str(work_dir / "diffs.json"))
    artifact = (work_dir / "diffs.json").read_text(encoding="utf-8")
    diffs = json.loads(artifact)
    body = next(p["body"] for p in diffs["plans"] if p["workshop_id"] == "1")
    check(rc == 0 and all(f"- {k}鍵：1" in body for k in ("新增", "刪除", "修改")), f"2. 差異數不對：{body}")
    check("1" not in diffs["en_texts"] and diffs["en_texts"]["2"], "2. 一般模組少了英文，或受保護者混進去")
    rc, sent_out = run(tracker.cmd_issue, inp=str(work_dir / "diffs.json"))
    check(rc == 0 and any("UI_H_D" in s for s in FakeGh.sent), f"2. issue 沒開：{sent_out}")
    check("Public words two" in (en_dir / "2.json").read_text(encoding="utf-8"), "2. 一般模組的底稿沒更新")
    no_leak("2. 排程", out, sent_out, artifact, *FakeGh.sent)

    # 3. 舊 artifact：差異算好之後基準已被補翻批次推進，整筆不套用也不開 issue。
    advanced = (state_dir / "1.json").read_text(encoding="utf-8")
    sent, seen_at = len(FakeGh.sent), tracker.load_json(tracker.TIMESTAMPS_JSON)["items"].get("1")
    put(work_dir / "old.json", {**diffs, "meta": {"1": {"time_updated": 1}}})
    rc, out = run(tracker.cmd_issue, inp=str(work_dir / "old.json"))
    check(rc == 0 and (state_dir / "1.json").read_text(encoding="utf-8") == advanced
          and tracker.load_json(tracker.TIMESTAMPS_JSON)["items"].get("1") == seen_at
          and not any("UI_H_D" in s for s in FakeGh.sent[sent:]), f"3. 舊 artifact 蓋回基準：{out}")

    # 4. 偷塞英文的 artifact（底稿欄、雜湊欄）：在碰 GitHub 之前就失敗。
    sent, new = len(FakeGh.sent), diffs["corpus_updates"]["1"]
    for over in ({"en_texts": {"1": {}}},
                 {"corpus_updates": {"1": {**new, "records": {**new["records"], next(iter(new["records"])): A2}}}},
                 {"corpus_updates": {"1": {**new, "en": A2}}}):
        put(work_dir / "bad.json", {**diffs, "hash_only_base": {"1": json.loads(advanced)["corpus_hash"]}, **over})
        rc, out = run(tracker.cmd_issue, inp=str(work_dir / "bad.json"))
        check(isinstance(rc, tracker.HashOnlyPolicyError) and len(FakeGh.sent) == sent, f"4. 放行了夾帶：{out}")
        no_leak("4. 夾帶", out)
    put(work_dir / "bad.json", {**diffs, "corpus_updates": {}, "plans": [
        {"type": "stale", "workshop_id": "1", "title": "UI_ORPHAN", "body": A2, "comment": A2}]})
    rc, out = run(tracker.cmd_issue, inp=str(work_dir / "bad.json"))
    check(rc == 0 and not any("UI_ORPHAN" in s or A2 in s for s in FakeGh.sent[sent:]), f"4. 沒有基準的 issue 送出了：{out}")

    # 5. 名冊、state、底稿任何一邊不一致：各入口都失敗，訊息點名是哪個模組。
    def rejects(what: str) -> None:
        for fn, kw in ((tracker.cmd_check, {}), (tracker.cmd_backfill_en, {}),
                       (tracker.cmd_diff, {"inp": str(work_dir / "changed.json")})):
            rc, out = run(fn, **kw)
            check(isinstance(rc, tracker.HashOnlyPolicyError) and "  1：" in out, f"5. {what} 沒擋下：{out}")
            no_leak(f"5. {what}", out)
        try:
            verify_dist._closed_upstream_mirrors(str(root))
        except ValueError as exc:
            check(f" {exc}".split("（")[0].count(" 1 ") == 1, f"5. {what}：verify_dist 沒點名：{exc}")
        else:
            raise AssertionError(f"5. {what}：verify_dist 沒擋下")
        try:
            jev_scan.build_en_index()
        except tracker.HashOnlyPolicyError:
            check(True, "")
        else:
            raise AssertionError(f"5. {what}：jev_scan 仍會把英文送出去")

    jev_scan.EN_DIR = en_dir
    index, stats = jev_scan.build_en_index()
    check(SECRET not in json.dumps(list(index.values())) and stats["en_hash_only"] == 3
          and stats["en_mirror_gaps"] == 0 and index, f"5. jev_scan 索引：{stats}")
    mirrors = verify_dist._closed_upstream_mirrors(str(root))
    check(any(r.endswith("|UI_H_D") for r in mirrors["1"]) and not any(mirrors["1"].values()),
          "5. verify_dist 該看得到鍵、看不到值")
    for name in ("1.json", "1.json.tmp"):
        put(en_dir / name, {"x": "y"})
        rejects(f"誤放底稿 {name}")
        (en_dir / name).unlink()
    for what, over in (("名冊拿掉標記", {"en_hash_only": None}),
                       ("拿掉標記又退役", {"en_hash_only": None, "status": "retired"})):
        set_registry(**over)
        rewatch()
        rejects(what)
    set_registry()
    rewatch()
    put(state_dir / "1.json", {k: v for k, v in json.loads(advanced).items() if k != "en_hash_only"})
    rejects("state 拿掉標記")
    for bad in (None, str(tracker.EXTRACTOR_SCHEMA), 0):  # 一般模組遇到會靜默重建，這裡會吞掉變更
        put(state_dir / "1.json", {**json.loads(advanced), "extractor_schema": bad})
        rejects(f"schema 是 {bad!r}")
    (state_dir / "1.json").unlink()
    rejects("標了卻沒有雜湊")
    (state_dir / "1.json").write_text(advanced, encoding="utf-8", newline="\n")
    for bad in (False, "true", 1):
        set_registry(en_hash_only=bad)
        try:
            mod_registry.load_mod_registry(registry)
        except ValueError as exc:
            check("1" in str(exc), "5. 非法標記沒點名")
        else:
            raise AssertionError(f"5. 名冊收下非法標記 {bad!r}")
        try:
            verify_dist._closed_upstream_mirrors(str(root))
            raise AssertionError(f"5. verify_dist 收下非法標記 {bad!r}")
        except ValueError:
            check(True, "")
    set_registry()
    set_registry(en_hash_onyl=True)
    try:
        mod_registry.load_mod_registry(registry)
        raise AssertionError("5. 打錯的欄名被當成沒標")
    except ValueError:
        check(True, "")
    set_registry()

    # 6. 補翻前的準備：差異和直接比對兩份英文一致，英文只在忽略目錄。
    def reviewed(state: dict | None) -> None:
        put(root / "sources/mods/1/metadata.json", {"workshop_id": "1", "mod_ids": ["H"],
                                                    "en_reviewed": state and state["corpus_hash"]})

    (private / "1").mkdir(parents=True)
    for name in ("en.json", "work.json", "draft.json"):
        (private / "1" / name).write_text("{}", encoding="utf-8")
    reviewed(None)
    rc, out = run(tracker.cmd_fetch_en, only="1")
    check(isinstance(rc, tracker.HashOnlyPolicyError) and [p.name for p in (private / "1").iterdir()] == ["draft.json"],
          f"6. 失敗時留下上次的工作檔，或刪到譯者的檔：{out}")
    (state_dir / "1.json").write_text(json.dumps(base_state), encoding="utf-8")  # 上游比 repo 的基準新
    reviewed(base_state)
    rc, out = run(tracker.cmd_fetch_en, only="1")
    work = json.loads((private / "1/work.json").read_text(encoding="utf-8"))
    got = {k: [r["key"] for r in work[k]] for k in ("added", "changed", "removed")}
    check(rc == 0 and got == {"added": ["UI|UI_H_D"], "changed": ["UI|UI_H_A"], "removed": ["UI|UI_H_B"]},
          f"6. 差異不對：{got}")
    check(work["changed"][0]["en"] == {"H": A2} and work["changed"][0]["cn"] == "中文甲", "6. 工作檔內容")
    check(json.loads((state_dir / "1.json").read_text(encoding="utf-8"))["corpus_hash"]
          == json.loads(advanced)["corpus_hash"], "6. 候選 state 和排程算的不同")
    no_leak("6. fetch-en", out)
    # 翻完這版、issue 還沒關，上游又改回去：從翻完的那版算，不是從 issue 開之前那版。
    reviewed(json.loads(advanced))
    git(root, "add", "-A")
    git(root, "commit", "-qm", "譯完")
    upstream({"UI_H_A": A, "UI_H_B": B, "UI_Both": SHARED}, {"UI_P": "Public words two"},
             f"Sip the {SECRET} tea slowly now")
    rc, out = run(tracker.cmd_fetch_en, only="1")
    work = json.loads((private / "1/work.json").read_text(encoding="utf-8"))
    got = {k: [r["key"] for r in work[k]] for k in ("added", "changed", "removed")}
    check(rc == 0 and got == {"added": ["UI|UI_H_B"], "changed": ["UI|UI_H_A"], "removed": ["UI|UI_H_D"]},
          f"6. 改回舊版沒發現：{got} {out}")
    upstream({"UI_H_A": A2, "UI_H_D": D, "UI_Both": SHARED}, {"UI_P": "Public words two"},
             f"Sip the {SECRET} tea slowly now")
    rc, out = run(tracker.cmd_fetch_en, only="1")
    check(rc == 0 and "新增 0、改過 0、刪掉 0" in out, f"6. 已翻完的版本仍列出差異：{out}")
    rc, _ = run(tracker.cmd_fetch_en, only="2", since=base)
    check(rc == 1, "6. 一般模組不該走 fetch-en")
    # 多個子 MOD 互換文字、地圖名、物品名等於編號、只改資料夾名。
    rid = "translate_en|mods/{}/42/media/lua/shared/Translate/EN/{}.json|{}".format
    dn = "script_item_dn|mods/A/42/media/scripts/a.txt|Base.Rag"
    old = {rid("A", "UI", "UI_K"): "x", rid("B", "UI", "UI_K"): "x", rid("C", "UI", "UI_K"): "y",
           rid("A", "Town, KY", "title"): "Town", rid("A", "Dead", "nokey"): "z", dn: "Rag"}
    eff = tracker._effective_text(old, old)
    check(eff == {"UI|UI_K": {"A": "x", "B": "x", "C": "y"}, "Town, KY|title": {"A": "Town"}},
          f"6. 該比對的鍵不對：{eff}")
    # 同一個鍵另有遊戲不讀的檔時，遊戲真的顯示的那句改了也要看得到。
    for dead in ("UI_EN.json", "UI_EN.txt"):
        shadow = {rid("A", "UI", "UI_K"): "x",
                  f"translate_en|mods/A/42/media/lua/shared/Translate/EN/{dead}|UI_K": "dead"}
        eff = tracker._effective_text(shadow, shadow)
        check(set(eff["UI|UI_K"].values()) == {"x", "dead"}, f"6. {dead} 蓋住遊戲顯示的文字：{eff}")
    for shadow in ({dn: "x", rid("A", "ItemName", "Base.Rag").replace(".json", ".txt"): "dead"},
                   {rid("A", "ContextMenu", "ContextMenu_X"): "x", rid("A", "UI", "ContextMenu_X"): "dead"}):
        eff = tracker._effective_text(shadow, shadow)
        check(set(next(iter(eff.values())).values()) == {"x", "dead"}, f"6. 放錯檔的鍵蓋住遊戲顯示的文字：{eff}")

    # 7. prep：沒有本機英文就失敗；有的話缺口帶英文、只准寫進忽略目錄；同鍵異文看得出衝突。
    prep_mod_strings.ROOT, prep_mod_strings.DIST_CH = root, root / "dist/CH"

    def prep(*wids: str, out: Path = private / "1/prep.json") -> tuple[object, dict, str]:
        buf, argv = io.StringIO(), sys.argv
        sys.argv = ["prep", *wids, "--out", str(out)]
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                rc = prep_mod_strings.main()
        except SystemExit as exc:
            rc = exc.code
        finally:
            sys.argv = argv
        return rc, json.loads(out.read_text(encoding="utf-8")) if out.is_file() else {}, buf.getvalue()

    rc, art, out = prep("1")
    check(rc == 0 and art["_gap"] == {"UI|UI_H_A": A2, "UI|UI_H_D": D, "UI|UI_Both": SHARED}
          and art["_hash_only"] == ["1"], f"7. 缺口不對：{rc} {out}")
    no_leak("7. prep", out)
    rc, art, out = prep("1", out=root / "out.json")
    check(rc == 2 and not art, "7. 英文寫到會提交的路徑")
    rc, art, out = prep("2", out=work_dir / "p2.json")
    check(rc == 0 and art["_gap"] == {"UI|UI_P": "Public words two"} and "_hash_only" not in art,
          f"7. 一般模組的輸出變了：{art.get('_gap')}")
    for text, conflict in ((SHARED, False), ("Another public’s line", True)):
        upstream({}, {"UI_Both": text}, "x")
        recs = tracker.extract_corpus(items / "2")
        _, st2 = tracker.build_layer_a_plan("2", ["P"], recs, {"mods": {}}, set())
        put(state_dir / "2.json", st2)
        put(en_dir / "2.json", {"|".join(r[:3]): r[3] for r in recs})
        rc, art, out = prep("1")
        check((rc == 1) == conflict == ("UI|UI_Both" in art["_owner_conflicts"]), f"7. 共用鍵 {conflict}：{out}")
        check(SECRET not in json.dumps(art["_owner_conflicts"]), "7. 衝突欄夾帶原文")
        if conflict:
            check({v["en"] for v in art["_owner_conflicts"]["UI|UI_Both"].values()}
                  == {text, tracker.as_hash_token(SHARED)}, "7. 公開模組的英文也被換成代號")
        (en_dir / "2.json").unlink()
        (state_dir / "2.json").unlink()
    (private / "1/en.json").rename(private / "1/en.bak")
    rc, art, out = prep("1")
    check(rc == 1 and art["_unchecked"] and not art["_gap"], f"7. 沒有英文卻放行：{out}")
    put(private / "1/en.json", {**json.loads((private / "1/en.bak").read_text(encoding="utf-8")), "x|y|z": "q"})
    check(prep("1")[0] == 1, "7. 和基準不符的英文卻放行")
    (private / "1/en.bak").replace(private / "1/en.json")
    # 既有條件譯文的鍵後來多了只存雜湊的 owner：英文和本體相同就列 skip_owners，不同就要重新裁決。
    for text, ok in (("Vanilla", True), ("Else", False)):
        owners = {"1/H": tracker.as_hash_token(text), "2/P": "Public"}
        entry = {"kind": "vanilla", "signature": prep_mod_strings.census_signature(owners),
                 "vanilla_en": "Vanilla", "skip_owners": ["1/H"],
                 "groups": [{"owners": ["2/P"], "en": "Public", "ch": "中", "cn": "中"}]}
        bad, stale, _ = prep_mod_strings.check_owner_variants(
            {"UI|UI_V": entry}, {"UI|UI_V": owners}, {"UI.json": ["UI_V"]}, set())
        check(not bad and bool(stale) != ok, f"7. 條件譯文 {text}：{bad} {stale}")

    # 8. 套用端拒收：批次檔不得帶出英文，公開真相檔不得寫入這類英文。兩個辨認依據各自都要夠。
    def main(module, *args: str) -> tuple[object, str]:
        buf, argv = io.StringIO(), sys.argv
        sys.argv = ["x", *args]
        try:
            with contextlib.redirect_stdout(buf), contextlib.redirect_stderr(buf):
                rc = module.main()
        except SystemExit as exc:
            rc = exc
        finally:
            sys.argv = argv
        return rc, f"{buf.getvalue()}{rc}"

    art = prep("1")[1]
    put(work_dir / "result.json", {"translations": [{"en": en, "ch": "中", "cn": "中"} for en in (A2, D, SHARED)]})
    real_wids = mod_registry.hash_only_wids
    for strip, wids in (("_hash_only", lambda: real_wids(registry)), (None, set)):
        mod_registry.hash_only_wids = wids
        put(private / "1/strings.json", {k: v for k, v in art.items() if k != strip})
        rc, out = main(apply_wf_result, "--result", str(work_dir / "result.json"), "--strings",
                       str(private / "1/strings.json"), "--out-prefix", str(work_dir / "batch"))
        check(rc == 1 and "只存雜湊" in out and not list(work_dir.glob("batch*")), f"8. 放行：{out}")
        no_leak("8. apply_wf_result", out)
    mod_registry.hash_only_wids = real_wids
    apply_translations.ROOT = root
    put(root / "sources/own_translations.json", {"entries": {}})
    put(work_dir / "in.json", {"UI.json": {"UI_H_D": {"en": D, "ch": "中", "cn": "中"}}})
    rc, out = main(apply_translations, str(work_dir / "in.json"))
    check(rc and "只存雜湊" in out and not tracker.load_json(root / "sources/own_translations.json")["entries"],
          f"8. apply_translations 放行：{out}")
    no_leak("8. apply_translations", out)
    check(tracker.hash_only_leaks([("UI.json", "UI_H_D", D), ("UI.json", "UI_H_D", "Other"),
                                   ("UI.json", "UI_Else", D)]) == ["UI.json|UI_H_D"], "8. 原句比對不對")

    # 9. check-leak：暫存區、commit 訊息、先加後刪、外送檔都抓得到，只印位置；沒有英文可比就失敗。
    (state_dir / "2.json").write_text(json.dumps(tracker.build_layer_a_plan(
        "2", ["P"], tracker.extract_corpus(items / "2"), {"mods": {}}, set())[1]), encoding="utf-8")
    rc, out = run(tracker.cmd_check_leak, only="1", since=base)
    check(rc == 0, f"9. 乾淨時不該命中：{out}")
    (root / "note.md").write_text(f"見下句\n{D}。\n", encoding="utf-8")
    git(root, "add", "note.md")
    rc, out = run(tracker.cmd_check_leak, only="1")
    check(rc == 1 and "note.md:2" in out and SECRET not in out.lower(), f"9. 暫存區漏抓：{out}")
    git(root, "commit", "-qm", "加入")
    git(root, "rm", "-q", "note.md")
    git(root, "commit", "-qm", f"刪掉 {A2}")
    rc, out = run(tracker.cmd_check_leak, only="1", since=base)
    check(rc == 1 and "note.md:2" in out and "commit 訊息" in out and SECRET not in out.lower(),
          f"9. 歷史漏抓：{out}")
    for what, text, where in (("HTML 跳脫", f"<p>{html.escape(D)}</p>", "report.html:1"),
                              ("HTML 屬性", f'<i title="{A2}">中文</i>', "report.html:1"),
                              ("無空格 JSON", json.dumps({"en": A2}, separators=(",", ":")), "report.html:1"),
                              ("程式碼物件", f"const t = {{en: '{A2}'}}", "report.html:1"),
                              ("只在 Lua 裡的句子", LUA, "report.html:1"),
                              ("以前抓過的版本", B, "report.html:1"),
                              ("折行", A2.replace(" ", "\n"), "report.html（跨行）")):
        (work_dir / "report.html").write_text(text, encoding="utf-8")
        rc, out = run(tracker.cmd_check_leak, only="1", files=[str(work_dir / "report.html")])
        check(rc == 1 and where in out and SECRET not in out.lower(), f"9. {what} 漏抓：{out}")
    check(not tracker._leak_grams("1 2 3 4 5 a b") and tracker._leak_grams("At 10 pm feed 3"), "9. 數字規則")
    # 別的公開模組也有的常見句不算；同一行還夾著沒公開的句子就照樣要抓到。
    put(en_dir / "3.json", {"translate_en|x|UI_Same": B})
    for text, want in ((B, 0), (f"{B}\n{D}", 1)):
        (work_dir / "report.html").write_text(text, encoding="utf-8")
        rc, out = run(tracker.cmd_check_leak, only="1", files=[str(work_dir / "report.html")])
        check(rc == want and SECRET not in out.lower(), f"9. 公開的常見句判斷錯：{out}")
    (en_dir / "3.json").unlink()
    (root / "note.md").write_text(f"++ {A2}\n", encoding="utf-8")  # diff 裡長得像檔頭
    git(root, "add", "note.md")
    (root / "note.md").write_text("乾淨\n", encoding="utf-8")
    rc, out = run(tracker.cmd_check_leak, only="1", files=[str(root / "note.md")])
    check(rc == 1 and "已暫存 note.md:1" in out, f"9. 暫存區和工作區不同時漏抓：{out}")
    git(root, "rm", "-qf", "note.md")
    rc, out = run(tracker.cmd_check_leak, only="1", since="no-such-ref")
    check(isinstance(rc, tracker.HashOnlyPolicyError), "9. git 失敗卻放行")
    put(private / "1/en.json", {"translate_en|old|UI_H_A": A})
    check(run(tracker.cmd_check_leak, only="1")[0] == 1, "9. 拿過期的英文比卻放行")
    (private / "1/en.json").unlink()
    check(run(tracker.cmd_check_leak, only="1")[0] == 1, "9. 沒有英文可比卻放行")
    (state_dir / "1.json").unlink()
    try:
        tracker.hash_only_leaks([])
        raise AssertionError("9. 沒有基準可比卻當成沒外洩")
    except tracker.HashOnlyPolicyError:
        check(True, "")

# 10. 真的 repo：三方一致，公開真相檔沒有夾帶只存雜湊的模組原句。
tracker.EN_TEXT_DIR, tracker.EN_CORPUS_HASHES_DIR = REPO / "sources/en", REPO / "tracker-state/en_corpus_hashes"
tracker.REGISTRY_JSON = REPO / "sources/mod_registry.json"
watch = tracker.load_json(REPO / "tracker-state/watchlist.json")["items"]
flagged = tracker.check_hash_only(tracker.load_corpus_hashes(), watch)
own = tracker.load_json(REPO / "sources/own_translations.json")["entries"]
variants = tracker.load_json(REPO / "sources/owner_variants.json")["entries"]
for wid in sorted(tracker.hash_only_required(REPO / "sources/mods")):
    done = tracker.load_json(REPO / f"sources/mods/{wid}/metadata.json").get("en_reviewed")
    check(len(done or "") == 64, f"10. {wid} 的 metadata.json 缺 en_reviewed（譯文對到哪一版），補翻算不出差異")
for name, entries in (
        ("own_translations", [(f, k, s["en"]) for f, d in own.items() for k, s in d.items()]),
        ("owner_variants", [(f"{fk.partition('|')[0]}.json", fk.partition("|")[2], g["en"])
                            for fk, e in variants.items() if not fk.startswith("_") for g in e["groups"]])):
    check(len(entries) > 1000, f"10. {name} 只讀到 {len(entries)} 筆英文，檔案格式變了")
    leaks = tracker.hash_only_leaks(entries)
    check(not leaks, f"10. {name} 夾帶只存雜湊的模組原句：{leaks[:10]}")

print(f"✅ test_en_hash_only：{CHECKS} 項檢查通過；真 repo 有 {len(flagged)} 個只存雜湊的模組")
