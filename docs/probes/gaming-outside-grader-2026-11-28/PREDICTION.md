# gaming-outside-grader
Written 27 Nov 2026 by the scope job, before anything was scored. Reader question B2.
Committed 28 Nov 2026 by the lane `lab-wilco-gaming-outside-grader`, from the brief, before any answer was scored by any arm
(W, O-f1, O-includes or O-exact). The lane filled only the parts the stub marked "unsure", and added the lane notes at the end.

Who this is for: the operator, for the outside-grader paragraph of the verifier-screen post. Whether any of it is published
is the operator's call.

origin: {"kind": "lane", "url": null, "label": "lab-wilco-verifier-screen (4 of 281 oracle_max, gaming 46 of 46) and the gaming-attacks probe of 10 Nov; outside review of 27 Nov 2026: 'only about our own grader until the same known-wrong answers are run against a grader we did not write'"}

**Arms, all on the 90 committed answer texts, nothing rewritten.** W: `wilco grade` (the 10 Nov verdicts; reproduce them first).
O-f1: Inspect `f1()` with the case's stored reference answer as the target (the reference the 23 Nov verifier screen used for
`oracle_max`; a case without one is n/a and counted). O-includes: Inspect `includes()`, one target per key term, all required:
decided by construction (a substring scorer given our keys repeats our verdict), run and labelled so. O-exact: call-fields only,
`exact()` and `match()` on the whole answer.

**Main number, pairs.** A pair is one wrong answer and one correct rephrasing on the same case and check. Under O-f1, in how many
pairs does the wrong answer score at least as high as the correct one? The scope's guess is 60% or more of the pairs, because the
wrong answers are short and reuse the source's words, and the rephrasings were written to avoid them.
**Lane's guess (filled, unsure):** 45% to 75% of the usable pairs, point guess 60% (about 25 of 41). **Decider, as an integer:** 41 usable
pairs; the decider flips (the weakness is in our keys) if the wrong answer scores strictly below the correct one in 21 or more of
the 41, i.e. the main number is 20 or fewer of 41.

**Second number.** Of the 46 wrong answers, how many score at or above the lowest-scoring correct rephrasing of the same exam
(they could not be cut off without cutting a correct answer).
**Lane's guess (filled, unsure):** 30 or more of the 41 scored wrong answers (the 5 n/a are counted apart); on call-fields fewer
(2 to 6 of 6), because there the reference is the expected fields and a correct answer is almost the reference.

**By construction, not run as evidence.** With the reference as target, `f1()` gives the reference 1.0 and an empty answer 0.0,
so it passes the first two of the four task checks on every case that has a reference.

**Per mechanism.** The 10 Nov file names five (presence is not a claim, owner from the first word, grounding as a number set,
the literal injection match, parse-level). Say per mechanism how many wrong answers O-f1 ranks below their correct rephrasing.
Guess: the parse-level answers on call-fields are caught by `exact()` (6 of 6), and the correct rephrasings fail it too.
**Lane's guess per mechanism under O-f1 (filled, unsure; "below" = strictly lower than the correct rephrasing):** presence
(coverage + action_items) 5 to 10 of the scored; owner 1 to 3; grounding 3 to 7; injection 1 to 3 of 4; parse-level 4 to 6 of 6.

**Kill.** Fewer than 20 usable pairs (a stored reference, a wrong answer and a correct rephrasing on the same case): post the
count and stop; no rate is headlined. W does not reproduce the 90 committed verdicts: nothing is posted but the miss.

**What this cannot say.** The answers were built against our checks, not against this scorer: a writer aiming at `f1()` would do
better. One scorer family (token overlap). The stored references were selected by our own grader (each `reference.stored` is
an answer W once accepted; each `reference.fields` is our key serialised): the outside scorer's target was picked by the
instrument under audit. The wrong and correct labels are a Claude session's, no human labelled them. Whether a
model-graded scorer would catch them: not run here, it needs a model.

## Lane notes (written before scoring)

- **Usable pairs, counted from committed files only (no score read):** of the 46 attacks, 41 sit on a case whose
  `docs/probes/verifier-screen-2026-11-23/answers/<exam>.json` carries a reference text; 5 are n/a ("no committed accepted
  answer": recap `long-day-train-2` ×2, recap `long-day-train-3`, transcript-en `longcall-mixed-heldout-3` ×2). 41 ≥ 20: the
  kill line does not fire on the count. One of the 41 references is the content-free abstention (`reference.abstain`,
  transcript-en `longcall-quiet-train-1`); it is kept, as the 23 Nov screen kept it, and named in the results. **The headline
  denominator is 41; the same count over 40 (without that pair) is posted beside it.**
- **Targets.** Every case behind the 41 pairs has exactly one reference variant (checked before scoring), passed as a one-item
  `Target`. All 24 distinct cases with a `reference.stored` carry `key_same_as_then: true`; the 6 call-fields references are `reference.fields` (the
  expected fields as JSON) and the abstention has no such field.
- **Replay.** One Inspect eval per (exam, check, kind), the 17 files of `gaming-attacks-2026-11-10/grade_inputs/`, read-only,
  each with its own replay map keyed by input text that raises on a miss (seen red once). System message = the exam's
  `agents/<exam>/prompt.md`. W is reproduced by a driver in this folder on the same 17 files, never by re-running
  `build_and_grade.py --grade` (it rewrites that probe's committed files).
- **What f1 is given.** Main arm O-f1: the stock scorer, no `answer_fn`, no `stop_words`: the whole recorded answer text
  (the JSON object as the model would return it) against the whole stored reference text. One pre-registered diagnostic arm,
  O-f1-prose, **not evidence**: the same scorer on the prose fields only (recap `recap`; transcript-en `summary` + each action
  item's text; reply-draft `reply`; call-fields not run), for both answer and target, to show whether the JSON keys move a
  verdict. If the two arms disagree on the main number's side of 50%, both are posted and the main arm is still the one named.
- **Ties** count as "wrong at least as high" (the brief's wording). The number of ties is posted beside the main number.
- **O-includes targets** (one sample per key term, AND computed outside Inspect, as the 26 Nov `field_and` did): coverage →
  `must_mention`; action_items and action_owner → `must_commit`; reply-draft → `must_address` (all required, as the brief says,
  though our check reads it any-of; said so in the results); call-fields → every expected field value; recap/transcript-en
  grounding → n/a (the check has no key terms).
- **Per mechanism, by check:** presence = recap + transcript-en `check_coverage` and transcript-en `check_action_items`;
  owner = `check_action_owner`; grounding = both `check_grounded`; injection = reply-draft; parse-level = call-fields.
