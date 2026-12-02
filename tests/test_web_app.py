"""Headless test of the study web app in mock mode (no API key, no browser).

  python -m tests.test_web_app

Walks an odd code (standard form first) through part 1, closes the page, logs in again,
continues with part 2 and checks the saved files. Checks that an even code starts with the
interviewer, and that a wrong access code, a bad code and a finished code are refused.
Uses codes P97 and P98, so a real study's files are not touched. Then runs ?demo=CWF, and both
demos (?demo=CWF and ?demo=D) with the video's answers (tools/demo_check.py) and a stub
extractor: the live view, the mismatch and contradiction notices and the follow-up label show.
"""

import json
import os
from pathlib import Path

os.environ["LIVE_MOCK"] = "1"
os.environ["STUDY_ACCESS_CODE"] = "test"

from streamlit.testing.v1 import AppTest   # noqa: E402

from live_session import OUT_DIR            # noqa: E402
from tools import demo_check as DC          # noqa: E402

ODD, EVEN = "P97", "P98"


def app():
    return AppTest.from_file("../web_app.py", default_timeout=60).run()


def login(at, pid, code="test"):
    at.text_input[0].set_value(pid)
    at.text_input[1].set_value(code)
    at.button[0].click().run()
    return at


def errors(at):
    return " ".join(e.value for e in at.error)


def do_part(at, method):
    assert at.session_state.stage == "intro", at.session_state.stage
    at.button[0].click().run()
    for _ in range(10):
        if method == "D":
            at.chat_input[0].set_value("I would hold and wait, about 12 years, no debt").run()
        else:
            at.radio[0].set_value(at.radio[0].options[min(2, len(at.radio[0].options) - 1)])
            at.button[0].click().run()
        assert not at.exception, at.exception
    assert at.session_state.stage == "result", at.session_state.stage
    assert "not investment advice" in " ".join(i.value for i in at.info)
    assert any("Final band" in m.value for m in at.markdown)


def clean():
    for pid in (ODD, EVEN):
        for f in OUT_DIR.glob(f"{pid}_*.json"):
            f.unlink()


def main():
    clean()
    assert "not correct" in errors(login(app(), ODD, "wrong")), "wrong access code accepted"
    assert "P followed by two digits" in errors(login(app(), "Jane")), "bad code accepted"

    at = login(app(), EVEN)
    assert at.session_state.order == ["D", "A"], at.session_state.order

    # odd code: standard form first; part 1, then the page is closed
    at = login(app(), ODD)
    assert at.session_state.order == ["A", "D"], at.session_state.order
    do_part(at, "A")
    assert "After interview 1" in " ".join(m.value for m in at.markdown)

    # logs in again later: continues with part 2
    at = login(app(), ODD)
    assert at.session_state.part == 1, at.session_state.part
    assert "Welcome back" in " ".join(s.value for s in at.success)
    do_part(at, "D")
    assert "After interview 2" in " ".join(m.value for m in at.markdown)

    data = [json.loads(f.read_text()) for f in sorted(OUT_DIR.glob(f"{ODD}_*.json"))]
    assert len(data) == 2 and all(d["finished"] and len(d["turns"]) == 10 for d in data)
    assert {(d["method"], d["position"]) for d in data} == {("A", 1), ("D", 2)}
    assert "already finished both parts" in errors(login(app(), ODD)), "finished code accepted"

    clean()
    demo()
    seen = {m: scripted(m) for m in ("CWF", "D")}
    script_matches_key()
    print("ok: odd code A then D with a break between parts, even code D first; wrong access "
          "code, bad code and finished code are refused; ?demo=CWF runs 5 form questions, then "
          "5 conversation questions; the scripted demos show their notices:", seen)


def demo():
    """?demo=CWF: access code only, then the money facts on the form, then conversation."""
    before = set(OUT_DIR.glob("DEMO_CWF_*.json"))
    at = AppTest.from_file("../web_app.py", default_timeout=60)
    at.query_params["demo"] = "CWF"
    at.run()
    assert len(at.text_input) == 1, "demo asks only for the access code"
    at.text_input[0].set_value("wrong")
    at.button[0].click().run()
    assert "not correct" in errors(at), "wrong access code accepted in demo mode"
    at.text_input[0].set_value("test")
    at.button[0].click().run()
    assert at.session_state.order == ["CWF"] and at.session_state.stage == "intro"
    at.button[0].click().run()
    kinds = []
    for _ in range(10):
        if at.session_state.session.current_is_form:
            kinds.append("form")
            at.radio[0].set_value(at.radio[0].options[0])
            at.button[0].click().run()
        else:
            kinds.append("talk")
            at.chat_input[0].set_value("I would sell some and wait, it scares me").run()
        assert not at.exception, at.exception
    assert kinds == ["form"] * 5 + ["talk"] * 5, kinds
    assert at.session_state.stage == "result", at.session_state.stage
    assert "not investment advice" in " ".join(i.value for i in at.info)
    new = set(OUT_DIR.glob("DEMO_CWF_*.json")) - before
    assert len(new) == 1, new
    d = json.loads(new.pop().read_text())
    assert d["method"] == "CWF" and d["demo"] and d["finished"] and len(d["turns"]) == 10
    assert [t["form"] for t in d["turns"]] == [True] * 5 + [False] * 5
    # money facts come only from the form
    assert all(not (t["evidence"] or {}).get("facts", {}).keys() & {"horizon_yrs", "emergency_fund_months",
               "income_stability", "debt_to_income", "dependents"} for t in d["turns"])
    for f in set(OUT_DIR.glob("DEMO_CWF_*.json")) - before:
        f.unlink()


def scripted(method):
    """?demo=<method> with the video's answers and the stub extractor. Returns where the
    notices showed: {"mismatch": [question numbers], "contradiction": [...], "follow-up": [...]}."""
    before = set(OUT_DIR.glob(f"DEMO_{method}_*.json"))
    seen = {"mismatch": [], "contradiction": [], "follow-up": []}
    with DC.offline():
        at = AppTest.from_file("../web_app.py", default_timeout=60)
        at.query_params["demo"] = method
        at.run()
        at.text_input[0].set_value("test")
        at.button[0].click().run()
        assert at.session_state.order == [method] and at.session_state.stage == "intro"
        at.button[0].click().run()
        for k in range(1, 11):
            s = at.session_state.session
            reply = DC.answer(method, s.current[1], s.data["turns"])
            if sum("Follow-up" in c.value for c in at.caption) > len(seen["follow-up"]):
                seen["follow-up"].append(k)   # a new label over question k
            if isinstance(reply, int):
                at.radio[0].set_value(at.radio[0].options[reply - 1])
                at.button[0].click().run()
            else:
                at.chat_input[0].set_value(reply).run()
            assert not at.exception, at.exception
            if k < 10:   # the last answer goes straight to the result page
                assert any("Live view" in h.value for h in at.sidebar.subheader), "no live view"
                for kind in ("mismatch", "contradiction"):   # a new notice under answer k
                    if sum(w.value.lower().startswith(kind) for w in at.warning) > len(seen[kind]):
                        seen[kind].append(k)
        assert at.session_state.stage == "result", at.session_state.stage
        assert "What the assistant noticed" in " ".join(m.value for m in at.markdown)
    expect = {"CWF": {"mismatch": [6], "contradiction": [8], "follow-up": []},
              "D": {"mismatch": [], "contradiction": [3]}}[method]
    assert {k: seen[k] for k in expect} == expect, (method, seen)
    assert method == "CWF" or seen["follow-up"][0] == 4, seen   # D asks about debt again at once
    d = json.loads((set(OUT_DIR.glob(f"DEMO_{method}_*.json")) - before).pop().read_text())
    assert d["demo"] and d["finished"] and not any(c.get("clarify") or c.get("written")
                                                   for c in d["system_calls"])   # stubs: no model calls
    for f in set(OUT_DIR.glob(f"DEMO_{method}_*.json")) - before:
        f.unlink()
    return seen


def script_matches_key():
    """The answer keys in the video script are the answers that tools/demo_check.py checks."""
    import methods as M
    script = (Path(__file__).resolve().parent.parent / "docs" / "final" / "video_script.md").read_text()
    items = {i["id"]: i for i in M.load_bank()["items"]}
    form = [items[k]["options"][v - 1]["label"] for k, v in DC.CWF_FORM.items()]
    texts = [DC.BOLD, DC.HELD, DC.SOLD, DC.SELL, DC.D_FIRST, DC.D_WIL, DC.D_BEH, *DC.D_FACTS.values()]
    missing = [a for a in form + texts if f"| {a} |" not in script]
    assert not missing, f"not in the video script's answer keys: {missing}"


if __name__ == "__main__":
    main()
