# ple-paired-rescore — PREDICTION (committed before any statistic; no model call)

> **Who this is for.** The operator, as the base for a possible short article, a negative included.
> Nobody else asked for it. Nothing is posted, commented or sent anywhere by this lane.

Written 8 Dec 2026 by the scope job, which had seen the table rows and computed nothing. Reader question C5. Origin: the object
in the brief:

`{"kind": "repo", "url": "https://github.com/NielsRogge/harbor-hf-jobs/blob/main/docs/ple-results.md", "label": "public PLE results page (29 dev tasks, 3 attempts): Qwen4-35B-A3B 27.7 vs GLM-5.3 26.6 and GLM-5.3-Flash 27.3 (terminus-2), 24.8 vs Inkling-2-Mini 23.6 (Codex), no interval; operator inbox 8 Dec 2026"}`

**Seen before writing.** The scope job saw the per-task rows while checking that they exist and computed no statistic. It noticed
one task on which one model scores 1.000 three times and another 0.000 three times. The prediction below was written with that in
view. The lane job that commits this file (8 Dec 2026) did not fetch the pinned file; it checked its blob id and size through the
GitHub tree API. To answer "has the 23.6 table appeared", it fetched `HANDOFF.md` at four branch heads (which likely hold the same
Qwen4 and GLM tables), grepped only the `## Results:` headings and the count of `0.2355`, read no row, computed nothing, and deleted
the files. The P1–P6 wording is the scope job's, unchanged.

**What runs.** One script reads the public per-task rewards at a pinned commit and, per pair of runs on the same harness, works on
d = (task mean of A) − (task mean of B) over the 29 tasks. Gap 1: Qwen4 − GLM-5.3, terminus-2. Gap 2: Qwen4 − GLM-5.3-Flash,
terminus-2. Gap 3: Qwen4 − Inkling-2-Mini, Codex: only if the per-task table of the published 23.6 run is public.

**The test, and why this one.** A task's score is a mean of three graded rewards between 0 and 1, with many exact zeros and ties,
so McNemar (a test for pass or fail) does not apply without throwing the grading away, and a t interval on 29 differences leans
on a normal shape that one task at ±1 breaks. Primary: a paired bootstrap 95% interval of mean(d), 10,000 resamples of tasks,
seed 20261208. Beside it: (i) a two-level bootstrap that resamples tasks and then the three attempts inside each task for each
model, so attempt noise is in the interval; (ii) a sign-flip permutation p-value on d (100,000 random flips, same seed);
(iii) the Wilcoxon signed-rank p-value with zero differences kept (Pratt), as the rank-based check; (iv) the plain paired t
interval, shown as what a reader would compute first. Then: leave-one-task-out range of mean(d); the share of |sum of d| owed to
the single most influential task; the standard error three ways (unpaired, paired, two-level); the smallest gap 29 tasks could
detect at power 0.8 and alpha 0.05 with the measured paired spread, and the number of tasks needed to detect each published gap.
Bootstrap and standard-error code from `docs/probes/paired-ab-2026-11-16/paired_ab.py` as far as it fits (its McNemar and its
CUPED parts do not).

## Prediction

- P1: for gap 1 and gap 2, every interval above contains zero and every p-value is above 0.5.
- P2: the paired standard error of mean(d) is between 0.025 and 0.070 for both gaps, so each published gap (0.011 and 0.004) is
  under half a standard error.
- P3: for both gaps at least one leave-one-task-out estimate has the opposite sign from the full estimate.
- P4: the smallest detectable gap at 29 tasks is 0.07 or more (7 points on the page's scale), and detecting a gap of 0.011 would
  need more than 1,000 tasks of this kind.
- P5: the two-level interval is 0 to 30% wider than the task-only one; the pooled within-task standard deviation over three
  attempts is 0.05 or more.
- P6: gap 3 cannot be tested from public data on the day of the run (no per-task table of the 23.6 run). If the table has
  appeared, P1's wording applies to it too.

## Kills

(a) The per-task file is no longer public at the pinned commit: no statistic; the post is "the per-task scores are not public".
(b) Any primary interval excludes zero: P1 is refuted for that gap and the post leads with it. (c) The parse does not reproduce
the published means: FAIL, nothing posted. Each P gets its own verdict; a refuted P is a result.

**Decider rule (from the queue item).** The reading flips to "Qwen4 leads" for a gap when its primary paired 95% interval lies
wholly above zero AND still does with the single most influential task left out; it stays "the table cannot tell them apart"
otherwise.

**What a post would lead with.** Holds: "Three 'beats' on a 29-task leaderboard are N standard errors apart; telling them apart
would take M tasks." Fails: "At 29 tasks the gap between X and Y is already outside the noise."

**What this cannot say.** Which model is better; anything about the hidden test set; run-to-run variation of a whole 29 × 3 run
(each model ran once: the two-level bootstrap only approximates it); the effect of different providers, of the two tasks that
differ between dataset revisions, or of the replaced attempts; gap 3 without its table. The prediction was written by someone who
had seen the rows.

**Reopen threshold.** A second full run of any of these models on the same harness, or per-task tables for the hidden set.

## Step 0 note (8 Dec 2026)

`docs/literature-2026-12-08.md` (merged on master, `ac6b198`) read: rows P1 (results page, [F]), P2 (per-task file, [F]), P3 (dataset
card, [S], gated README unread), P4 (leaderboard page, [F]), M1 (Miller 2024, *Adding Error Bars to Evals*, [F]). Its open-question
check (§9) finds **no published interval, paired test or variance estimate for these gaps**; the lane is not already answered, so
it went ahead. What M1 adds that this plan lacks: a clustered standard error (needs a cluster label; the plan has none) and the
"large number of questions" assumption, which n = 29 does not meet. M1 is cited for the paired SE and the sample-size formula only,
not for a small-n interval method.

## Re-checked facts (this lane, 8 Dec 2026, worktree HEAD = origin/master `93ab625`)

- `docs/ple-results.md` at `main` `ac40c136716c920d0eab10b064e18dd3bad5440f` (still `main`'s head): sha256 `a5f4c6b0…cf60b`
  (same as the literature row). The headline means are as quoted in the origin label above (the page carries no licence, so its table is not
  reproduced here). No interval, no variance on the page.
- `docs/HANDOFF.md` at `1491bb921ee2e19ded250390a8fc05840cea8f82`: served (GitHub tree API: blob `996f14d8…`, size 87,207 bytes,
  as the brief says). Its sha256 is checked by the script when it fetches, after this commit.
- Licence: GitHub API `license: null`; `LICENSE` → 404; repo `pushed_at` 2026-12-08T15:48:00Z. No right to copy the tables: none
  will be committed.
- **Has the 23.6 table appeared? No.** 13 branches listed; open PRs #10 and #11. The four branches with commits on 8 Dec
  (`claude/glm-ple-eval-continue-nryyuc` 15:47:58Z, `claude/ple-kimi-k3.1-pro`, `claude/ple-ergo-modal`, `claude/stoic-hamilton-2m2cln`)
  were fetched to `/tmp`, grepped for `## Results:` headings and `0.2355` only (no row read), then deleted: each has exactly one "Results: Inkling-2-Mini, codex" heading and it is the **primeintellect**
  run (the old 0.212); "0.2355" appears once in each, as a total. `main` has no HANDOFF.md per-task table for it. P6 is therefore
  expected to hold; the script still searches the pinned file's headings and reports.

## Estimators fixed before the run (operational detail of the list above; no new test, no new prediction)

- Tables: the five "## Results:" sections named in the brief, rows `| task | 3 | r1, r2, r3 | mean | run |`. Task key = task name;
  tasks sorted by name. m = mean of the three rewards; d_t = m_A,t − m_B,t; n = 29.
- Parse gate: each table 29 tasks × 3 rewards in [0, 1]; the mean of task means equals the file's own stated value for that table,
  compared at the number of decimals the file prints (the "mean over tasks" line where the table has one, which carries 4; the
  header value otherwise). The brief's done-when bar (the four compared means to two decimals) is the minimum. The four compared
  tables carry the same task-name set; else FAIL (kill c).
- Gap 2: the two tasks that differ between dataset revisions stay in under their shared names (the page says every model scores 0
  on both there, so d = 0 on them by the page's own statement); n = 29 includes them. If the name sets differ, the FAIL above
  applies as written; no matching is improvised.
- Primary interval: percentile 2.5 / 97.5 of mean(d) over 10,000 resamples of task indices with replacement,
  `numpy.random.default_rng(20261208)`.
- Two-level bootstrap: 10,000 draws; each draw resamples tasks, then for each chosen task and each model independently resamples
  its 3 attempts with replacement. Width ratio = (two-level 95% width) / (task-only 95% width) − 1.
- Sign-flip permutation: 100,000 random ±1 vectors (own generator, same seed); two-sided p = (1 + #{|mean(s·d)| ≥ |mean(d)|}) / (1 + 100,000).
- Wilcoxon: `scipy.stats.wilcoxon(d, zero_method="pratt", method="approx")`, two-sided (Pratt keeps zeros in the ranking).
- Paired t: mean(d) ± t(0.975, 28) · sd(d, ddof 1) / √29, and its two-sided p.
- SE unpaired = √(var(m_A)/n + var(m_B)/n); SE paired = sd(d)/√n (ddof 1 throughout); SE two-level = sd of the two-level bootstrap
  distribution of mean(d).
- Leave-one-out: mean(d) over the 28 tasks left after each one is dropped; report min, max, and how many have the opposite sign from
  the full mean(d). Most influential task t* = argmax |d_t − mean(d)| (the largest leave-one-out shift); share = d_t* / Σd (signed;
  above 1 means the sign rests on that task). Decider: the primary interval recomputed on the 28 tasks with t* out (same seed).
- Smallest detectable gap at n = 29: (z₀.₉₇₅ + z₀.₈) · sd(d) / √29. Tasks needed for gap g: ⌈((z₀.₉₇₅ + z₀.₈) · sd(d) / g)²⌉ for
  the page's published gaps (gap 1: 27.7 − 26.6 = 0.011; gap 2: 27.7 − 27.3 = 0.004) and for |mean(d)| from the file.
- Within-task SD: √(mean over the 58 (task, model) cells of a gap of var(three rewards, ddof 1)).
- Nothing per task is written to a committed file; t* is named in `RESULTS.md` only if a finding needs it.

## Amendment 9 Dec 2026 (parse gate tolerance; committed before any statistic)

Decision `lab-wilco-ple-paired-rescore-parse-tolerance`, answered **A** by the operator. The 8 Dec run stopped at the parse gate
(kill c) and computed no statistic: the file states its table means to 4 decimals but prints every per-task reward to 3, so the
Qwen4-35B-A3B Codex table's recomputed mean of task means is 0.247954 against the stated 0.2479 (off by 0.000054). The other four
tables matched at 4 decimals.

**The gate from now on:** a table passes when |mean of task means − the file's stated mean| ≤ **0.0005**, half a unit of the
printed reward precision (3 decimals), for all five tables. The 29 × 3 shape check, the [0, 1] range check and the same-task-set
check are unchanged. Nothing else in this file changes: P1–P6, the kills, the decider rule and every estimator stand as written
above. This amendment is committed before the re-run; no gap statistic exists at this commit.
