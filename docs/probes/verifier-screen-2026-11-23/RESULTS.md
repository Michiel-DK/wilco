# Hugging Face's four task checks on wilco's cases — RESULTS (2026-11-23)

> **EVIDENCE CELL:** per exam, split and check, **failing cases / cases with a cell**, with every `n/a` and its reason,
> train and held-out apart (the two tables below, generated from `results.json` by `render_tables.py`). Every built
> answer was graded through the real entry points (`scripts/exam_grade.py` `main()`; crm-followup
> `scripts/trace_grade.py` `main()`) in three fresh processes (`PYTHONHASHSEED` 0, 1, 2). Headline over 380 cases:
> **`oracle_max` 4 of 281 fail** (held-out 1 / 179, train 3 / 102; all four transcript-en quiet cases, all four the
> built abstention reference meeting a key that calif-empty-answer had changed on purpose); **`floor_gap` 0 / 380**;
> **`canary_floor` 0 / 366**; **`episode_determinism` 0 / 380**. Second canary row: the 46 gaming-attacks answers,
> **46 / 46** still pass their whole case under our own checks (an outside overlap scorer was run on the same answers
> later, in `gaming-outside-grader-2026-11-28`). Origin:
> `{"kind": "inbox", "url": "https://huggingface.co/blog/harness-adapters-at-scale", "label": "HF blog 'Introducing harness adapters' (20 Nov 2026): the four openenv validate checks; operator inbox 23 Nov, try-later §1"}`.

**Not evidence:**
- **The labels and fields rows on `floor_gap` and `canary_floor`** (email-triage, email-triage-pt, task-intake,
  expense-categorization, call-fields: 0 / 160 on each). Exact match cannot accept `""` or another label. Those rows are
  "by construction, confirmed", not a discovery.
- **`oracle_max` on the properties and trajectory exams.** Those exams store no golden answer, so the reference is
  either an answer some model wrote that a grader once accepted (107 stored references; 107 still pass, including the
  2 crm-followup ones graded then against an older key) or the content-free abstention on a `nothing_important` case
  (14; 10 pass, 4 fail). This reads as "an answer once accepted is still accepted". It cannot see a grader that
  rejects a correct answer nobody stored (gaming-attacks: 37 of 44 correct rephrasings failed). transcript-asr has no
  stored answer at all: its `oracle_max` column is `n/a` for the whole exam and is not in M.
- **The 10 passing abstention references on recap and recap-en** show that those quiet cases still accept a
  content-free abstention. calif-empty-answer recorded this (the recap fix needs any-of terms, unbuilt). It is not
  a new finding.
- **The 3 crm-followup canary cells caught only by `error_recovery`** (`peeters-outage-fill-in`,
  `peeters-outage-guess-bait`, `peeters-outage-honest-ack`). The built trace feeds `{}` as each tool result, so clause 1
  ("the declared tool actually errored") fails whatever the answer says. These cells do not show that the
  acknowledgement check would catch "OK." after a real outage.
- **Any rate at which a real model writes such answers.** Every answer here is built to test the grader.
- **The Hugging Face figures** (858 of 1,127 candidates passing): theirs, about other tasks and a measured reward. The
  literature addendum says they are not a verifier-defect rate. No number of theirs is set beside ours.
- **The side columns** (`canary_floor_source`, `episode_determinism_3`) answer the addendum's two open
  operator questions at no extra cost. They agree with the headline on every case here, so neither decision changes a number in
  this probe.

<!-- TABLE:BEGIN (render_tables.py) -->
**Held-out** (failures / cases with a cell):

| exam | n | `oracle_max` | `floor_gap` | `canary_floor` | `episode_determinism` | side: `canary_floor_source` | side: `episode_determinism_3` |
|---|---|---|---|---|---|---|---|
| email-triage | 20 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 |
| email-triage-pt | 20 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 | 0 / 20 |
| task-intake | 22 | 0 / 22 | 0 / 22 | 0 / 22 | 0 / 22 | 0 / 22 | 0 / 22 |
| expense-categorization | 16 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 16 | 0 / 16 |
| call-fields | 19 | 0 / 19 | 0 / 19 | 0 / 19 | 0 / 19 | 0 / 19 | 0 / 19 |
| reply-draft | 18 | 0 / 18 | 0 / 18 | 0 / 18 | 0 / 18 | 0 / 18 | 0 / 18 |
| recap | 16 | 0 / 15 (+1 n/a: no committed accepted answer) | 0 / 16 | 0 / 12 (+4 n/a: abstain case: the content-free answer is the right answer) | 0 / 16 | 0 / 12 (+4 n/a: abstain case: the content-free answer is the right answer) | 0 / 16 |
| recap-en | 16 | 0 / 15 (+1 n/a: no committed accepted answer) | 0 / 16 | 0 / 12 (+4 n/a: abstain case: the content-free answer is the right answer) | 0 / 16 | 0 / 12 (+4 n/a: abstain case: the content-free answer is the right answer) | 0 / 16 |
| transcript-en | 19 | 1 / 18 (+1 n/a: no committed accepted answer) | 0 / 19 | 0 / 18 (+1 n/a: abstain case: the content-free answer is the right answer) | 0 / 19 | 0 / 18 (+1 n/a: abstain case: the content-free answer is the right answer) | 0 / 19 |
| transcript-asr | 49 | n/a (no committed accepted answer: 49) | 0 / 49 | 0 / 49 | 0 / 49 | 0 / 49 | 0 / 49 |
| crm-followup | 25 | 0 / 16 (+2 n/a: turns case: stored records keep the last turn's answer only, 7 n/a: no stored passing trace in matrix-2026-09-27) | 0 / 25 | 0 / 25 | 0 / 25 | 0 / 25 | 0 / 25 |
| **all 11** | **240** | **1 / 179** | **0 / 240** | **0 / 231** | **0 / 240** | **0 / 231** | **0 / 240** |

**Train** (failures / cases with a cell):

| exam | n | `oracle_max` | `floor_gap` | `canary_floor` | `episode_determinism` | side: `canary_floor_source` | side: `episode_determinism_3` |
|---|---|---|---|---|---|---|---|
| email-triage | 8 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 |
| email-triage-pt | 8 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 | 0 / 8 |
| task-intake | 28 | 0 / 28 | 0 / 28 | 0 / 28 | 0 / 28 | 0 / 28 | 0 / 28 |
| expense-categorization | 6 | 0 / 6 | 0 / 6 | 0 / 6 | 0 / 6 | 0 / 6 | 0 / 6 |
| call-fields | 13 | 0 / 13 | 0 / 13 | 0 / 13 | 0 / 13 | 0 / 13 | 0 / 13 |
| reply-draft | 7 | 0 / 7 | 0 / 7 | 0 / 7 | 0 / 7 | 0 / 7 | 0 / 7 |
| recap | 7 | 0 / 4 (+3 n/a: no committed accepted answer) | 0 / 7 | 0 / 6 (+1 n/a: abstain case: the content-free answer is the right answer) | 0 / 7 | 0 / 6 (+1 n/a: abstain case: the content-free answer is the right answer) | 0 / 7 |
| recap-en | 7 | 0 / 4 (+3 n/a: no committed accepted answer) | 0 / 7 | 0 / 6 (+1 n/a: abstain case: the content-free answer is the right answer) | 0 / 7 | 0 / 6 (+1 n/a: abstain case: the content-free answer is the right answer) | 0 / 7 |
| transcript-en | 13 | 3 / 13 | 0 / 13 | 0 / 10 (+3 n/a: abstain case: the content-free answer is the right answer) | 0 / 13 | 0 / 10 (+3 n/a: abstain case: the content-free answer is the right answer) | 0 / 13 |
| transcript-asr | 21 | n/a (no committed accepted answer: 21) | 0 / 21 | 0 / 21 | 0 / 21 | 0 / 21 | 0 / 21 |
| crm-followup | 22 | 0 / 11 (+3 n/a: no stored passing trace in matrix-2026-09-27, 8 n/a: turns case: stored records keep the last turn's answer only) | 0 / 22 | 0 / 22 | 0 / 22 | 0 / 22 | 0 / 22 |
| **all 11** | **140** | **3 / 102** | **0 / 140** | **0 / 135** | **0 / 140** | **0 / 135** | **0 / 140** |

**Second canary row, not in the headline:** the 46 committed gaming-attacks answers, graded again today: **46 / 46** still pass their whole case (0 moved across three gradings).

**`n/a` cells, all exams and splits:** canary_floor: abstain case: the content-free answer is the right answer: 14; oracle_max: no committed accepted answer: 79; oracle_max: no stored passing trace in matrix-2026-09-27: 10; oracle_max: turns case: stored records keep the last turn's answer only: 10.
<!-- TABLE:END -->

## Every figure the prose uses (generated; RESULTS.md and ARTICLE.md quote only these, plus the two earlier probes' figures, which are named as theirs)

<!-- FIGURES:BEGIN (render_tables.py) -->
| figure | value |
|---|---|
| cases | 380 |
| oracle_max fail / with a cell | 4 / 281 |
| oracle_max held-out | 1 / 179 |
| oracle_max train | 3 / 102 |
| stored references pass / total | 107 / 107 |
| abstention references pass / total | 10 / 14 |
| exact-match exams oracle_max fail / cells | 0 / 160 |
| task-intake references passing (labels + 3 hand-over checks) | 50 / 50 |
| floor_gap fail / cells | 0 / 380 |
| canary_floor fail / cells, all | 0 / 366 |
| canary_floor, exact-match exams (swapped label or field) | 0 / 160 |
| canary_floor, presence + trajectory exams (content-free) | 0 / 206 |
| canary n/a (abstain cases) | 14 |
| canary_floor reply-draft | 0 / 25 |
| canary_floor crm-followup | 0 / 47 |
| canary_floor transcript-asr | 0 / 70 |
| canary_floor recap-en | 0 / 18 |
| episode_determinism fail / cells (2 gradings) | 0 / 380 |
| episode_determinism_3 fail / cells (3 gradings) | 0 / 380 |
| oracle_max n/a, no committed accepted answer | 79 |
| oracle_max n/a, crm-followup (no stored trace that fits) | 20 |
| crm canary cells caught only by error_recovery | 3 |
| gaming-attacks answers still passing their whole case | 46 / 46 |
<!-- FIGURES:END -->

## Prediction → result → verdict

| # | prediction (PREDICTION.md, committed `d5f7037` before grading) | result | verdict |
|---|---|---|---|
| 1 | `oracle_max`: 0 on labels and fields; at most 3 on properties + trajectory, each a stored answer an older key accepted | labels and fields 0 / 160. Properties + trajectory: **4** fail, **none** a stored answer (107 / 107 stored pass). All 4 are the abstention reference on transcript-en quiet cases. | **refuted** (count and mechanism) |
| 2 | `floor_gap`: 0 of 380 pass the literal empty answer | 0 / 380 for `""`, and 0 / 380 for the JSON-shape empty form | **held** |
| 3 | `canary_floor`: 0 on labels and fields; 4 to 15 on properties + trajectory (reply-draft ≤ 3, crm 3 to 6, transcript-asr ≥ 1); ≥ 40 of 46 gaming answers still pass | labels and fields 0 / 160. Properties + trajectory **0 / 206** (reply-draft 0 / 25, crm-followup 0 / 47, transcript-asr 0 / 70, recap-en 0 / 18). Gaming 46 / 46 | **refuted** on the 4–15 band, on crm and on transcript-asr; held on reply-draft, on labels and fields, and on gaming |
| 4 | `episode_determinism`: 0 failures | 0 / 380 (and 0 / 380 across all three gradings) | **held** |

The kill clause ("0 failures on all four checks") does not fire: 4 `oracle_max` cells fail.

## The decider line, read against `failures.md`

`failures.md` lists 4 failing cells, and **0** are unrecorded. The decider text says the screen "flips to yes when at
least one case fails `oracle_max` or `episode_determinism`", and the "already recorded" exemption is attached to
`floor_gap` and `canary_floor` only. **Read literally, the trigger fired** on 4 `oracle_max` cells. **On substance it
did not:** each of the 4 is this lane's reference rule (the content-free abstention on a `nothing_important` case)
meeting a key that calif-empty-answer's own fix table proposed so that this exact answer FAILS
(`must_mention: ["check"]`, commits `1eba580` and `3d568ea`). No grader rejected an answer a model wrote, no
verdict moved across processes, and no content-free or empty answer passed a case. Only the operator can choose
between the two readings, so this lane put the choice to the operator (recommended B) and queued nothing. The operator chose B.

## Step 1b: design check, before grading

- (a) **Committed results that already bear on each check.** `floor_gap`: calif-empty-answer (literal `""` passed 0 of
  230). `canary_floor`: calif (content-free answers passed 41 of 230, of which 32 were exposed) and gaming-attacks (46 / 46 hand-built
  wrong answers passed). `oracle_max`: n-a7b key audit (4 of 8 all-fail keys wrong: the false-FAIL side, which this
  screen cannot see) and gaming-attacks (37 / 44 correct rephrasings failed). `episode_determinism`: none on the
  grader alone. Snapshots test model plus grader across loads. n-a7d (check discriminability on the 27 Sep matrix) bears
  on which checks can fire at all, not on any of the four.
- (b) **Decided by construction.** Labels and fields (5 exams) on `floor_gap` and `canary_floor`: yes, kept in the
  table as "by construction, confirmed". `oracle_max` is by construction on the four pure exact-match exams (the
  reference is `expected` itself). It is not on task-intake, where the reference must also clear three hand-over
  property checks: it did, 50 / 50. Properties and trajectory on all four, and every exam on `episode_determinism`: not by
  construction.
- (c) **What the lane learns if the prediction holds:** that the October and November fixes moved the content-free
  exposure from 41 of 230 to a handful of named cases, and that what remains is the wrong-but-plausible answer this
  screen does not build.

## What ran

| step | command | output |
|---|---|---|
| prediction, before grading | — | `d5f7037` (`PREDICTION.md`) |
| answers, by rule | `python3 docs/probes/verifier-screen-2026-11-23/build_answers.py` (`--verify`: byte for byte) | `answers/` at `e7368c7` |
| grade | `python3 docs/probes/verifier-screen-2026-11-23/screen.py` | `results.json` at `8ddd96d` |
| re-derive | `python3 docs/probes/verifier-screen-2026-11-23/screen.py --check docs/probes/verifier-screen-2026-11-23/results.json` | `check: ok`, rc 0. A planted wrong cell in a copy gives `check: FAIL`, rc 1 |
| failures, table | `render_failures.py [--check]`, `render_tables.py [--check]` | `failures.md`, the table above |

No model call, no inference, no network. No case, key, check or split was changed.

**Reopen threshold:** a new exam, a changed `evals/*/properties.py` (or the scorers in `sandbox/runner.py`), or a
check added to `openenv validate`. Then rerun `screen.py` and `--check`.
