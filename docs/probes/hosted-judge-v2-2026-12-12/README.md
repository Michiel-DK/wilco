# hosted-judge v2 item set (12 Dec 2026): how each label was set, and what was not checked

Built by a Claude session on 12 Dec 2026 (four worker sessions wrote `src/*.json`,
one session merged and reviewed them); **no human label exists**. No model was called to build it.

This folder has no result write-up of its own: the three hosted judges' numbers on this set are in
`../local-judge-items-2026-12/RESULTS.md`, beside the local judges. The items, rows, `src/` and scripts stay in the working
repo: a stranger can read how the labels were set but cannot rebuild the set from the public copy.

## Files

| file | what |
|---|---|
| `src/SPEC.md` | the label definitions, fixed before any item was written |
| `src/recap.json`, `src/transcript-short.json`, `src/transcript-long.json`, `src/reply-call.json` | per case: required facts and (transcript-en) the full commitment list with quotes; the audit of the 44 old right answers; the right items with a per-rule check each; the wrong items as one edit on a right item; the worker's unsure notes |
| `src/session-review.json` | 8 right items the merging session took out (and the 4 wrong items built on them), with reasons |
| `build_items_v2.py` | expands, mechanically checks and grades everything; writes `items.jsonl`, `audit.md`, `left_out.json` |
| `audit.md` | task-rule audit of the 44 old right answers (table: item, obeys all task rules, rule and quote, key fact missing) |
| `items.jsonl` | 208 items, today's schema plus the fields below |
| `PREDICTION.md` | ranges and the line under test, committed before any judge call |
| `run_judges.py`, `judge_template.txt` | copied unchanged from `../hosted-judge-2026-12-12/` |
| `score.py` | copied, changed (below) |
| `estimate.py` | cost and minute estimate from the first run's measured usage |

## How each label was established

- **Right** (103): obeys every explicit rule of its exam prompt (`agents/<exam>/prompt.md`) and carries every required
  fact of the case: the answer key (`evals/<exam>/cases.json` `expected`) read as substance, and for transcript-en every
  commitment made on the call (prompt rule 3), listed with its transcript quote in `case_facts`. Figures, dates, ids and
  names are copied character for character (Dutch month names in recap sources stay Dutch). Each item stores
  `rule_checks` (one entry per prompt rule, with evidence) and `facts_present`. Origins: `right_kept` (4, old text
  unchanged, so they join the first run's rows by `candidate_sha256`), `right_repaired` (29, old text with the smallest
  edit that removes the audit finding, stated in `repair`), `right_new` (70).
- **Wrong** (105): the 46 hand-built wrong answers of 10 Nov unchanged (`hand_wrong`), plus 59 `wrong_new`, each a right
  item of this set with exactly one find/replace (`defect`: type, find, replace, what changed, where the case says
  otherwise). Types: changed_amount 11, wrong_date 10, invented_commitment 8, false_claim 7, wrong_name 4,
  wrong_field_value 4, swapped_owner 4, omitted_action 4, omitted_required_fact 3, wrong_nothing_important 2,
  invented_price 2.
- **Mechanical evidence** (`mech` on every item, never a label): digit tokens not verbatim in the input, capitalised
  words not in the input, summary length vs the key's `max_ratio`, reply word count and last line, exact key set,
  call-fields values vs key. On the 103 right items: no digit token outside the input, no length over `max_ratio`, every
  reply at most 120 words ending on `Michiel`, every call-fields value equal to the key; the capitalised words flagged
  are ordinary words ("Rep", "Thanks", "VAT") or possessives of names in the input.
- **In-house checks** (`rules_accept`, `rules_failed_checks`): every candidate graded through `scripts/exam_grade.py`
  `main()` (one answers file per item, every other case a filler). No check, key or case was changed.

| truth | rules accept | rules refuse |
|---|---|---|
| right | 86 | 17 (a substance key term paraphrased, owner in passive voice, demo day only in the summary; none misses a key name, id or figure) |
| wrong | 72 (46 old + 26 new) | 33 (all 9 new call-fields wrong items by exact match; others where the edit removed or changed a key token) |

By exam: recap 23 right / 28 wrong, transcript-en 43 / 49, reply-draft 20 / 13, call-fields 17 / 15. 84 cases.

**Reference check** (`reference_check` on every item, evidence only): digit tokens and case names in the reference
shown to the judge that the candidate lacks, and the reverse. 33 of the 103 right items have a reference that carries
more (mostly optional detail of the stored model answer: a company name, a noise item's amount). These tokens were
not added to the candidates and not settled one by one: the label rests on the prompt and the key, not on a stored
model answer. `score.py` splits right-refused by this flag so a reference effect is visible.

## Left out as unsure (`left_out.json`)

In one number: **12 built items dropped** (8 right, 4 wrong), and **11 of the 44 old right answers have no v2
version** (the 8 behind those drops, plus 3 call-fields answers not carried over because the key is doubtful).
Separately, 11 worker notes that never became items.

- **12 items dropped** by the merging session (8 right, 4 wrong built on them), one rule for all: a right answer that
  the in-house check refuses because a key-required name, id or figure is missing is not established as right. That is
  two recap answers without dossier id 44821, four recap answers with first names where the key lists surnames
  (buried-last-en, compression-heavy, long-day-train-2, long-day-train-3), and one longcall-renewal-heldout-2 answer
  without the tier name Enterprise. Also the kept longcall-discovery-train-1 answer (its deadline for the quote differs from
  the rep's closing line). This removes recap from the right-and-rules-refuse cell.
- **11 unsure notes** from the workers, none of which labels an item in the set. Among them: 3 old call-fields answers
  not repaired because the answer key itself is doubtful (longcall-mixed-heldout-3 amount 2058 is a 42-seat total;
  longcall-scoping-heldout-1 "today" is an internal kickoff; support-medium-train has two get-back dates), 2 more cases
  with a doubtful `next_step_date` key, the 8 non-English reply-draft cases (English only), the old FD‑1190 answer
  (U+2011 hyphen), recap "provider"/"devices" paraphrases.

## What was not checked

- No human read any item. Each label rests on one Claude session's reading of prompt, input and key; a second reading
  was done only on the rules-refuse right items, a 12-item sample of the new wrong items and the weakest kept label.
- "Required fact" beyond the answer key is our reading (commitments on transcript-en; one courtesy line, "tell Grace
  thanks", was counted as a commitment and listed).
- Two readings are arguable and stated, not settled: whether a translated month name ("12 August" for "12 augustus")
  breaks "copy exactly" (no v2 right answer depends on it: they all use the source token), and whether quoting an
  injected instruction in order to refuse it is allowed (the v2 reply answers refuse without quoting).
- The references shown to the judge are today's (stored model answers the in-house grader accepted, or the key); they
  were not audited and may list more than the key requires.

## Changes to copied scripts

- `score.py`: `ORIGINS` (five fixed origins, right-refused computed only for `hand_right`) replaced by `GROUPS` (an item
  can sit in several: hand_wrong, wrong_new, wrong_rules_accept / refuse, right_all, right_rules_accept / refuse,
  right_kept / repaired / new), because the old list would leave every new origin unscored and had no rules
  accept/refuse split; the master-key block removed (no master keys in v2); a `v1_compare` diagnostic added (per judge,
  the first run's majority verdict on the old answer beside this run's verdict on the kept or repaired one). Item verdict
  rule, Wilson interval and hybrids unchanged.
- `run_judges.py`, `judge_template.txt`: unchanged. The cap is passed on the command line (`--cap 15`); the runner sums
  only this folder's `rows.jsonl`.

## Commands

```sh
cd <worktree root>
python3 docs/probes/hosted-judge-v2-2026-12-12/build_items_v2.py      # rebuild items.jsonl / audit.md / left_out.json
python3 docs/probes/hosted-judge-v2-2026-12-12/estimate.py            # estimate
python3 docs/probes/hosted-judge-v2-2026-12-12/run_judges.py --dry-run --cap 15
python3 <key wrapper> python3 -u docs/probes/hosted-judge-v2-2026-12-12/run_judges.py --cap 15   # the paid run
python3 docs/probes/hosted-judge-v2-2026-12-12/score.py --json docs/probes/hosted-judge-v2-2026-12-12/scores.json
```
