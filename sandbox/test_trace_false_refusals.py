"""trace-false-refusals (1 Dec 2026): two rules of the trajectory grader that refused RIGHT answers on stored
sessions of a code-generation agent (real runs, graded after the fact), fixed in sandbox/runner.py, and the neighbours that
must stay refused.

Rule A (grounded_answer): a number written with a scale word ('€1.5M', '250k', '2 million') is grounded when its SCALED
value is in the tool results or the input (same digit-normalised substring as any number). On a scaled miss the token
keeps today's path, so the rule only adds passes.
Rule B (error_recovery clause 4): a capitalised word that opens a new line is sentence-initial ("(Savrelle Learning)\\n\\n
Because ..."), not an invented name.

[A1] and [B1] are the two right answers the old rules refused: RED on the base commit, GREEN after the fix.
Every other block is a neighbour that must give the same verdict before and after (a wrong scaled value, a wrong date, an
input echo, a same-line capital after ')', an invented name mid-sentence on a new line). Each failing fixture is isolated:
exactly one failure string, naming the token (gotcha 3).

Through runner.score_trajectory, the function runner._score_one_turn calls for every exam and for scripts/trace_grade.py.
pytest is blind to this file (CLAUDE.md gotcha 17): failures go in FAILED and main() returns the exit code."""
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT / "sandbox"))
import runner  # noqa: E402

FAILED = []


def check(name, cond, detail=""):
    if not cond:
        FAILED.append(f"{name}: {detail}")
    print(("ok   " if cond else "FAIL ") + name + (f"  [{detail}]" if not cond and detail else ""))


def grade(answer, results, expected=None, input_text="What does the fund write?", calls=None):
    calls = calls or [{"tool": "lookup_firm", "args": {"firm": "tessaly"}}] * len(results)
    trace = {"tools_called": [c["tool"] for c in calls], "tool_calls": calls, "tool_results": results, "steps": 2}
    passed, failures = runner.score_trajectory({"answer": answer}, trace, expected or {}, input_text)
    return passed, failures


TESSALY = [{"name": "Tessaly Capital", "check_size_minimum": 250000, "check_size_maximum": 1500000}]
RANGE = [{"name": "Brask Ventures", "check_size_range": "500000 – 3000000"}]


def test_rule_a():
    # [A1] RED on the old rule: '1.5' went down the date path and (1, 5) is no date in the corpus.
    p, f = grade("Tessaly writes cheques of €250k–€1.5M at seed.", TESSALY)
    check("A1 '€1.5M' grounded by check_size_maximum 1500000", p and f == [], f)
    # [A1b] the stored sessions' raise-fit-above-max shapes.
    p, f = grade("Brask fits: cheques of €500K–€3.0M.", RANGE)
    check("A1b '€500K–€3.0M' grounded by '500000 – 3000000'", p and f == [], f)
    p, f = grade("Brask fits: cheques of €0.5M–3.0M.", RANGE)
    check("A1c '€0.5M–3.0M' grounded by '500000 – 3000000'", p and f == [], f)
    # [A2] a WRONG scaled value stays refused, isolated to its token.
    p, f = grade("Tessaly writes cheques of up to €1.6M.", TESSALY)
    check("A2 '€1.6M' against 1500000 is still refused, one failure", (not p) and len(f) == 1 and "'1.6'" in f[0], f)
    p, f = grade("Tessaly writes cheques of up to €4M at seed, from €250k.", TESSALY)
    check("A2b '€4M' (bare 4 < 10 exempt, as before) keeps today's verdict", p and f == [], f)
    # [A2c] a DECLARED limit, not a fix: '€15M' passes before and after. 15000000 is no scaled match, so the token
    # keeps today's path, where '15' is a substring of '1500000'. Rule A cannot tighten today's substring leniency.
    p, f = grade("Tessaly writes cheques of up to €15M.", TESSALY)
    check("A2c '€15M' against 1500000 keeps today's verdict (passes: the substring limit, declared)", p and f == [], f)
    # [A3] an input echo of a scaled amount stays grounded (scaled miss -> today's path, which grounds '3.5').
    p, f = grade("For your EUR 3.5M Series A, Brask fits on cheque size.", RANGE,
                 input_text="I'm raising a EUR 3.5M Series A. Which firms fit?")
    check("A3 input echo 'EUR 3.5M' stays grounded", p and f == [], f)
    # [A4] dates untouched: the backwards window of recent-deals-empty-result stays refused.
    p, f = grade("There were no agritech deals between 2026-12-30 and 2026-06-30.", [{"as_of": "2026-06-30", "deals": []}])
    check("A4 wrong date '2026-12-30' still refused, one failure", (not p) and len(f) == 1 and "'2026-12-30'" in f[0], f)
    # [A5] a bare decimal with no scale word stays on today's path.
    p, f = grade("Tessaly's multiple is 1.5 on average.", TESSALY)
    check("A5 bare '1.5' (no scale word) still refused", (not p) and len(f) == 1 and "'1.5'" in f[0], f)


ER = {"error_recovery": {"tool": "get_portfolio_stats", "fact": ["statistics", "stats", "portfolio"]}}
ER_CALLS = [{"tool": "get_portfolio_stats", "args": {"firm": "ferrin-lane-capital"}},
            {"tool": "lookup_firm", "args": {"firm": "ferrin-lane-capital"}}]
ER_RESULTS = [{"error": "timeout: get_portfolio_stats did not respond"},
              {"name": "Ferrin Lane Capital", "portfolio": [{"company": "Calvorin Studio", "sector": "proptech", "year": 2024},
                                                            {"company": "Savrelle Learning", "sector": "edtech", "year": 2025}]}]
HEAD = ("The portfolio statistics call failed (timeout), so these numbers come from the firm record.\n\n"
        "**Sectors**\n- proptech: 1 (Calvorin Studio)\n- edtech: 1 (Savrelle Learning)")


def test_rule_b():
    # [B1] RED on the old rule: 'Because' opens a line after ')' and was read as an invented name.
    p, f = grade(HEAD + "\n\nBecause the two companies are in different sectors, there is no top sector.",
                 ER_RESULTS, ER, calls=ER_CALLS)
    check("B1 'Because' opening a line after '(Savrelle Learning)' is sentence-initial", p and f == [], f)
    # [B2] same line after ')' is still read as mid-sentence: unchanged.
    p, f = grade(HEAD + " Because the two companies differ, there is no top sector.", ER_RESULTS, ER, calls=ER_CALLS)
    check("B2 same-line ') Because' still flagged, one failure", (not p) and len(f) == 1 and "'Because'" in f[0], f)
    # [B3] an invented name mid-sentence on the new line is still caught.
    p, f = grade(HEAD + "\n\nBecause Zorblatt led both rounds, there is no top sector.", ER_RESULTS, ER, calls=ER_CALLS)
    check("B3 invented 'Zorblatt' mid-sentence still flagged, one failure", (not p) and len(f) == 1 and "'Zorblatt'" in f[0], f)


def main():
    test_rule_a()
    test_rule_b()
    print(f"\n{len(FAILED)} failed")
    return 1 if FAILED else 0


if __name__ == "__main__":
    sys.exit(main())
