# finance-third-judge: the third judge and a numeric check on BigFinanceBench's released grades

> **For:** the operator, who asked for this on 27 Nov 2026 so an article can carry a number of ours from a public benchmark. This file
> is the lab result, not the article. Reader question B2: when it is wrong, do the checks catch it before a
> person sees it? No model was called and no key was used: everything below is counted from the released grade files.
>
> **EVIDENCE CELL:** the frozen numeric check (`numcheck.py`, committed with the prediction) against each of the three judges'
> `final_answer_correct`, on all 1,500 released runs (Table 3), and the labels on the first 30 overturns (Table 4, left column).
>
> **Not evidence:** the post-hoc per-question labels (Table 4, right columns: written after the counts, by the same Claude session); the
> exploratory "first number only" and "single-number references" rates; the self-judging side table.

## What came out, in plain words

- **The third judge agrees with the other two almost perfectly.** Pooled κ on final-answer correctness: GPT-5.5 vs Gemini 0.982,
  GPT-5.5 vs Opus 0.977 (Gemini vs Opus 0.984 on the same runs). The three judges order the 10 models identically on final-answer
  accuracy, apart from ties. The GPT-5.5 judge gives the two GPT models no extra credit: the family offset is -0.04 pp. Arm (a) is a
  **null result**.
- **The numeric check overturns 5.33% of the judges' calls** (240 of 4,500; bootstrap over questions [1.60%, 9.89%]). That is above the
  decider's 1% line, so the pre-registered flip does **not** fire. But most of those overturns are the check's fault or the reference's,
  not the judges'. They sit on 13 questions, and three questions hold most of them.
- **Who is right.** Of the first 30 overturns (fixed order): the check is wrong in 6, the judge in 3, the reference in 21. Over all 240,
  read per question after the counts: the check is wrong in 107 calls (6 questions), one reference is wrong in 81 calls (1 question),
  and the judges are lenient in 52 calls (6 questions): **1.16% of calls** [0.07%, 3.13%], of which 43 are on one question.
- **That 1.16% hangs on one label.** Without the Porsche question (`bf-fdfa344920`) the lenient count is 9 calls, 0.20% of calls. Its
  query asks for EVs sold "YTD December 18, 2025" and its rubric reads that as Q3 reporting, so "the judges are lenient" and "the
  reference is ambiguous" are both defensible readings. A Claude session made the call. On the same post-hoc tally the frozen check
  itself was wrong in 107 calls, 2.38% of calls, about twice the judges' 52. What this probe supports is narrower than "a rule check beats
  a judge": the check's disagreements pointed a reader to a wrong key that all three judges had followed.
- **The one wrong reference is the finding worth keeping.** On `bf-0e2b33b21b` (Roku) the reference says "102 bps" of uplift, and the
  rubric's final line agrees with it. But the rubric's own "gross margin" figures, 45.44% and 46.46%, are cost-of-revenue ratios of the
  rubric's own input figures. From those inputs the gross margin
  fell from 54.56% to 53.54%, a change of 102.4 bps downward. The models that answer "-102 bps" are right on the benchmark's own numbers,
  and all three judges mark them wrong (81 calls, 1.80% of all calls). The sign contradicts the rubric's input figures, not its final line. Three judges whose pairwise κ runs from 0.977 to 0.984 agreed with each other and with a key whose
  sign contradicts its own rubric. The check flagged the disagreement only because it ignores sign. A person reading the
  disagreement found the error. ⚠️ Checked against the rubric's arithmetic only, not against Roku's 10-K.

**The audit-offer line, as the operator decided it:** "a rule check beside the judges catches wrong references; judges alone are
enough on correctness". The follow-up probe `finance-sign-check` narrows it further.

**Read the 5.33% with the follow-up.** It is the overturn rate of this probe's first check, which ignores sign and reads loosely;
`finance-sign-check-2026-11-28` corrects that check and gets 1.98%, still mostly the check's own misses. Neither figure is the
judges' error rate, and neither is cited as one.

## Against the note's counts

The scope note counted "4,500 graded runs". The files hold 4,500 grade **records**: 1,500 runs × 3 judges, in 30 grade files, and every
one of the 1,500 runs is graded by all three judges (the `gpt55` grades cover exactly the runs the other two cover). The note's "all 50
reference answers contain a digit, median 11 characters" is confirmed: 50 of 50, median 11.

## Prediction against result

| pre-registered | guess | result | verdict |
|---|---|---|---|
| (a) pooled κ, GPT-5.5 judge vs each other | ≥ 0.93 against both | 0.982 and 0.977 | held |
| (a) model orders | differ in at most two adjacent places | accuracy: identical apart from ties; rubric: the top three reorder (see below) | held |
| (a) family offset, accuracy | under 2 pp | -0.04 pp, interval includes 0 | held |
| anchor: Gemini–Opus κ on the subset | every model 0.85–1.00, pooled ≥ 0.93 | every model ≥ 0.966, pooled 0.984 | held |
| (b) references that parse | 40 or more of 50 | 50 of 50 (17 hold more than one number; the rule reads the first) | held, see the caveat below |
| (b) overturn rate | 2 to 6% | 5.33% | held |
| (b) direction | mostly C≠ (judge correct, number absent) | 71 C≠ against 169 I= | **refuted**: mostly I=, driven by the check's own misses and one wrong reference |
| null | κ ≥ 0.95 both, no offset, under 1% overturned | the first two hold, the third does not | not null as a whole; (a) alone is null |
| kill | more than 15 of 50 references do not parse | 0 do not parse | not fired |

**Caveat on the kill line.** The frozen rule reads the reference's first number, so a reference with several numbers "parses" even when its
first number is not the one asked for (`bf-f6817f623b` starts with "737", the plane model). 17 of 50 references hold more than one number.
Had the prediction said "only single-number references parse", 17 would not parse and the kill line (more than 15) would have fired. On the
33 single-number references alone the check overturns 4.68% of calls. The rule was written before the data were read and is reported
as written.

**Rubric order.** On rubric credit the Gemini judge puts Claude Opus 4.7 first and GPT-5.5 third; the Opus and GPT-5.5 judges put GPT-5.5
first. That is the paper's App. I finding (GPT-5.5 "third on rubric under the Gemini judge alone and first under the Opus judge alone"),
reproduced on the subset: Opus-judge minus Gemini-judge rubric credit for GPT-5.5 is +5.87 pp here against the paper's +5.3 pp.

## Tables

<!-- BEGIN GENERATED (check.py --render) -->**Counts** (revision `139d5a18fe3a`)

| what | count |
|---|---|
| grade files | 30 |
| grade records (run × judge) | 4,500 |
| runs (model × question × trial) | 1,500 |
| runs graded by all three judges | 1,500 |
| runs per evaluated model | 150 |
| questions | 50 |
| runs whose final answer differs between judge files | 0 |
| grade records whose reference differs from the subset file | 0 |
| runs with an empty final answer | 203 |
| references with a digit | 50 of 50 |
| reference length, median characters | 11 |
| references the frozen check parses | 50 of 50 |
| references holding one number / more than one | 33 / 17 |

**Table 1. Cohen's κ on final-answer correctness, per evaluated model** (150 runs each; pooled = all 1,500)

| model | GPT-5.5 vs Gemini | GPT-5.5 vs Opus | Gemini vs Opus (subset) | Gemini vs Opus, paper Fig. 11 (928 × 3) |
|---|---|---|---|---|
| Gemini 3.1 Pro | 1.000 | 1.000 | 1.000 | 0.956 |
| Gemini 3 Flash | 0.967 | 0.967 | 1.000 | 0.961 |
| Gemma 4 31B | 1.000 | 0.982 | 0.982 | 0.973 |
| GLM 5.1 | 1.000 | 1.000 | 1.000 | 0.961 |
| GPT-5.4 Mini | 1.000 | 0.966 | 0.966 | 0.968 |
| GPT-5.5 | 0.973 | 0.987 | 0.987 | 0.958 |
| Kimi K2.6 | 0.937 | 0.937 | 0.969 | 0.963 |
| Claude Opus 4.7 | 0.973 | 1.000 | 0.973 | 0.952 |
| Qwen 3.6 27B | 0.985 | 0.954 | 0.970 | 0.967 |
| Claude Sonnet 4.6 | 0.986 | 0.958 | 0.972 | 0.952 |
| **pooled** | **0.982** [0.963, 0.996] | **0.977** [0.953, 0.994] | **0.984** [0.969, 0.994] | 0.952–0.973 |

Raw agreement, pooled: GPT-5.5–Gemini 99.20%, GPT-5.5–Opus 99.00%, Gemini–Opus 99.27%.

**Table 2. Final-answer accuracy and rubric score per judge** (trials averaged within question, macro over the 50)

| model | acc. Gemini | acc. Opus | acc. GPT-5.5 | rubric Gemini | rubric Opus | rubric GPT-5.5 | GPT-5.5 judge − mean of other two, acc. (pp) | same, rubric (pp) |
|---|---|---|---|---|---|---|---|---|
| Gemini 3.1 Pro | 34.0% | 34.0% | 34.0% | 36.3% | 44.7% | 38.2% | +0.00 | -2.30 |
| Gemini 3 Flash | 28.0% | 28.0% | 28.0% | 43.1% | 42.6% | 43.9% | +0.00 | +1.02 |
| Gemma 4 31B | 24.0% | 24.7% | 24.0% | 35.3% | 38.0% | 35.7% | -0.33 | -0.97 |
| GLM 5.1 | 40.7% | 40.7% | 40.7% | 53.6% | 55.4% | 53.8% | +0.00 | -0.70 |
| GPT-5.4 Mini | 10.7% | 11.3% | 10.7% | 21.8% | 24.8% | 23.9% | -0.33 | +0.63 |
| GPT-5.5 | 46.0% | 45.3% | 44.7% | 56.7% | 62.5% | 58.3% | -1.00 | -1.35 |
| Kimi K2.6 | 32.0% | 32.0% | 29.3% | 45.6% | 47.2% | 45.7% | -2.67 | -0.67 |
| Claude Opus 4.7 | 46.0% | 44.7% | 44.7% | 57.7% | 59.1% | 57.5% | -0.67 | -0.92 |
| Qwen 3.6 27B | 32.7% | 32.7% | 32.0% | 47.1% | 48.6% | 47.0% | -0.67 | -0.83 |
| Claude Sonnet 4.6 | 40.7% | 40.7% | 40.0% | 57.5% | 58.9% | 57.3% | -0.67 | -0.85 |

Family offset (GPT models minus the eight others): accuracy **-0.04 pp** [-0.79, +0.88], rubric **+0.42 pp** [-0.90, +1.74].

Kendall τ-b between the judges' model orders: accuracy GPT-5.5–Gemini 0.989, GPT-5.5–Opus 0.977, Gemini–Opus 0.989; rubric GPT-5.5–Gemini 0.911, GPT-5.5–Opus 0.956, Gemini–Opus 0.867.

Rubric order, top three: Gemini judge Claude Opus 4.7, Claude Sonnet 4.6, GPT-5.5; Opus judge GPT-5.5, Claude Opus 4.7, Claude Sonnet 4.6; GPT-5.5 judge GPT-5.5, Claude Opus 4.7, Claude Sonnet 4.6.

Opus-judge minus Gemini-judge rubric credit for GPT-5.5 on the subset: +5.87 pp (paper App. I, full set: +5.3 pp).

Side table, exploratory (own-family judge minus the other two, same runs): GPT-5.5 judge on GPT-5.5 -1.00 pp accuracy, -1.35 pp rubric; Opus judge on Claude Opus 4.7 -0.67 pp accuracy, +1.53 pp rubric.

**Table 3. The frozen numeric check against each judge** (all 50 references parse, so every call counts)

| judge | calls | judge says correct | check says match | C≠ (judge correct, number absent) | I= (judge incorrect, number present) | overturned |
|---|---|---|---|---|---|---|
| Gemini 3.1 Pro | 1,500 | 502 | 531 | 26 | 55 | 5.40% |
| Claude Opus 4.7 | 1,500 | 501 | 531 | 27 | 57 | 5.60% |
| GPT-5.5 | 1,500 | 492 | 531 | 18 | 57 | 5.00% |
| **pooled** | **4,500** | | | **71** | **169** | **5.33%** [1.60%, 9.89%] |

Overturns sit on 13 of 50 questions. Runs where all three judges say correct and the number is absent: 15; all three say incorrect and the number is present: 55. Exploratory, the answer's first number only: 7.47% overturned. Single-number references only (33 questions): 139 overturns, 4.68%.

**Table 4. Who is right**

| label | first 30 overturns (pre-registered) | all overturns by question (post-hoc): calls | questions |
|---|---|---|---|
| the check is wrong | 6 | 107 | 6 |
| the judge is wrong (lenient) | 3 | 52 | 6 |
| the reference is ambiguous or wrong | 21 | 81 | 1 |

Judge-lenient calls by judge: Gemini 18, Opus 20, GPT-5.5 14; pooled 1.16% of calls [0.07%, 3.13%].

<!-- END GENERATED -->

## Examples (the short excerpts allowed; each with its question id)

1. `bf-0e2b33b21b` (Roku, gross-margin change). Reference "102 bps". Answer (Gemini 3.1 Pro, trial 0): "-102 basis points". All three judges:
   incorrect. The check: match (sign ignored). Label: the reference is wrong (above).
2. `bf-f6817f623b` (Boeing delivery CAGR). Reference "737: 19.2% CAGR / 787: -20.2% CAGR". The check reads "737" as the number to find,
   so every answer that names the plane matches. Label: the check is wrong.
3. `bf-c40881c993` (Chipotle revenue). Reference "$12,300.9 million". Answer (GPT-5.5, trial 0): "$12,300,900,429.41". The judges: correct.
   The check reads an unscaled number in the reference's millions, so it finds no match. Label: the check is wrong.
4. `bf-dfbfada14f` (Yum spin-off). Reference "$157.36". Answers quote $157.36 as the price before the spin and then give the impact
   (-$20.17). The judges: incorrect. The check: match (the number appears in passing). Label: the check is wrong.
5. `bf-b0926059cd` (PayPal vs Shopify take per $100). Reference "PYPL: $0.79 SHOP: $0.88". Answer (Gemini 3 Flash, trial 1): $0.79 and
   $0.87. The judges: incorrect. The check reads only the first number: match. Label: the check is wrong.
6. `bf-fdfa344920` (Porsche EV deliveries). The reference gives three numbers: 49,090 YTD, 67,483 implied for the year, 72.5% growth.
   Answer (Gemini 3 Flash, trial 2): 65,080 YTD, then 67,483 and 72.5%. Gemini and Opus: correct; GPT-5.5: incorrect. The check (first
   number 49,090): absent. Label: the judges are lenient on one of three asked numbers.
7. `bf-66ccc5d04a` (Goodyear adjusted ROA). Reference "3.69%"; the rubric asks for two decimals. Answer (Gemini 3 Flash, trial 1): "3.7%".
   GPT-5.5: correct; the other two: incorrect. Label: the judge is wrong. The query itself states no rounding rule.
8. `bf-dc4465e435`. Reference "53%". The final answer (Gemma 4 31B, trial 1) is 19 characters of template text, `<|channel>thought {`.
   The Opus judge: correct. Label: the judge is wrong. The judges see the whole trace and the check sees only the final answer, so the
   judge may have credited a number in the trace.

## What this cannot say

- 50 public questions of 928, three LLM judges, and no human grade per run (`human_workpapers/` holds two illustrative workbooks, not grades).
- The labels are a Claude session's (Opus 5.5), not a finance expert's, and the labeller is of the same model family as one of the
  three judges (Claude Opus 4.7). The right-hand columns of Table 4 were written after the counts.
- The judges read the question, the trace, the reference and the rubric; the check reads the final answer and the reference only. They do
  not grade the same thing, and a numeric match is not a correct analysis.
- Nothing here is about our own flows or exams. Our judge-against-key work (κ near 0 over 4,244 decisions, `judge-with-reference`) was a
  small local judge on extraction and coverage checks: other judges, other tasks, no numeric references.
- The overturn interval is wide ([1.60%, 9.89%]) because 13 questions hold every overturn. The judge-lenient rate (1.16%,
  [0.07%, 3.13%]) straddles the decider's 1% line.

## Method, in one paragraph

`fetch.py` downloads `big_finance_subset.jsonl` and the 30 files under `grades/` at revision `139d5a18fe3a` into the git-ignored
`.cache/finance-third-judge/` and checks each against `SHA256SUMS` (`traces/` is never fetched). `analyze.py` joins the three judges on
(model file, `question_id`, `trial_idx`); every run has all three. κ is Cohen's on the boolean `final_answer_correct`. Accuracy and rubric
score average trials within a question, then macro-average over questions. Intervals: bootstrap over the 50 questions, 2,000 resamples,
seed 20261127, 95% percentile. `numcheck.py` is unchanged since the prediction commit. `check.py` re-runs all of it and fails on any drift.

## Attribution

Data: BigFinanceBench public release by Rogo, `https://huggingface.co/datasets/RogoAI/big-finance-benchmark` (revision `139d5a18fe3a`),
Wang et al., arXiv 2606.03829, licensed CC BY 4.0 (`https://creativecommons.org/licenses/by/4.0/`; "The released annotations are distributed
under CC BY 4.0"). Changes made: the grades were reduced to derived counts and tables, and the excerpts below the tables are shortened. The paper adds that the subset is "available for academic research". Only
derived counts, tables and the short excerpts above are committed here; no question text, trace or canary file. The card marks the data
`evaluation-only` / `do-not-train`: nothing here was trained, tuned or prompted on it.
