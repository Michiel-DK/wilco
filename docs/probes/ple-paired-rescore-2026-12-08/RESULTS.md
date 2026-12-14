# ple-paired-rescore — RESULTS (run 9 Dec 2026; no model call, no run, statistics on public per-task scores)

> **Who this is for.** The operator, as the base for a possible short article, negative result included. Nobody else asked
> for it. Nothing was posted, commented on or sent anywhere, and the source repository was only read.

**What a reader of "27.7 beats 26.6" should now believe:** at 29 tasks the table cannot tell these models apart. Qwen4-35B-A3B's
lead over GLM-5.3 is 0.23 paired standard errors, and its lead over GLM-5.3-Flash is 0.10. One task where one model scores 1 and
the other 0 outweighs either lead three to eight times. Telling a 1.1-point gap apart at power 0.8 would take about 4,489 tasks of
this kind.

> **EVIDENCE CELL:** the public results page (`docs/ple-results.md` at `main` `ac40c136716c`) and its per-task rewards
> (`docs/HANDOFF.md` at `1491bb921ee2`, sha256 `5ef8b348…f4a7`), terminus-2, 29 dev tasks × 3 attempts, paired on task.
> - Gap 1, Qwen4 − GLM-5.3: mean(d) = +0.0114, paired bootstrap 95% [−0.0928, +0.0986], sign-flip p = 0.84, Wilcoxon (Pratt)
>   p = 0.63.
> - Gap 2, Qwen4 − GLM-5.3-Flash: mean(d) = +0.0045, paired bootstrap 95% [−0.0965, +0.0861], sign-flip p = 0.94, Wilcoxon
>   (Pratt) p = 0.47.
> - Smallest gap 29 tasks detect at power 0.8, α 0.05: 0.1369 (gap 1) and 0.1316 (gap 2), i.e. about 13–14 points on the page's
>   scale. Tasks needed for the published gaps: 4,489 for 0.011 and 31,374 for 0.004.
> - Gap 3, Qwen4 − Inkling-2-Mini (Codex): **not testable from public data.** The published 23.6 run has totals only, no per-task
>   table.
>
> Origin: `{"kind": "repo", "url": "https://github.com/NielsRogge/harbor-hf-jobs/blob/main/docs/ple-results.md", "label": "public PLE results page (29 dev tasks, 3 attempts): Qwen4-35B-A3B 27.7 vs GLM-5.3 26.6 and GLM-5.3-Flash 27.3 (terminus-2), 24.8 vs Inkling-2-Mini 23.6 (Codex), no interval; operator inbox 8 Dec 2026"}`
>
> **Not evidence:**
> - Which model is better.
> - Anything about the hidden test set.
> - The Codex gap. It is untested, and its 24.8 table is used only in the parse check.
> - Any comparison with the leaderboard's own harness rows. terminus-2 is not the leaderboard's harness.
> - The two-level bootstrap as a stand-in for a second full run. Each model ran once.

**Decider (as committed):** "Qwen4 leads" needs the primary interval wholly above zero, and still above zero with the most
influential task left out. Neither gap meets it.
- Gap 1: the interval with all 29 tasks contains 0. With the most influential task left out it is [−0.0156, +0.1152], which also
  contains 0.
- Gap 2: the interval with all 29 tasks contains 0. With the most influential task left out it is [−0.0198, +0.1009], which also
  contains 0.

The reading stays **"the table cannot tell them apart"**. Kill (b) did not fire.

## Prediction → result → verdict

| P | prediction | result | verdict |
|---|---|---|---|
| P1 | gaps 1 and 2: every interval contains 0, every p-value > 0.5 | all six intervals contain 0. Gap 1: p (t, sign-flip, Wilcoxon) = 0.82, 0.84, 0.63. Gap 2: 0.92, 0.94 and **Wilcoxon 0.47** | **refuted (narrowly)**: 5 of 6 p-values are above 0.5. Gap 2's rank test is 0.47. Every interval contains 0 |
| P2 | paired SE in [0.025, 0.070]; each published gap < ½ SE | SE 0.0488 and 0.0470; published gaps 0.23 and 0.09 SE | **holds** |
| P3 | ≥ 1 leave-one-out estimate flips sign, both gaps | 4 of 29 (range −0.0050 … +0.0475) and 6 of 29 (−0.0098 … +0.0404) | **holds** |
| P4 | detectable gap ≥ 0.07 at n = 29; > 1,000 tasks for 0.011 | 0.1369 and 0.1316; 4,489 tasks for 0.011 (gap 1) | **holds** |
| P5 | two-level interval 0–30% wider; within-task SD ≥ 0.05 | 4.0% and 4.8% wider; pooled within-task SD 0.1112 and 0.1175 | **holds** |
| P6 | gap 3 not testable from public data | no per-task table for the 23.6 run in the pinned file (1 Inkling-2-Mini Codex heading: the earlier 0.212 run). The repository has had no push since 2026-12-08T15:48Z, and the 8 Dec search of every branch and open PR found none | **holds** |

## The numbers (all from `results.json`)

| | gap 1: Qwen4 − GLM-5.3 | gap 2: Qwen4 − GLM-5.3-Flash |
|---|---|---|
| n tasks; d > 0 / < 0 / = 0 | 29; 14 / 13 / 2 | 29; 14 / 11 / 4 |
| mean(d) (published gap) | +0.0114 (0.011) | +0.0045 (0.004) |
| paired bootstrap 95% (primary) | [−0.0928, +0.0986] | [−0.0965, +0.0861] |
| two-level bootstrap 95% | [−0.0957, +0.1034] | [−0.1007, +0.0907] |
| paired t 95% | [−0.0886, +0.1115] | [−0.0917, +0.1007] |
| p: t / sign-flip / Wilcoxon (Pratt) | 0.82 / 0.84 / 0.63 | 0.92 / 0.94 / 0.47 |
| SE unpaired / paired / two-level | 0.0553 / 0.0488 / 0.0503 | 0.0586 / 0.0470 / 0.0487 |
| SE cut by pairing | 11.7% | 19.9% |
| sd(d) | 0.2631 | 0.2529 |
| leave-one-out range; opposite sign | −0.0050 … +0.0475; 4 | −0.0098 … +0.0404; 6 |
| most influential task: d_t* / Σd | −3.02 | −7.69 |
| primary interval without it | [−0.0156, +0.1152] | [−0.0198, +0.1009] |
| detectable gap, n = 29 | 0.1369 | 0.1316 |
| tasks needed: published / observed gap | 4,489 / 4,161 | 31,374 / 24,981 |
| pooled within-task SD (3 attempts) | 0.1112 | 0.1175 |

## What drives it

- **One task carries the sign.** In both gaps the most influential task has d_t* / Σd below −1: −3.02 for gap 1 and −7.69 for
  gap 2. That task's difference runs against Qwen4 and is several times the size of the whole lead. Since d_t* = share × mean(d) × 29,
  it is −1.000 in both gaps, the largest difference a single task can carry. It is the same task in both gaps (not named here:
  the source carries no licence, so no per-task row is reproduced). With it left out, the leads grow to +0.0475 and +0.0404.
  Both intervals still contain 0.
- **Task spread, not attempt noise.** sd(d) is about 0.25–0.26 per task. Attempt noise adds little: the two-level interval is only
  4–5% wider than the task-only one, although the pooled within-task SD is 0.11–0.12. Scores per task are spread out and the
  three attempts mostly agree, so 29 tasks is the binding limit, not 3 attempts.
- **Pairing helps less than on our own exams.** It cut the SE by 11.7% and 19.9%, against 18.6% and 29.4% in
  `docs/probes/paired-ab-2026-11-16/`.
- **Parse gate (amended 9 Dec, before this run).** All five tables are 29 × 3. Each mean of task means is within 0.0005 of the
  file's stated mean. The largest difference is 0.000054, Qwen4 Codex. The four compared means reproduce the page: 27.7, 26.6,
  27.3 and 24.8.

## What this cannot say, and things that are not noise

- **Which model is better.** The result is a statement about how far 29 tasks can resolve these scores. It says nothing about the
  models.
- **The hidden test set.**
- **Run-to-run variation of a whole 29 × 3 run.** Each model ran once. The two-level bootstrap only approximates it.
- **Effects the statistics cannot separate.** Each model ran through a different provider. GLM-5.3-Flash's terminus-2 run used an
  earlier dataset revision; two tasks differ, and the page says every model scores 0 on both there. Trials lost to infrastructure
  were re-run, and the re-run replaces the failed attempt.
- **The Qwen4 Codex run's replaced attempts.** 27 attempts were replaced after rate limits, some graded on partial work. This run is
  not compared here.
- **Choice of harness and judge.** terminus-2 is not the leaderboard's harness, and the rubric tasks are judged by a model.
- **The writer had seen the rows.** The prediction was written by the scope job, which had seen the rows (see PREDICTION.md). P1
  was refuted anyway, on one p-value.

**Reopen threshold.** A second full run of any of these models on the same harness, or per-task tables for the hidden set. Also, for
gap 3 only, a public per-task table of the 23.6 run.

## How the same script would read a wilco exam

`docs/probes/graded-credit-2026-11-16/` holds per-case graded scores: `fields_matched` / `fields_total` per held-out call-fields
case, for four hosted arms on the same 19 cases. That is the same shape as here: graded 0–1 per item, paired across arms on item.
Swapping `parse()` for a reader of its committed `results.json` would give the same paired bootstrap, sign-flip, Pratt-Wilcoxon,
leave-one-out and detectable-gap rows for e.g. Kimi K3 − GLM-5.3. With 19 cases and many exact ties, the detectable gap would be
the headline there too. Not run here.

## Step 1b (design check, lessons first)

- (a) Results already committed: `paired-ab-2026-11-16` (pairing cut the SE by 18.6% and 29.4%, less than predicted) and
  `graded-credit-2026-11-16` (graded credit added nothing on call-fields). Both are on our own exams, with pass/fail or
  field-count scores.
- (b) Neither decides a paired interval on another benchmark's graded 0–1 scores at n = 29. Each arm's outcome was open.
- (c) If the prediction held, the article gets "noise-sized at 29 tasks" plus the number of tasks needed.

## Reproduce

```sh
python3 docs/probes/ple-paired-rescore-2026-12-08/ple_paired.py          # writes results.json
python3 docs/probes/ple-paired-rescore-2026-12-08/ple_paired.py --check docs/probes/ple-paired-rescore-2026-12-08/results.json
```

The script and `results.json` stay in the working repo; this public copy carries the write-up and the prediction only. The
pinned source file is public, so the statistics can be recomputed from it with the estimators listed in `PREDICTION.md`.

The script fetches the pinned file with `gh api`, or reads a local cache copy, and checks its sha256. It parses
in memory. It writes only derived statistics: no per-task reward and no per-task difference is committed, because the source
repository carries no licence (GitHub API `license: null`, no `LICENSE` file, re-read 9 Dec 2026).
