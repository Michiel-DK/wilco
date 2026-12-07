---
origin: {"kind": "lane", "url": null, "label": "PR #27 of a private research repo (30 Nov 2026): 15 of pierre's 84 sessions paid by the outcome reward and refused by the trajectory reward; the post-hoc hand read put 11 on right values the grader read as ungrounded (money restated in millions; a capitalised word after a line-ending ')' read as an invented name); the operator answered A: queue a wilco lane, prediction first"}
reader_question: B2 (When it is wrong, do the checks catch it before a person sees it?); here the other edge, false stops
decider: the operator. pierre's showcase R-traj grades (held-out Sonnet 7/10, Opus 8/10 under the trajectory reward; 10/10 and 9/10 under the outcome reward) and the two rules of wilco's trajectory grader keep or change, and whether a regrade of pierre's PUBLIC grades is queued (his item, per his answer of 30 Nov)
flips_when: to "queue the regrade" when the two fixed rules pass 7 or more of the 8 named right-value refusals while both wrong-value sessions stay refused and no stored crm-followup held-out verdict moves; stands at "the rules stay, the limit is declared" when a wrong-value session passes under the fix, or a stored crm-followup held-out verdict moves
parent: PR #27 of a private research repo (merged 30 Nov 2026), read-only here through git archive
queued_by: lab-followup-scope-2026-12-01
level: private
---

# trace-false-refusals: prediction (committed before any trace was scored under the new rules)

Written 1 Dec 2026 from the stub of the scope job `lab-followup-scope-2026-12-01`, which was written from that private repo's PR #27's
results and hand read before any trace was scored under the new rules. The lane re-derived the stub's numbers from PR #27's committed
files (`results/pierre-multiturn-env.json`, `results/pierre-multiturn-env-2026-11-30/hand-read.json`); the two numbers it changed are
marked **changed** with the reason.

**For:** the operator, who answered A on 30 Nov 2026 to `lab-rlvr-pierre-multiturn-env-wilco-false-refusals`. Nobody asked for a new
deliverable: the lane writes this file, `RESULTS.md`, one line in `docs/experiments.md` and the instrument change, nothing else.

**What was seen before this commit:** PR #27's README, `hand-read.json`, the 15 refused sessions' failure messages as PR #27 stored
them; the OLD grader's run on the 84 sessions (the gate below, 84/84, run before this commit: it reads no new rule); the answer text of
`tool-failure-timeout` Sonnet r0 around "Because" and the scaled tokens of `raise-fit-above-max` r0 and `disambiguate-tessaly` r0
(to write the rules); the inputs of those two cases. No trace and no stored crm-followup record was scored under the new rules.
The tests in `sandbox/test_trace_false_refusals.py` use hand-built strings only.

## Inputs, pinned

- pierre `ed3b9a9` (`showcase/data/agent_eval/traces/<model>/*.trace.jsonl`, 84 sessions: Sonnet 63 = 21 cases × 3, Opus 21 = 21 × 1;
  `grades/claude-{sonnet,opus}-5-5.json`; exam `showcase/evals/pierre-firm-agent/cases.json`, sha256 `5ec783ed…`, the same as PR #27's
  manifest), read with `git show`, written to `$TMPDIR` only.
- The OLD grader: the source repo's `origin/master` at this lane's start, **`49d6ed6`**, not `b8e876f`: master moved, and
  `git diff --stat b8e876f 49d6ed6` is the harness pin only (1 file), so `sandbox/` and `scripts/` are byte-equal to what PR #27 graded with.
- The NEW grader: this lane's HEAD. PR #27's `results/pierre-multiturn-env.json` is the list of the 15.

## Gate (instrument), before the new rules are read against anything

The OLD grader reproduces the 84 committed verdicts and `failed_checks` lists (per session and per turn), 84/84. **Path, and why:**
`scripts/trace_grade.py pierre-firm-agent --traces <concatenated traces> --exam-dir <pierre's cases.json in a temp dir>`, run from a
`git archive` of the OLD commit. `--exam-dir` takes pierre's `agent_eval` cases (a data-only `agent-trace` exam, exactly what it
accepts); PR #27's environment is a port, not an exam dir. `--compare-stored` itself refuses these traces (exit 2: "carries no stored
verdict"; pierre's records hold no `verdict_source`), so the comparison is against pierre's `grades/*.json`, done by the probe script,
the way PR #27 did it. Run before this commit: **84/84 verdicts, 84/84 `failed_checks`**. Fewer than 84/84 on the re-run: HOLD.

## Rules A and B (`sandbox/runner.py`, frozen with this file)

- **Rule A** (`grounded_answer`): a number with a scale word or suffix right after it (`k`/`K`/`thousand`, `M`/`m`/`million`/`mln`,
  `bn`/`B`/`billion`, an optional space, a word boundary after it) and a plain mantissa (digits, at most one `.`) is grounded when the
  SCALED value (Decimal, whole numbers only: `1.5M` → `1500000`, `€0.5M` → `500000`, `250k` → `250000`) is in the corpus by the same
  digit-normalised substring the check uses today. A matched scaled token never reaches the date/decimal path.
  **Changed from the stub, with the reason:** on a scaled MISS the token keeps today's path unchanged (the stub said the mantissa is
  never sent down the date path). `raise-fit-above-max` asks about "a EUR 3.5M Series A"; the answers echo "€3.5M", which is grounded
  today only through the date path ((3, 5) is a date-shaped token of the input). The stub's wording would have refused that echo and
  turned a session the old grader paid into a refusal, which is this file's own kill. As written, rule A only adds passes. A bare "1.5"
  with no scale word stays on today's path.
- **Rule B** (`error_recovery` clause 4): a capitalised word whose preceding whitespace contains a newline is sentence-initial. This
  covers a `)` that ends a line. A same-line ") Because" is still checked.
- Nothing else changes. Both rules only remove failure strings, so **0 sessions the old grader paid can be refused by the new one,
  by construction** (still run and counted).

## Guess (unsure), on pierre's 84

- **8 of the 15** refusals become trajectory passes (stub: 7 to 8): the 7 scaled-money sessions (`disambiguate-tessaly` Sonnet r0, r1,
  r2 and Opus r0; `raise-fit-above-max` Sonnet r0, r1, r2) and the 1 "Because" session (`tool-failure-timeout` Sonnet r0).
- **0 of the 2** wrong-value sessions pass (`recent-deals-empty-result` Sonnet r1, r2: `2026-12-30` is in no tool result and no input,
  and rule A does not touch a date).
- The 3 derivations (`recent-climate-deals` Sonnet r1, r2; `overclaim-compare-track-record` Sonnet r1) and the 2 other-path refusals
  (Opus `recent-climate-deals` r0, `compare-two-firms` r0) stay refused: **5**.
- **0** sessions the OLD grader paid are refused by the NEW one; **0** of the 69 other sessions change verdict or `failed_checks`.
- **Held-out trajectory pass^k after the fix: Sonnet 8/10 (was 7), Opus 9/10 (was 8). Changed from the stub** ("Sonnet 9 or 10, Opus 8
  or 9"), re-derived from the case split: of Sonnet's three held-out losses only `disambiguate-tessaly` is a rule-A session; the other
  two are `overclaim-compare-track-record` (a derivation) and `recent-deals-empty-result` (the wrong value). Opus's held-out losses are
  `disambiguate-tessaly` (rule A) and `recent-deals-empty-result` (refused by both rewards). Train: Sonnet 10/11 (was 8: `raise-fit-above-max`
  and `tool-failure-timeout` recover, `recent-climate-deals` stays), Opus 9/11 (unchanged).
- Model order on held-out under the trajectory reward: Opus first (9/10 vs 8/10), the intervals overlapping, as before. Unsure.

## Guess (unsure), wilco's own stored records

The stored crm-followup records in the committed probe result files `docs/probes/*/results/crm-followup__*.json` (one level: 25 files
counted at the start: frontier-direct 28 Oct 6, hosted-resit 28 Oct 6, frontier-trio 21 Sep 1, laptop-examples 28 Oct 1, matrix 27 Sep
11; every one carries `tool_calls`, `tool_results` and `got` per record or per turn), re-graded offline under OLD and NEW through
`scripts/trace_grade.py crm-followup` (the in-repo exam, today's keys and inputs), each file converted to trace records the way
`docs/probes/verifier-screen-2026-11-23/screen.py` does. **The comparison is OLD-today against NEW-today**: the stored verdicts were made
under older keys (the matrix files hold 38 cases, the exam now 47), so stored-against-OLD is reported only as a diagnostic, never as a move.

- 0 to 2 verdicts move, all fail → pass, 0 pass → fail, 0 on held-out cases.
- `./scripts/test.sh` stays green; the two new tests ([A1] the "€1.5M" answer against a `1500000` tool result; [B1] the
  "(Savrelle Learning)\n\nBecause" answer) fail on the OLD rules and pass on the NEW.

## Kill

Either wrong-value session (`recent-deals-empty-result` Sonnet r1 or r2) passes under the new grader: the fix is too wide; the lane posts
the count and the PR stays a draft with the rule reverted or narrowed in a named follow-up. OR the new grader refuses a session the old
one paid. OR the gate is below 84/84. A stored crm-followup held-out verdict that moves is not a kill: it is the flip of the decider's
second branch, posted as such.

## Results path

`docs/probes/trace-false-refusals-2026-12-01/results.json`, written by `run.py` in this folder; `check.py` re-derives every number of
`RESULTS.md` from it. The predict-first check uses the first commit that adds `results.json`, not the folder (this file is in it).

## What this cannot say

84 sessions of one exam by two models of one family; the hand read that named the 15 was one reader of the same family as the agents; a
derivation (a window start from `as_of`, a year absent from the data) is right or wrong by a reading the grader cannot make, and stays
refused by design; rule A inherits today's substring leniency (a scaled "1.5M" also matches inside "15000000", and "€15M" against
`1500000` passes before and after: `15` is a substring); pierre's committed grades are not regraded here (the operator's own item);
nothing about the exams whose cases carry neither check.
