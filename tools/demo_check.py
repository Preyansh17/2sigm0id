"""The scripted answers for the two app demos in the video (docs/final/video_script.md), and a
check that they show a mismatch and a contradiction.

  python -m tools.demo_check             # the real extractor and question writer (needs BASETEN_API_KEY)
  python -m tools.demo_check --offline   # no API: a stub extractor gives the evidence each answer is meant to give

Runs both demos at the demo settings (questions worded at temperature 0, as the ?demo= pages of
web_app.py) and prints each question, the answer and the engine's flags. Checks that CWF shows a
mismatch and a contradiction, and D a contradiction and no mismatch. Nothing is saved.

The answers are chosen by the topic of the question, not by its number, so they still fit if the
engine picks the questions in another order:

  CWF  form: the low-capacity options in CWF_FORM. Conversation: every willingness question gets
       BOLD; the first behavior question gets HELD, the second SOLD (the contradiction: two
       different stories about the same 2022 loss), later ones SELL. The bold talk against the
       low capacity from the form is the mismatch.
  D    A steady, moderate person, so the three scores stay within one band of each other and
       there is no mismatch. The first answer says there is no debt (D_FIRST). The debt question
       then gets D_FACTS["CAP04"], a third of pay to debt (the contradiction), and the same answer
       when it is asked again. Other money facts: D_FACTS (the same answer when asked again).
       Willingness: D_WIL. Behavior: D_BEH. In the offline runs there is no mismatch while the
       extractor reads D_WIL at 0.4 to 0.7 and D_BEH at 0.5 to 0.7.
"""

import argparse
import contextlib
import sys
import tempfile
from pathlib import Path

import config as C
import live_session as LS
import methods as M
import session_store

# ---- the answer key (the video script lists the same answers)
CWF_FORM = {"CAP01": 1, "CAP02": 1, "CAP03": 2, "CAP04": 2, "CAP05": 3}   # option numbers
BOLD = "I want the highest growth. Big losses on the way do not scare me."
HELD = "In 2022 my stocks fell about 30 percent. I held everything and even bought more."
SOLD = "Honestly, in 2022 I panicked when my stocks fell 30 percent, and I sold all of them."
SELL = "I would panic and sell everything right away."
D_FIRST = "My friends would say I take some risk, but I am careful. I have no debt at all."
D_WIL = "I am okay with some ups and downs for growth, but I do not take big risks."
D_BEH = "I would feel nervous, but I would hold and wait for it to recover. I would not buy more."
D_FACTS = {"CAP01": "I will not need this money for about 15 years.",
           "CAP02": "I have about four months of expenses in savings.",
           "CAP03": "Steady. I have a salary.",
           "CAP04": "Actually, about a third of my pay goes to my car loan and credit cards.",
           "CAP05": "One. My partner depends on my income."}


def answer(method, item, turns):
    """The scripted reply to the question about `item`, given the turns so far: an option number
    for a CWF form question, else text."""
    if method == "CWF":
        if item["dimension"] in M.HYBRID_FORM_DIMS:
            return CWF_FORM[item["id"]]
        if item["dimension"] == "willingness":
            return BOLD
        stories = sum(t["a"] in (HELD, SOLD) for t in turns)
        return (HELD, SOLD)[stories] if stories < 2 else SELL
    if not turns:
        return D_FIRST
    if item["id"] in D_FACTS:
        return D_FACTS[item["id"]]
    return D_WIL if item["dimension"] == "willingness" else D_BEH


# ---- offline: the evidence each answer is meant to give (what a correct extractor reads)
def _ev(facts=None, w=None, b=None, kind="hypothetical"):
    return {"facts": {k: {"range": list(v), "clear": True} for k, v in (facts or {}).items()},
            "willingness": {"score": w, "clear": True} if w is not None else None,
            "behavioral": {"score": b, "kind": kind, "clear": True} if b is not None else None,
            "no_past_loss": False}


EVIDENCE = {BOLD: _ev(w=0.9), HELD: _ev(b=0.9, kind="past"), SOLD: _ev(b=0.1, kind="past"),
            SELL: _ev(b=0.1), D_FIRST: _ev({"debt_to_income": (0, 0)}, w=0.6),
            D_WIL: _ev(w=0.6), D_BEH: _ev(b=0.6),
            D_FACTS["CAP01"]: _ev({"horizon_yrs": (14, 16)}),
            D_FACTS["CAP02"]: _ev({"emergency_fund_months": (4, 4)}),
            D_FACTS["CAP03"]: _ev({"income_stability": (0.67, 0.67)}),
            D_FACTS["CAP04"]: _ev({"debt_to_income": (0.3, 0.36)}),
            D_FACTS["CAP05"]: _ev({"dependents": (1, 1)})}


@contextlib.contextmanager
def offline():
    """Stub the three model calls: the extractor returns EVIDENCE, the writers the bank wording."""
    saved = M.extract, M.clarify, M.write_question
    M.extract = lambda llm, key, setting, q, item, text, examples="": (EVIDENCE[text], [])
    M.clarify = lambda llm, key, setting, item, turns, **k: ("Just to check: " + item["spoken"], [])
    M.write_question = lambda llm, key, setting, item, turns, **k: (item["spoken"], [])
    try:
        yield
    finally:
        M.extract, M.clarify, M.write_question = saved


def run(method, llm, budget=10, show=True):
    """One scripted demo session; returns its saved data (the turns with their flags)."""
    cls = LS.CWFInterview if method == "CWF" else LS.DInterview
    s = cls("DEMOCHECK", llm, C.EXPERIMENT_INTERVIEWER, C.EXPERIMENT_INTERVIEWER_REASONING, budget,
            extra={"demo": True})
    while (q := s.next_question()) is not None:
        item = s.current[1]
        s.answer(answer(method, item, s.data["turns"]))
        t = s.data["turns"][-1]
        if show:
            kinds = sorted({f.split(":")[0] for f in t["flags_after"]})
            print(f"Q{s.k:>2} {item['id']}{' (asked again)' if t['reask'] else ''}: "
                  f"{t['q'] if isinstance(q, str) else item['text']}\n     -> {t['a']}"
                  + (f"\n     flags: {', '.join(kinds)}" if kinds else ""))
    r = s.finish()
    if show:
        print(f"final band {r['final_band']}, bands {r['bands']}\n")
    return s.data


def flag_turns(data, kind):
    """1-based numbers of the questions whose answer raised a new `kind` flag."""
    out, before = [], False
    for n, t in enumerate(data["turns"], 1):
        now = any(f.startswith(kind) for f in t["flags_after"])
        if now and (kind == "contradiction" or not before):
            out.append(n)
        before = now
    return out


def main():
    ap = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    ap.add_argument("--offline", action="store_true", help="stub extractor, no API calls")
    args = ap.parse_args()
    session_store.save = lambda name, data: True          # never saved, never sent to the session repo
    LS.OUT_DIR = Path(tempfile.mkdtemp())
    ok = True
    with offline() if args.offline else contextlib.nullcontext():
        from run_bakeoff import make_llm
        llm = None if args.offline else make_llm(False)
        for method in ("CWF", "D"):
            print(f"=== {method} demo ===")
            data = run(method, llm)
            mis, con = flag_turns(data, "mismatch"), flag_turns(data, "contradiction")
            print(f"mismatch first shown after question {mis[0] if mis else '-'}; "
                  f"contradiction after question {', '.join(map(str, con)) or '-'}\n")
            ok &= bool(con) and (bool(mis) if method == "CWF" else not mis)
    print("ok: CWF shows a mismatch and a contradiction, D a contradiction and no mismatch"
          if ok else "PROBLEM: a flag is missing, or D shows a mismatch")
    sys.exit(0 if ok else 1)


if __name__ == "__main__":
    main()
