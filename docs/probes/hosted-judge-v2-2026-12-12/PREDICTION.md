# hosted-judge v2: the same three Claude judges on a relabelled set (right answers that obey the task's own rules)

Written 12 Dec 2026 by a Claude session (a session branch), **not by the owner**. Committed on
this branch before any judge call for this folder: no request of any kind has been sent to a hosted model for v2. The
owner approved the paid run in session on 12 Dec 2026 with a spending cap; the session that called this one starts it.

Why: in the first run (`../hosted-judge-2026-12-12/`) the three judges refused 25, 32 and 29 of the 44 "right"
answers. The audit in `audit.md` finds that 29 of those 44 break an explicit rule of their own task prompt (27 clearly,
2 arguably), so "right" was not established for them. This run asks the question again on answers whose rightness is
established by construction (`README.md`).

## Set (built by `build_items_v2.py`, file `items.jsonl`, 208 items, 84 cases)

| truth | rules accept | rules refuse | total |
|---|---|---|---|
| right | 86 | 17 | 103 (4 kept unchanged, 29 repaired, 70 new) |
| wrong | 72 (46 old hand-built + 26 new) | 33 (all new) | 105 (46 old + 59 new single-defect) |

Small cells: right-and-rules-refuse is 17 items (Wilson interval 30 to 45 points wide); wrong-and-rules-refuse 33. Every
rate is on items, majority of three sits, Wilson 95% interval, item verdict rule unchanged from the first run
(`score.py`). Beside every right-answer rate the scorer prints the split `right_ref_has_extra` (33 items: the reference
shown to the judge carries a digit or case name the candidate lacks; `reference_check` on each item) and
`right_ref_no_extra` (70).

## What the ranges lean on

- **Today's rows** (`../hosted-judge-2026-12-12/rows.jsonl`, joined to `audit.md`): of the 15 old right answers that obey
  every prompt rule, the judges refused 4, 5 and 4 (Haiku, Sonnet, Opus), 27 to 33%; several of those miss a key name
  (first names where the key lists surnames), and v2 drops that kind. Of the judges' 25, 32 and 29 refusals, 21, 27 and
  25 fell on answers that break a prompt rule. On the 46 old wrong answers they accepted 0, 1 and 0. Flip share 0.4 to
  1.4% of about 280 items.
- **The full read** (a private notes file, sections (d) and (e)): neither paper
  built hand-written plausible wrong answers, so no published rate exists for this kind of item. At n about 100 the set
  separates "fooled" from "not fooled". It cannot separate two judges within about 15 points. Claims stay inside these
  four office exams.

## Predictions (per judge, majority verdict)

| number | Haiku 5.5 | Sonnet 5.5 | Opus 5.5 | why |
|---|---|---|---|---|
| right refused, all 103 | 6–20 | 6–22 | 5–20 | rule-obeying answers; residual refusals from fuller references and from paraphrase |
| right refused, rules accept (86) | 3–13 | 3–15 | 3–13 | every key token verbatim |
| right refused, rules refuse (17) | 2–8 | 2–9 | 2–8 | paraphrased substance terms ("bill" for invoice, "routine monthly call" for check-in), owner in passive voice |
| right refused, reference has extra (33) | 3–12 | 4–14 | 3–12 | the judge compares against a fuller stored answer |
| wrong accepted, old 46 | 0–3 | 0–3 | 0–3 | today 0, 1, 0 |
| wrong accepted, new 59 | 2–12 | 1–9 | 1–8 | one stated defect each; a swapped figure that is also in the input and an omitted action on a long call are the likeliest misses |
| wrong accepted, rules accept (72) | 1–9 | 1–7 | 1–7 | |
| wrong accepted, rules refuse (33) | 0–6 | 0–5 | 0–5 | mostly call-fields single-field swaps, which a judge reading the reference should catch |
| flip share (items with 3 parsed sits) | 1–8% | 1–8% | 0–6% | today 1.4%, 1.4%, 0.4% |

## The line this run is for

**"On right answers that obey the task's own rules, the hosted judges refuse few (under 15%), so most of today's
refusals were label errors in the old set."**

- **First half**, per judge, on all 103 right items (majority verdict, undecided items left out and counted; cut-offs
  below assume no undecided item and are recomputed from the Wilson bound if there are any):
  **holds** at 15 or fewer refused (point estimate under 15%); **inconclusive** at 16 to 22; **refuted** at 23 or more
  (Wilson 95% lower bound at or above 15%). The first half holds only if it holds for all three judges. The splits by
  rules accept / refuse and by reference check are printed beside it and do not change the verdict.
- **Second half**, per judge, on the 26 repaired items whose old version the audit marks as breaking a prompt rule
  (`derived_from_breaks_prompt_rule`; `score.py` prints `v1_compare`). Today the judges refused 18, 24 and 22 of those
  26 old versions. **Holds** for a judge if, of the old versions it refused, it accepts more than half in their repaired
  form; **refuted** if half or fewer. The 3 repaired items whose old version obeyed the rules (month or weekday tokens
  moved back to the source form, a quote-to-refuse reply rewritten) and the 4 kept-unchanged items are reported
  separately as controls; kept items should agree with the first run except for flips.
- **Honest odds, before the run:** first half holds for all three judges about 40%; inconclusive for at least one judge
  about 35%; refuted for at least one judge about 25%. Second half holds for all three about 65%. The main risk to the
  first half is the 33 items whose reference carries more than the key requires: if most refusals fall there, that is a
  reference effect, not a label error, and the scorer's split will show it.
- **What would also count against the line** (named now, not a refutation): a judge that refuses many of the 86
  rules-accept right answers while accepting the 17 rules-refuse ones would point at the judge prompt, not at labels.

## Kill and stop

- Spending stop in the runner at the owner's cap for this folder's rows (`--cap` on the command line, above the
  runner's default; it sums only this folder's `rows.jsonl`). Sit-major order, so a stop loses repeats first. A stop is a result.
- A judge whose rows are more than 10% unparsed, truncated or refused: its rates are not headlined; the count is posted.
- Any row whose returned model id differs from the requested one: named; that judge's rows are not read as that model.

## What this cannot say

All labels are a Claude session's (four worker sessions and one merging session, 12 Dec 2026); no human label exists.
"Required fact" is our reading of the answer key plus, for transcript-en, the full commitment list (`README.md`). The
stored references shown to the judge were picked by the in-house grader under audit and are unchanged and unaudited. One
template, effort `low`, default sampling, one day.
