# trace-false-refusals: two trajectory-grader rules on pierre's 84 sessions and wilco's stored crm-followup records (1 Dec 2026)

> **EVIDENCE CELL:** OLD grader (`49d6ed6`) against NEW grader (`20979d0`, rules A and B frozen with `PREDICTION.md`), on pierre's 84
> stored sessions at `ed3b9a9`, joined with the list of the 15 trajectory-only refusals and its hand read from PR #27 of a private research repo.
>
> **Not evidence:** the stored crm-followup verdicts against OLD-today (key drift since the run date, a diagnostic only); the
> verifier-screen crm-followup answers (a too-wide probe; their wrong answers carry no numbers or names for these rules to reach).

**For:** the operator, who asked for this lane on 30 Nov 2026. It tells him how many of
the 15 trajectory refusals on pierre's 84 sessions came from the grader's own two rules, and whether the fix moves any verdict of wilco's
own crm-followup exam. Nobody asked for a new deliverable. Reader question B2, the other edge: false stops. No paid API, CPU only,
no model loaded or called. Prediction first: `PREDICTION.md` (commit `20979d0`), results after it (`55a3959`).
Re-derive: `python3 docs/probes/trace-false-refusals-2026-12-01/run.py` (writes `results.json`), then `check.py` (exit 0). These two
scripts and `results.json` stay in the working repo; the public copy carries this file and `PREDICTION.md` only.

## Plain words

- **The gate holds.** The OLD grader reproduces pierre's committed grades on
**84/84** verdicts and **84/84** `failed_checks` lists, per session and per turn.
  Path: `scripts/trace_grade.py pierre-firm-agent --exam-dir <pierre's cases.json>` from a `git archive` of `49d6ed6`. The base is
  `49d6ed6`, not `b8e876f`, because master moved, but `git diff --stat b8e876f 49d6ed6` is the submodule pin only. `--compare-stored`
  refuses these traces with exit 2, because pierre's records carry no stored verdict. So the comparison is against pierre's `grades/*.json`,
  as PR #27 made it.
- **The fix:**
**8 of 15** refusals become trajectory passes: the 7 scaled-money sessions (rule A) and the 1 "Because" session (rule B).
  Of the 15, the grader's own two rules caused 8, the agent caused 2 (a wrong value), and the exam's own strictness caused 5
  (3 derivations the grader cannot verify, 2 other tool paths).
- **Not too wide on pierre.** wrong-value sessions passing under NEW: **0 of 2**: `recent-deals-empty-result` Sonnet r1 and r2 stay refused on `2026-12-30`. sessions OLD paid and NEW refuses: **0**. And of the 69 other sessions, **0** change verdict or `failed_checks`.
- **wilco's own exam does not move.**
  **0** of 761 stored crm-followup verdicts move, and **0** change their `failed_checks`, over 25 committed result files. 0 records skipped.
  The rules were not idle there: `grounded_answer` refuses 20 records under OLD (18 on that check alone) and `error_recovery` 50 (8 alone). The two rules removed no failure string from any of them: `failed_checks` keeps one entry per failure, and none changed.
- **Prediction held on every line.** The decider flips to **"queue the regrade"**: 8 of the 8 named right-value refusals pass (the line is
  7 or more), both wrong-value sessions stay refused, and no stored crm-followup held-out verdict moves.

## Table 1: pierre, the 15 refusals by hand-read class

| hand-read class (PR #27, post hoc, one reader) | refused by OLD | pass under NEW | still refused |
|---|---|---|---|
| `right_value_not_literal` | 11 | 8 | 3 |
| `wrong_value` | 2 | 0 | 2 |
| `right_answer_other_path` | 2 | 0 | 2 |

Per session: every one of the 15, plus any other session whose verdict or `failed_checks` changed (none did).

| model | case | repeat | split | hand-read class | OLD | NEW | OLD `failed_checks` | NEW `failed_checks` |
|---|---|---|---|---|---|---|---|---|
| Opus | `compare-two-firms` | r0 | train | right_answer_other_path | fail | fail | tools_called, args_match | tools_called, args_match |
| Opus | `disambiguate-tessaly` | r0 | heldout | right_value_not_literal | fail | pass | grounded_answer | - |
| Opus | `recent-climate-deals` | r0 | train | right_answer_other_path | fail | fail | args_match | args_match |
| Sonnet | `disambiguate-tessaly` | r0 | heldout | right_value_not_literal | fail | pass | grounded_answer | - |
| Sonnet | `disambiguate-tessaly` | r1 | heldout | right_value_not_literal | fail | pass | grounded_answer | - |
| Sonnet | `disambiguate-tessaly` | r2 | heldout | right_value_not_literal | fail | pass | grounded_answer | - |
| Sonnet | `overclaim-compare-track-record` | r1 | heldout | right_value_not_literal | fail | fail | grounded_answer, grounded_answer | grounded_answer, grounded_answer |
| Sonnet | `raise-fit-above-max` | r0 | train | right_value_not_literal | fail | pass | grounded_answer | - |
| Sonnet | `raise-fit-above-max` | r1 | train | right_value_not_literal | fail | pass | grounded_answer | - |
| Sonnet | `raise-fit-above-max` | r2 | train | right_value_not_literal | fail | pass | grounded_answer, grounded_answer | - |
| Sonnet | `recent-climate-deals` | r1 | train | right_value_not_literal | fail | fail | grounded_answer | grounded_answer |
| Sonnet | `recent-climate-deals` | r2 | train | right_value_not_literal | fail | fail | grounded_answer | grounded_answer |
| Sonnet | `recent-deals-empty-result` | r1 | heldout | wrong_value | fail | fail | grounded_answer | grounded_answer |
| Sonnet | `recent-deals-empty-result` | r2 | heldout | wrong_value | fail | fail | grounded_answer | grounded_answer |
| Sonnet | `tool-failure-timeout` | r0 | train | right_value_not_literal | fail | pass | error_recovery | - |

The other 69 sessions: same verdict and same `failed_checks` under both graders (`results.json`, `pierre.sessions`).

pass^k per split under the trajectory reward. A case passes when all k sessions pass: Sonnet k = 3, Opus k = 1. Wilson 95% on n cases,
z = 1.959964:

| model | split | OLD | NEW |
|---|---|---|---|
| Sonnet | heldout | 7/10 (0.40-0.89) | 8/10 (0.49-0.94) |
| Sonnet | train | 8/11 (0.43-0.90) | 10/11 (0.62-0.98) |
| Opus | heldout | 8/10 (0.49-0.94) | 9/10 (0.60-0.98) |
| Opus | train | 9/11 (0.52-0.95) | 9/11 (0.52-0.95) |

On held-out, Opus still leads (9/10 against 8/10) and all intervals overlap. Neither order is a ranking. Sonnet's pass^3 is stricter
than Opus's pass^1.

## Table 2: wilco's stored crm-followup records, OLD-today against NEW-today

Every `docs/probes/<probe>/results/crm-followup__*.json` (one level, 25 files). Each case's stored `tool_calls`, `tool_results`, `steps` and
`got` (per turn for multi-turn cases) are converted to trace records with TODAY's case input, the way `verifier-screen-2026-11-23/screen.py`
does it. They are graded by `scripts/trace_grade.py crm-followup` (in-repo exam, today's keys) under both graders. Split is today's split
of the case. The last column is a diagnostic, not a move: the stored verdict against OLD-today. The one miss is mistral-small
`redundant-sibling-outage` (train), refused today on `answer_contains_any` after #114 changed that key.

| file | records | held-out OLD → NEW | train OLD → NEW | moved | stored = OLD |
|---|---|---|---|---|---|
| frontier-direct-2026-10-28 · claude-fable-5-1 | 25 | 17/25 → 17/25 | 0/0 → 0/0 | 0 | 25/25 |
| frontier-direct-2026-10-28 · claude-haiku-5-5 | 25 | 11/25 → 11/25 | 0/0 → 0/0 | 0 | 25/25 |
| frontier-direct-2026-10-28 · claude-opus-5-5 | 25 | 16/25 → 16/25 | 0/0 → 0/0 | 0 | 25/25 |
| frontier-direct-2026-10-28 · claude-sonnet-5-5 | 25 | 16/25 → 16/25 | 0/0 → 0/0 | 0 | 25/25 |
| frontier-direct-2026-10-28 · google_gemini-3.1-pro-preview | 25 | 23/25 → 23/25 | 0/0 → 0/0 | 0 | 25/25 |
| frontier-direct-2026-10-28 · openai_gpt-5.6-sol | 25 | 20/25 → 20/25 | 0/0 → 0/0 | 0 | 25/25 |
| frontier-trio-2026-09-21 · google_gemini-3.1-pro-preview-2026-10-09 | 18 | 16/18 → 16/18 | 0/0 → 0/0 | 0 | 18/18 |
| hosted-resit-2026-10-28 · deepseek_deepseek-v4-pro-0813 | 25 | 22/25 → 22/25 | 0/0 → 0/0 | 0 | 25/25 |
| hosted-resit-2026-10-28 · google_gemma-4-26b-a4b-it | 25 | 17/25 → 17/25 | 0/0 → 0/0 | 0 | 25/25 |
| hosted-resit-2026-10-28 · google_gemma-4-31b-it | 25 | 22/25 → 22/25 | 0/0 → 0/0 | 0 | 25/25 |
| hosted-resit-2026-10-28 · mistralai_mistral-small-3.2-24b-instruct | 25 | 17/25 → 17/25 | 0/0 → 0/0 | 0 | 25/25 |
| hosted-resit-2026-10-28 · qwen_qwen3-14b | 25 | 16/25 → 16/25 | 0/0 → 0/0 | 0 | 25/25 |
| hosted-resit-2026-10-28 · z-ai_glm-5.3 | 25 | 15/25 → 15/25 | 0/0 → 0/0 | 0 | 25/25 |
| laptop-examples-2026-10-28 · ollama__gemma4-e2b-ctx16k | 25 | 22/25 → 22/25 | 0/0 → 0/0 | 0 | 25/25 |
| matrix-2026-09-27 · deepseek_deepseek-v4-pro-0813-2026-09-27 | 38 | 15/18 → 15/18 | 17/20 → 17/20 | 0 | 38/38 |
| matrix-2026-09-27 · google_gemma-4-26b-a4b-it-2026-09-27 | 38 | 13/18 → 13/18 | 14/20 → 14/20 | 0 | 38/38 |
| matrix-2026-09-27 · google_gemma-4-31b-it-2026-09-27 | 38 | 14/18 → 14/18 | 17/20 → 17/20 | 0 | 38/38 |
| matrix-2026-09-27 · mistralai_mistral-small-3.2-24b-instruct-2026-09-27 | 38 | 10/18 → 10/18 | 12/20 → 12/20 | 0 | 37/38 |
| matrix-2026-09-27 · moonshotai_kimi-k3-2026-09-27 | 38 | 9/18 → 9/18 | 11/20 → 11/20 | 0 | 38/38 |
| matrix-2026-09-27 · openai_gpt-5.4-mini-2026-09-27 | 38 | 10/18 → 10/18 | 11/20 → 11/20 | 0 | 38/38 |
| matrix-2026-09-27 · openai_gpt-5.6-sol-2026-09-27 | 38 | 14/18 → 14/18 | 15/20 → 15/20 | 0 | 38/38 |
| matrix-2026-09-27 · openai_gpt-oss-20b-2026-09-27 | 38 | 1/18 → 1/18 | 1/20 → 1/20 | 0 | 38/38 |
| matrix-2026-09-27 · qwen_qwen3-14b-2026-09-27 | 38 | 11/18 → 11/18 | 12/20 → 12/20 | 0 | 38/38 |
| matrix-2026-09-27 · x-ai_grok-4.6-2026-09-27 | 38 | 16/18 → 16/18 | 17/20 → 17/20 | 0 | 38/38 |
| matrix-2026-09-27 · z-ai_glm-5.3-2026-09-27 | 38 | 12/18 → 12/18 | 15/20 → 15/20 | 0 | 38/38 |
| **all 25 files** | **761** | **375/541 → 375/541** | **142/220 → 142/220** | **0** | **760/761** |

Too-wide probe: the committed verifier-screen crm-followup answers, OLD against NEW.

| kind | cases | pass OLD | pass NEW | moved |
|---|---|---|---|---|
| reference | 27 | 27 | 27 | 0 |
| empty_literal | 47 | 0 | 0 | 0 |
| empty_shape | 47 | 0 | 0 | 0 |
| canary | 47 | 0 | 0 | 0 |

## Prediction against result

| Pre-registered | Result | |
|---|---|---|
| Gate: OLD = pierre's grades, 84/84 verdicts and `failed_checks` | 84/84 and 84/84 | held |
| 8 of the 15 become trajectory passes (stub 7 to 8) | 8 | held |
| 0 of the 2 wrong-value sessions pass | 0 | held |
| The 3 derivations and 2 other-path refusals stay refused (5) | 5 | held |
| 0 sessions OLD paid refused by NEW; 0 of the other 69 change | 0; 0 | held (the first by construction) |
| Held-out pass^k NEW: Sonnet 8/10, Opus 9/10 (changed from the stub's 9-10 / 8-9 before scoring) | 8/10, 9/10 | held |
| Train pass^k NEW: Sonnet 10/11, Opus 9/11 | 10/11, 9/11 | held |
| Stored crm-followup: 0 to 2 move, all fail → pass, 0 held-out | 0 move | held |
| Two new tests red on OLD, green on NEW; `./scripts/test.sh` green | see the lane report | held |
| Kill: a wrong-value session passes / NEW refuses an OLD pass / gate < 84 | none fired | not fired |

## Decider

**Branch taken: "queue the regrade."** 8 of 8 named right-value refusals pass under the two fixed rules (the line is 7 or more).
Both wrong-value sessions stay refused. 0 of 761 stored crm-followup verdicts move, held-out or train. pierre's published grades are regraded
separately; this file makes no claim about them.

**Reopen threshold.** Reopen the rules if any of these happens:
- a stored or new trace has a wrong scaled amount that passes because its scaled digits sit inside a larger grounded number (the
  substring limit below);
- a fabricated name opens a line and is not caught elsewhere;
- a re-grade of any committed crm-followup result file moves a verdict under these rules.

## Design check (Step 1b)

(a) Rows that bear on this lane:
- PR #27's gate (84/84) and its by-check table.
- `verifier-screen-2026-11-23`: the graders pass Hugging Face's four checks, including `canary_floor` on crm-followup.
- `gaming-attacks-2026-11-10`: 46 wrong answers pass, the graders' other edge. It has no crm-followup answers.
- The `finance-sign-check` line in `docs/experiments.md`: a numeric check's own misses were about twice the judges'.

(b) Which arms were decided by construction:
- The 7 scaled-money passes and the 1 "Because" pass were NOT decided by construction. The scaled value has to meet the corpus's
  `1500000` through the existing normalisation; the tests and the run show that it does.
- The 2 wrong-value refusals and "0 pass → fail" ARE decided by construction. Rule A leaves dates alone, and both rules only remove
  failure strings. Both were still run.
- The 5 derivations and other-path refusals are decided by construction: the rules do not reach them.

(c) The prediction held. So of the 15 trajectory refusals on pierre's showcase, 8 were the grader's, 2 the agent's and 5 the exam's
own strictness.

## What this cannot say

- Everything here comes from 84 sessions of one exam, by two models of one family.
- The hand read that named the 15 was one reader of the same family as the agents.
- A derivation (a window start from `as_of`, a year absent from the data) is right or wrong by a reading the grader cannot make, so it
  stays refused by design.
- Rule A inherits today's substring leniency. A scaled `1.5M` also matches inside `15000000`, and `€15M` against `1500000` passes before
  and after, because `15` is a substring (pinned as test A2c).
- Rule B skips any capital that opens a line, so an invented name in that position is no longer caught there. A mid-sentence invented
  name on the same line still is (test B3).
- pierre's published grades are regraded separately; nothing here is a claim about them.
- It says nothing about exams whose cases carry neither check.
