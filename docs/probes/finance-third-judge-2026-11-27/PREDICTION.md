---
origin: {"kind": "paper", "url": "https://arxiv.org/abs/2606.03829", "label": "BigFinanceBench (Wang et al., 2 Jun 2026) and its public release RogoAI/big-finance-benchmark; found in a private research note (data only)"}
reader_question: B2 (When it is wrong, do the checks catch it before a person sees it?)
decider: operator. Does the audit offer say "a rule check comes before a judge on answers that are numbers", with a number from outside our own exams?
flips_when: the numeric check overturns under 1% of the judges' calls (then judges are enough on this kind of answer and the line is dropped)
queued_by: week-fill-scope-2026-11-27
level: private
---

# finance-third-judge: prediction (committed before any file was counted)

Written 27 Nov 2026 by the scope job's stub and filled in by the lane, before any file was counted. Reader question B2. **For:** the
operator, who asked for this on 27 Nov 2026 to use as a number in an article; the lane writes RESULTS.md, never the article.

**What was seen before this commit:** the paper in full (`docs/literature-2026-11-27.md`, row 14, [F]); the dataset card; the file
list with sizes at revision `139d5a18fe3ae3203332e1ffd173dfd525e96e31`; the field names of ONE grade record
(`grades/gemma4-31b.grades.gpt55.jsonl`, first line: `question_id, trial_idx, model, judge, final_answer, reference_answer,
final_answer_correct, rubric_lines[text, points, earned, judge_explanation], rubric_points_earned/possible, rubric_lines_earned/possible,
judge_*tokens, judge_cost_usd`, plus canary fields). No count, no model answer, no reference answer besides that record's one.

## Literature this leans on ([F] rows only)

- Row 14 (2606.03829), Fig. 11: Gemini–Opus κ per model 0.952–0.973 on final-answer correctness (928 × 3). Used as the anchor below.
- Row 14, App. I: Opus-judge minus Gemini-judge **rubric** credit +5.3 pp for GPT-5.5 (+1.9 Opus 4.7, +0.9 Sonnet 4.6). That is a
  judge-on-model offset between the two paper judges; it says nothing about a GPT-5.5 judge. It is why the family offset is guessed
  at all, and why it is computed on rubric credit too. No stub number is changed from a row.
- Row 14, App. B: reference answers are "currencies, multiples, percentages, or basis points with units and rounding rules stated
  explicitly". That is why the parse guess stays at 40 or more of 50.

## Units

- A **run** is (evaluated model, `question_id`, `trial_idx`). A **grade record** is a run × a judge. The paper says 1,500 traces, so
  50 × 10 × 3 = 1,500 runs and 4,500 grade records are expected. The note's "4,500 graded runs" is set beside both counts.
- The join key is (model file, `question_id`, `trial_idx`). Duplicates and missing (run, judge) pairs are counted and reported first.
  Coverage of the `gpt55` grades against the other two is reported before anything else.
- Every grade record with a boolean `final_answer_correct` counts. Empty or number-free answers stay in: a judge "correct" on an
  answer with no matching number is an overturn (and counted in its own column), a judge "incorrect" on one is agreement.

## (a) The third judge

Cohen's κ on `final_answer_correct` between the GPT-5.5 judge and each of the other two, per evaluated model and pooled, on runs graded by
all three. The order of the 10 models by final-answer accuracy under each single judge, with Kendall **τ-b** between the three orders
(rubric-score orders reported beside it). A **family offset** on final-answer accuracy (primary) and rubric score, macro over questions
(secondary): for each model, `J_gpt55 − mean(J_gemini, J_opus)`; offset = mean of that over `gpt55` and `gpt54mini` minus the mean over
the eight others.

**Anchor (the guard on the join and the κ code):** Gemini–Opus κ recomputed per model on the subset. Guess: every model in 0.85–1.00,
pooled 0.93 or above. If the pooled anchor falls below 0.90, the third-judge numbers are reported as untrusted and the cause is looked for
before anything else.

**Guess (unsure):** κ at or above 0.93 against both, pooled; the orders differ in at most two adjacent places; a family offset under 2
points on final-answer accuracy.

## (b) A numeric check

`numcheck.py` in this folder, committed with this file and frozen: no edit after this commit. Rule, in words: take the reference's **first**
number (years 1900–2100 without a unit, and Q/FY/H period tags, skipped); it matches when **any** number in the model's final answer equals it
after both are put in the reference's units, within half a unit of the reference's last printed decimal. Units: `$ € £` ignored; scale words
k / thousand, m / mm / mn / million, b / bn / billion, t / tn / trillion converted; an unscaled answer number is read in the reference's scale;
`%` kept, a fraction under 1 read as a percent when the reference is a percent, bps divided by 100; `x` (multiples) is a plain number.
Thousands commas stripped; a decimal comma is **not** handled (it reads as a thousands comma or splits the number). Sign ignored (parentheses,
minus, "overstated by"). A reference with no number is **unparsed**.

The "anywhere in the answer" reading is lenient on purpose: "judge says correct and the number is absent everywhere" is strong; "judge says
incorrect and the number is present" can be a model quoting the right figure in passing and concluding otherwise. That is what the
who-is-right labels are for. Exploratory beside it, not a verdict: the same check with the answer's first number only.

Counts: reference answers it parses, of 50. Then per judge: overturns of type **C≠** (judge correct, numbers differ) and **I=** (judge
incorrect, numbers match), as a share of that judge's calls on parsed questions; and pooled over the three judges.

**Guess (unsure):** 40 or more of 50 parse; the check overturns 2 to 6% of calls, mostly C≠.

## Who is right

The first 30 overturned calls in a fixed order (model file, `question_id`, `trial_idx`, judge gemini → opus → gpt55), no picking, each
labelled: **check wrong** (a parse or unit miss), **judge wrong**, or **reference ambiguous**. The labels are a Claude session's (Opus 5.5),
not a finance expert's, and RESULTS.md says so.

## Intervals

Bootstrap over the 50 questions (runs of one question are not independent), 2,000 resamples, seed 20261127, 95% percentile intervals.

## Kill, null, flip

- **Kill:** more than 15 of 50 reference answers do not parse: arm (b) is killed and only (a) is posted.
- **Null:** κ at or above 0.95 against both, no family offset outside its interval, and under 1% overturned: a null result, posted in one paragraph.
- **Flip (the decider's):** the check overturns under 1% of the judges' calls, pooled: judges are enough on this kind of answer, and the
  audit-offer line is dropped.

## Exploratory, not pre-registered as a verdict

Self-judging: the GPT-5.5 judge on GPT-5.5 and the Opus judge on Opus 4.7, each against the other two judges on the same runs. Reported
as a side table only.

## What this cannot say

50 public questions of 928; three LLM judges, and no human grade per run in the release unless the run finds one (`human_workpapers/`
holds two illustrative workbooks by the card); a numeric match is not a correct analysis; nothing about our own flows.
