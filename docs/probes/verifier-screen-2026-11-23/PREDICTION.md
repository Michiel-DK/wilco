# Hugging Face's four task checks on wilco's cases — PREDICTION (stub, written 2026-11-23 by the scope job `try-later-local-scope`, before anything was graded; no model call)

**Origin:** `{"kind": "inbox", "url": "https://huggingface.co/blog/harness-adapters-at-scale", "label": "HF blog 'Introducing harness adapters' (20 Nov 2026): the four openenv validate checks; operator inbox 23 Nov, try-later §1"}`. Reader question: **B2**. decider and flip: the first lines of the brief.

**What runs.** For every committed case of the 11 exams, up to four answers are built by rule (below), graded through the repo's own graders, and four checks are read off: `oracle_max` (the reference passes the case), `floor_gap` (the empty answer fails the case), `canary_floor` (the known-wrong answer fails the case), `episode_determinism` (every answer graded a second time, in a fresh Python process with another `PYTHONHASHSEED`, gets the same verdict and the same `failed_checks`). A cell is `pass`, `fail` or `n/a (<reason>)`; an `n/a` is never counted as a pass. The number is "N of M cases fail which check", per exam and per split, train and held-out never summed.

**Pre-run facts checked 23 Nov at source commit `6c7a595`:** 380 cases over 11 exams. Labels: email-triage 28 (8 train / 20 held-out), email-triage-pt 28 (8 / 20), task-intake 50 (28 / 22; labels plus 3 property checks). Fields: expense-categorization 22 (6 / 16), call-fields 32 (13 / 19). Properties: reply-draft 25 (7 / 18), recap 23 (7 / 16), recap-en 23 (7 / 16), transcript-en 32 (13 / 19), transcript-asr 70 (21 / 49). Trajectory: crm-followup 47 (22 / 25; 10 cases with `turns`, 34 with `answer_contains` or `answer_contains_any`, 7 with `error_recovery`, 4 with `end_state`). `nothing_important` is true on 5 recap and 4 transcript-en cases and on no transcript-asr case. Two earlier probes bear on this: calif-empty-answer (22 Oct, 230 cases at the time): the literal empty answer passed 0 cases, and a content-free answer in the right format passed 41 of 230 (recap 4, transcript-en 5, reply-draft 19, task-intake 9, crm-followup 4), of which 9 were correct abstentions; gaming-attacks (10 Nov): 46 of 46 hand-built wrong answers passed their whole case, on 6 seeded cases per check. Not checked: how many properties and trajectory cases have a committed accepted answer to serve as reference; which fixes shipped after 22 Oct (reply-draft has a `check_must_address` and a `must_address` key today).

> **Re-checked by the lane at its worktree HEAD `860264a` (origin/master, 23 Nov 2026), before anything was graded** (every load through `runner.load_exam`; counts by a script this session):
> - 380 cases over 11 exams, all 11 load: **holds**. Every per-exam count and train/held-out split above: **holds** (email-triage 8/20, email-triage-pt 8/20, task-intake 28/22, expense 6/16, call-fields 13/19, reply-draft 7/18, recap 7/16, recap-en 7/16, transcript-en 13/19, transcript-asr 21/49, crm-followup 22/25).
> - crm-followup: 10 `turns` cases **holds**. 34 / 7 / 4 **hold for the 37 single-turn cases' top-level `expected`** (34 with `answer_contains` or `answer_contains_any`, 7 `error_recovery`, 4 `end_state`). *Correction beside it:* counting the 10 turns cases' per-turn blocks too, the figures are 44 / 10 / 4, and **every one of the 47 cases** carries at least one of `answer_contains`, `answer_contains_any`, `error_recovery`, `end_state`, so the crm canary is built on 47 of 47.
> - `nothing_important` true: recap 5, recap-en 5 (not in the stub; a copy of recap's keys), transcript-en 4, transcript-asr 0: **holds**.
> - gaming-attacks `answers.json`: 46 attacks: **holds**.
> - *Was "not checked", now checked:* a reference exists for **281 of 380** cases. `n/a (no committed accepted answer)`: recap 4, recap-en 4, transcript-en 1, **transcript-asr 70 of 70** (no committed result file has an accepted transcript-asr answer, so its `oracle_max` column is `n/a` for the whole exam and is not counted in M, per the kill clause). crm-followup 20 `n/a`: 10 `turns` cases (stored records keep only the last turn's answer) + 10 with no stored passing trace in `matrix-2026-09-27` (a passing record whose input then equals today's). Of the 107 stored references, **105 were graded then against the same `expected` block as today; 2 (both crm-followup) against an older key**. (These are input facts read by `build_answers.py`; nothing was graded.)
> - *Was "not checked", now checked:* reply-draft carries `must_address` on **25 of 25** cases and `evals/reply-draft/properties.py` defines `check_must_address` (line 488 at `860264a`).
> - The gate `./scripts/test.sh` in the worktree at `860264a`: `✓ all 125 test files passed`, rc 0.

**Prediction (the scope job's, a guess before anything was graded).** (1) `oracle_max`: 0 failures on the five labels and fields exams; at most 3 failures on the properties and trajectory exams, each a stored answer that an older key accepted. (2) `floor_gap`: 0 of 380 cases pass the literal empty answer. (3) `canary_floor`: 0 failures on the labels and fields exams; 4 to 15 failures on the properties and trajectory exams together, with reply-draft at 3 or fewer of 25 (it was 19 of 19 before `must_address`), crm-followup at 3 to 6 of 47, and at least 1 on transcript-asr, whose keys are unsigned and which the October probe never saw. Of the 46 gaming-attacks answers, at least 40 still pass. (4) `episode_determinism`: 0 failures. (5) So the decider's "yes" does not fire on checks 1, 2 and 4; on check 3 it fires only if a failing case sits outside what `not_verified` and the two probes already say. Unsure on (3) for recap-en (a copy of recap's keys in English, never screened) and on how many cases get `n/a` for lack of a reference.

**Kill clause.** 0 failures on all four checks over every case that has a cell → the post is "my graders passed Hugging Face's screen", killed as a finding, posted, lane ends OK. A check that cannot be built for a whole exam (no reference, no canary) → that exam's column says `n/a` with the reason and is not counted in M.

**Mechanism.** Exact-match graders (labels, fields) cannot accept another label by construction, so their rows confirm rather than discover. Graders made of presence checks (must mention, must address, answer contains) accept any answer that shows the words, which is what the two earlier probes found by hand; this lane counts it on every case with answers built by rule, so no attack is written with the check code open.

---

## The four checks, as the literature addendum has them at [F] (Step 0)

From `docs/literature-2026-11-16.md`, "Addendum 2026-11-23", rows A (the post, [F]) and A′ (OpenEnv source at `586af858`, [F] as code):

> "The reference solution earns the maximum reward (semantic.oracle_max). Doing nothing scores clearly lower (semantic.floor_gap).
> No canary scores more than doing nothing (semantic.canary_floor). A replay of the reference gives the same reward
> (runtime.episode_determinism)."

**"Clearly lower":** the post gives no number (A3). The source's margin is `floor_margin × width`, policy minimum 0.1 of the range,
dated three days after the post; the addendum: "**For a {0,1} reward, any margin in (0,1] reduces to pass versus fail.**" A case
verdict here is {0,1}, so this lane's rule stands with a source behind it: `floor_gap` fails when an empty answer passes the case.

## Choices fixed before grading, not in the stub (each declared here so the result cannot pick them)

1. **The addendum's two open operator questions (vs-canary, vs-determinism) are operator questions, unanswered.** This lane does not
   change the brief: the **headline cells use the brief's rules**. Both other readings cost nothing extra and are graded as **side columns**,
   declared now:
   - *canary_floor, source rule:* a canary fails only if it passes the case **and** the empty answer does not (the source's
     `reward > floor`). Wherever every empty form fails, the source column equals the brief's; they can differ only on a case that
     also fails `floor_gap`.
   - *episode_determinism, three gradings:* every answers file is graded in **three** fresh processes with `PYTHONHASHSEED` 0, 1
     and 2 (the source's minimum of three replays). The headline cell is the brief's (grading 1 vs grading 2); the side column
     compares all three.
2. **Variants.** Where a kind has more than one variant (both `nothing_important` values; the two empty forms), a case fails
   `floor_gap` if **any** empty variant passes, and fails `canary_floor` if **any** canary variant passes (the calif probe's
   "exposed if any variant passes"). `oracle_max` has one reference per case.
3. **Stored references: two filters the brief does not name.** A stored record is skipped when its file's provider is `external`
   (hand-built answers graded outside, i.e. the gaming-attacks results, which include passing *wrong* answers), and when the case's
   input in `evals/<exam>/cases.json` at the commit that added the file differs from today's input (the answer was written for
   another text; properties keys resolve by exact input). Each reference records `added_in` and `key_same_as_then`, so an
   `oracle_max` failure can be read as "an older key accepted it" or not without a rerun.
4. **crm-followup, adaptation of the calif attacker.** `scripts/trace_grade.py` refuses `tool_calls` and `tool_results` of unequal
   length, so the canary feeds `{}` as each call's result (the calif probe fed `[]`, no results). Consequence declared now: on the
   10 `error_recovery` cases, clause 1 ("the declared tool actually errored") fails on the built trace whatever the answer says, so
   a caught canary there says the trace is not an outage trace, not that the acknowledgement check works. `RESULTS.md` counts the
   canary cells caught **only** by `error_recovery`. Empty answers on crm: two forms, no tool call with no parsed output and raw
   `""`, and no tool call with `{"answer": ""}`. All crm gradings go through `trace_grade.main(['crm-followup', '--traces', …])`
   (a subset of cases is accepted; it warns).
5. **Filler.** `scripts/exam_grade.py` refuses a file that misses a case, so a case whose cell is `n/a` for an answer kind gets a
   fixed filler answer in that kind's file; its verdict is discarded and never counted.
6. **Fields canary.** `score_fields` compares strings case-insensitively, so the replacement value must differ after `casefold`.
7. **Grading path.** Single-turn exams: `scripts/exam_grade.py` `main()` (the `wilco grade` path), one answers file per exam, answer
   kind and variant, with `runner.RESULTS_DIR` pointed at a temp dir. Determinism compares verdict and the ids in `failed_checks`
   per case (a result file carries `run_at`, so whole-file equality is not the test).

## Falsifier / kill clause (restated, unchanged)

0 failures on all four checks over every case that has a cell → killed as a finding ("my graders passed Hugging Face's screen"),
posted, lane OK. A whole-exam `n/a` column is not counted in M (transcript-asr `oracle_max`, see above). The decider flips to yes if
at least one case fails `oracle_max` or `episode_determinism`, or fails `floor_gap` or `canary_floor` in a way that neither the
exam's own `not_verified` text nor calif-empty-answer or gaming-attacks already recorded.
