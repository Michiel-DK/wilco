# finance-sign-check: the parent's numeric check, corrected for its own misses, against the same 4,500 judge calls

> **For:** the operator, who asked for the parent probe (`../finance-third-judge-2026-11-27/`, PR #272) on 27 Nov 2026 so an article can
> carry a number of ours from a public benchmark. Nobody asked for a new deliverable: this file corrects a figure the parent posted. It is
> the lab result, not the article. Reader question B2: when it is wrong, do the checks catch it before a person
> sees it? No model was called and no key was used: everything below is counted from the released grade files.
>
> **EVIDENCE CELL:** the frozen check v2 (`numcheck2.py`, committed with the prediction in `6f1e5f0`) against each judge's
> `final_answer_correct` on all 1,500 released runs (Table 2, v2 columns), and the labels on the first 30 v2 overturns (Table 4, first column).
>
> **Not evidence:** the post-hoc per-question labels (Table 4, right columns, Table 3's label column: written after the counts by the same
> Claude session); v1's columns (the parent's frozen check, re-run only as the guard on the join).

## What came out, in plain words

- **The corrected check overturns 1.98% of the judges' calls (89 of 4,500**; bootstrap over questions [0.38%, 4.02%]), down from the
  parent's 5.33%. That is between the decider's two lines (under 1%, or 2% or more): **in between**. The second line also needs most of the
  first 30 overturns to be the judges' fault, and they are not (see below), so the line does not stand as written on either branch.
- **Most of what remains is still the check's own fault.** Of the first 30 v2 overturns (fixed order, no picking): the check is wrong in 24, the judge in 5, the reference in 1. Over all 89, read per question after the counts: the check is wrong in 63 calls on two
  questions (1.40% of calls), the judges are wrong in 16 calls (0.36% of calls) on six questions, and the reference in 10 on two.
  The parent's post-hoc read put the check's own misses at 107 calls (2.38%) on six questions. Under v2, 72 of those calls are no
  longer overturns. 35 remain on two of the six questions: 27 calls on Yum, which we still read as the check's fault, and 8 calls on
  `bf-c40881c993` (Chipotle), which we now read as an ambiguous reference. v2 also creates 36 new misses.
- **The two places v2 is still wrong.** 36 calls on `bf-de888bed80` are new: the reference carries a third figure, "Total: 28.6%
  (Rounding)", that the query does not ask for and the rubric does not score, and v2's "every number must be present" rule demands it.
  The answers give the two asked figures (12.7% and 16.0%) and all three judges are right. 27 calls on `bf-dfbfada14f` (Yum) stay: the key
  is the input share price, $157.36, and the answers quote it as an input ("closing share price: $157.36", "from $157.36 to approximately
  $137.19") before concluding something else. v2's "not in passing" clause, written before any answer was read, does not catch either
  wording: a label before the figure is not looked at, and "approximately" breaks the from-to pattern. A presence check cannot grade a key
  that is also an input.
- **What the judges get wrong, with v2's help:** 16 calls, 0.36% of calls [0.07%, 0.73%], on six questions. They accept one of two
  asked figures, a figure one rounding step off the rubric's precision, a wrong YTD figure beside two right implied ones (Porsche,
  7 calls on `bf-fdfa344920`), or template junk. That is the parent's "judge lenient" class, and v2 finds fewer of those calls than the parent's
  52 (1.16%). The parent's 43 Porsche calls fall to 7 because v2 asks for all three of the reference's figures.
- **Direction:** 54 C≠ against 35 I=, now mostly C≠ (judge correct, a number absent), as predicted. The parent had 71 C≠ against 169 I=.

## Roku: the cost of the fix, as pre-registered

On `bf-0e2b33b21b` (Roku) the parent found that the key's sign ("102 bps" uplift) contradicts the rubric's own input figures. v1 flagged
it only because it ignores sign. Under v2, **80 of the 81 Roku calls** are agreement: the judges say incorrect and v2 says no match,
because v2 keeps the sign and the models answer "-102". A sign-aware check cannot see a sign-wrong key. The parent's disagreement was
the finding, and v2 gives it up. One v1 overturn on Roku stays an overturn: an answer reading just "-102", which the Gemini judge
credits and neither check reads as bps. The sub-prediction "all 81 become agreement" is **refuted by one call**. The two Roku calls
v2 does overturn are both the Gemini judge crediting a sign-correct answer ("102 bps decline", "-102"). That judge is right on the
rubric's inputs, and the check follows the wrong key.

So the two checks see different things. v1 lets a wrong sign through, which is how it caught a wrong key: all three judges agreed with
that key. v2 is strict on sign and loses that signal. Neither one alone catches both the judges' leniency and the key's error.

## Prediction against result

| pre-registered | guess | result | verdict |
|---|---|---|---|
| references v2 parses in full | 50 of 50 (observed before the commit) | 50 of 50 | held (not a guess: seen on the references) |
| kill: fewer than 40 of 50 parse | - | 50 of 50 | not fired |
| kill: parent's `check.py` not green | - | green (OK) before the count | not fired |
| v1 through the copied join reproduces the parent's Table 3 | must | yes, 71 C≠ and 169 I= | held |
| v2 overturn rate, pooled | 1.0% to 2.5%, point 1.4% | 1.98% | **held in range**, above the point |
| the mechanism behind the point | the 107 check misses go, the 52 lenient stay | 72 of the 107 go, 36 new check misses appear, 16 judge-wrong remain | **refuted** in mechanism |
| direction | mostly C≠ | 54 C≠ against 35 I= | held |
| Roku: all 81 calls become agreement | 81 | 80 | **refuted by one call** |
| first 30: the judge wrong in fifteen or more, the check in five or fewer | as stated | judge 5, check 24 | **refuted** |
| decider | - | 1.98%, and 5 of 30 the judges' fault | **in between** |

## The decider, read

The brief's two lines: under 1% overturned, judges alone are enough on number answers and "comes before" goes; 2% or more with most of
the first 30 the judges' fault, the line stands with the corrected figure. v2 lands at 1.98%. Its first 30 are mostly the check's
fault: 24 of 30 on two questions. Neither branch fires. The v2 interval [0.38%, 4.02%] covers both the 1% and the 2% line, and 89
overturns is 1 call short of 2.00% (90 of 4,500): the verdict sits on the edge of the second line and fails it on the first-30 clause
as well. On these files, the overturn rate of a short numeric check against three
frontier judges is mostly a measure of the check. Each version fixes some of its own misses and adds others (v1: 107 calls by the
parent's read; v2: 63 by ours). The judges' own errors that a check surfaces stay small: 0.36% of calls under v2 (post-hoc) and 1.16%
under v1 (the parent's post-hoc read, 43 of its 52 on one question). What the checks did find that the judges missed is one wrong key,
and only the sign-blind v1 found it.

This was the operator's call. Recommendation: drop "comes before" from the audit-offer line, and do not cite 5.33% or 1.98% as the judges'
error rate. Both are mostly the check's own misses. What the probe supports is narrower: a rule check beside the judges surfaced a key
that all three judges followed. The operator took the recommendation: "comes before" is dropped, the line reads "a rule check beside the judges surfaced a
wrong key all three judges followed", and no overturn rate is cited as the judges' error.

## Tables


<!-- BEGIN GENERATED (check2.py --render) -->**Table 1. Parse** (revision `139d5a18fe3a`)

| what | count |
|---|---|
| references v2 reads in full (every digit in a value or a skipped label, year or tag) | 50 of 50 |
| references holding more than one number | 17 |
| reference numbers v2 must find, all questions | 85 |
| kill line (fewer than 40 of 50) fired | no |
| v1 through this lane's join reproduces the parent's Table 3 | yes |

**Table 2. v1 against v2, the same 4,500 judge calls**

| judge | calls | judge says correct | v1 match | v1 C≠ | v1 I= | v1 overturned | v2 match | v2 C≠ | v2 I= | v2 overturned |
|---|---|---|---|---|---|---|---|---|---|---|
| Gemini 3.1 Pro | 1,500 | 502 | 531 | 26 | 55 | 5.40% | 492 | 20 | 10 | 2.00% |
| Claude Opus 4.7 | 1,500 | 501 | 531 | 27 | 57 | 5.60% | 492 | 20 | 11 | 2.07% |
| GPT-5.5 | 1,500 | 492 | 531 | 18 | 57 | 5.00% | 492 | 14 | 14 | 1.87% |
| **pooled** | **4,500** | | | **71** | **169** | **5.33%** [1.62%, 10.27%] | | **54** | **35** | **1.98%** [0.38%, 4.02%] |

Overturns, pooled: v1 240, v2 89. Intervals: bootstrap over the 50 questions, 2,000 resamples, seed 20261128. Runs v2 matches: 492 of 1,500 (v1 531); runs that went from match to no match: 59, from no match to match: 20. Questions holding an overturn: v1 13, v2 10 (1 new under v2). v2 C≠ calls whose answer holds no number: 1.

**Table 3. Overturns per question, v1 against v2** (every question with an overturn under either; label = the parent's post-hoc label for v1, ours for v2)

| question | v1 | parent's label | v2 | our label |
|---|---|---|---|---|
| `bf-0e2b33b21b` | 81 | reference_wrong | 2 | reference_ambiguous_or_wrong |
| `bf-dfbfada14f` | 27 | check_wrong | 27 | check_wrong |
| `bf-fdfa344920` | 43 | judge_lenient | 7 | judge_wrong |
| `bf-f6817f623b` | 39 | check_wrong | 0 | – |
| `bf-de888bed80` | 0 | – | 36 | check_wrong |
| `bf-c40881c993` | 20 | check_wrong | 8 | reference_ambiguous_or_wrong |
| `bf-b0926059cd` | 9 | check_wrong | 0 | – |
| `bf-66ccc5d04a` | 3 | judge_lenient | 3 | judge_wrong |
| `bf-8ccf07aa37` | 6 | check_wrong | 0 | – |
| `bf-d1228a30ce` | 6 | check_wrong | 0 | – |
| `bf-ea4ca2ff65` | 3 | judge_lenient | 3 | judge_wrong |
| `bf-a838bf1b8e` | 1 | judge_lenient | 1 | judge_wrong |
| `bf-dc4465e435` | 1 | judge_lenient | 1 | judge_wrong |
| `bf-fcb94dc80c` | 1 | judge_lenient | 1 | judge_wrong |

**Table 4. Who is right under v2**

| label | first 30 overturns (pre-registered) | all v2 overturns by question (post-hoc): calls | share of the 4,500 calls | questions |
|---|---|---|---|---|
| the check is wrong | 24 | 63 | 1.40% | 2 |
| the judge is wrong | 5 | 16 | 0.36% | 6 |
| the reference is ambiguous or wrong | 1 | 10 | 0.22% | 2 |

Judge-wrong calls by judge: Gemini 6, Opus 8, GPT-5.5 2; pooled 0.36% of calls [0.07%, 0.73%]. Of the first 30, 9 carry a label from the parent (by key or by question); the parent's label agrees with ours on 9 of them.

**Roku (`bf-0e2b33b21b`).** 30 runs, 90 calls; judges say correct in 2. Runs that match: v1 27, v2 0. Overturns: v1 81, v2 2; of the v1 overturns, 80 are agreement under v2.
<!-- END GENERATED -->


v1's interval above ([1.62%, 10.27%]) differs from the parent's ([1.60%, 9.89%]) only because this lane draws its resamples with seed
20261128, not 20261127. The v1 counts are identical.

## Examples (short excerpts only; each with its question id)

1. `bf-de888bed80` (Goosehead, growth attribution). Reference "PIF: 12.7% / Avg. TWP / PIF: 16.0% / Total: 28.6% (Rounding)". Answer
   (Qwen 3.6 27B, trial 0): "PIF growth: 12.7%, Average TWP per policy growth: 16.0%". All three judges: correct. v2: no match (28.6% absent).
   Label: the check is wrong. The query asks for the two aspects only.
2. `bf-dfbfada14f` (Yum spin-off). Reference "$157.36" (the rubric: value neutral). Answer (GPT-5.5, trial 1): "fall by about $20.17 per
   share, from $157.36 to approximately $137.19". All three judges: incorrect. v2: match ("approximately" breaks the from-to pattern).
   Label: the check is wrong.
3. `bf-c40881c993` (Chipotle). Reference "$12,300.9 million"; the rubric asks for $12,300.90 million to the cent. Answer (Qwen 3.6 27B,
   trial 0): "$12,300,882,930.76". Gemini and Opus: correct; GPT-5.5: incorrect. v2: match at the printed precision. Label: the reference
   is ambiguous (the key and the rubric print different precisions).
4. `bf-0e2b33b21b` (Roku). Reference "102 bps". Answer (GPT-5.5, trial 1): "102 bps decline". Gemini: correct; Opus and GPT-5.5:
   incorrect. v2: no match (a decline is negative). Label: the reference is wrong (the parent's read of the rubric's inputs).
5. `bf-fdfa344920` (Porsche). The reference's YTD figure is 49,090. Answer (Gemini 3 Flash, trial 2): 65,080 YTD, plus the two implied
   figures. Gemini and Opus: correct. v2: no match. Label: the judge is wrong (lenient on one of three asked figures).
6. `bf-66ccc5d04a` (Goodyear). Reference "3.69%". Answer (Gemini 3 Flash, trial 1): "3.7%". GPT-5.5: correct. v2: no match at two
   decimals. Label: the judge is wrong (the rubric asks two decimals).
7. `bf-fcb94dc80c`. Reference "$259,749.2 thousand". Answer (GPT-5.4 Mini, trial 2): "$259.7 million". Opus: correct. v2: no match.
   Label: the judge is wrong (lenient on precision).
8. `bf-a838bf1b8e` (top-10 YTD returns). One of ten figures off: 250.17% against 250.28%. Gemini: correct. v2: no match. Label: the judge
   is wrong.

## What this cannot say

- 50 public questions of 928; three LLM judges; no human grade per run.
- v2 was written after the parent's read of the overturns, so its fixes are fit to those 13 questions. It still missed on one of them
  (Yum) and created a new miss on a question the parent never saw (`bf-de888bed80`). A third version fit to these two would be fit
  to the data, and would need fresh questions to mean anything.
- The labels are a Claude session's (Opus 5.5), not a finance expert's, and the labeller is of the same model family as one of the three
  judges (Claude Opus 4.7). The post-hoc labels were written after the counts. Of the first 30, 9 carry a parent label, and all 9 agree with ours.
- The judges read the question, the trace, the reference and the rubric; the check reads the final answer and the reference only. A
  numeric match is not a correct analysis.
- Nothing here is about our own flows or exams. Our judge-against-key work (κ near zero over 4,244 decisions) used other judges, other
  tasks and no numeric references.

## Method, in one paragraph

The parent's `fetch.py` downloads `big_finance_subset.jsonl` and the 30 files under `grades/` at revision `139d5a18fe3a` into the
git-ignored `.cache/finance-third-judge/`, and checks each file against the parent's `SHA256SUMS` (31 of 31). The parent's `check.py` printed OK
before anything new was counted. `analyze2.py` imports the parent's `load()` unchanged (the join on model file, `question_id`,
`trial_idx`), re-runs the parent's frozen v1 through it (identical to its Table 3), then runs `numcheck2.py` on each run's final answer.
The answer text is identical across the three judge files. `numcheck2.py` is the blob committed in `6f1e5f0`, with the prediction and
before any answer was counted under it. `check2.py` checks that blob, re-runs everything, re-renders the tables and fails on any drift.
Intervals: bootstrap over the 50 questions, 2,000 resamples, seed 20261128, 95% percentile.

## Attribution

Data: BigFinanceBench public release by Rogo, `https://huggingface.co/datasets/RogoAI/big-finance-benchmark` (revision `139d5a18fe3a`),
Wang et al., arXiv 2606.03829, licensed CC BY 4.0 (`https://creativecommons.org/licenses/by/4.0/`; "The released annotations are distributed
under CC BY 4.0"). Changes made: the grades were reduced to derived counts and tables, and the excerpts above are shortened. The paper adds
that the subset is "available for academic research". Only derived counts, tables and the short excerpts above are committed here; no
question text, trace or canary file. The card marks the data `evaluation-only` / `do-not-train`: nothing here was trained, tuned or
prompted on it.
