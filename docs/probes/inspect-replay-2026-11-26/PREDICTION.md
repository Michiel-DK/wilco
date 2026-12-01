# inspect-replay
Written 25 Nov 2026 by the scope job, before anything was installed or graded. Reader question C1.
Committed 26 Nov 2026 by the lane `lab-wilco-inspect-replay`, verbatim from the brief, before any answer was graded by either grader.
(The Inspect venv was installed a few minutes before this commit; nothing was graded.)

origin: {"kind": "repo", "url": "https://github.com/UKGovernmentBEIS/inspect_ai", "label": "can a team rerun our exams in a widely used outside evaluation framework; Inspect picked for single-turn exams, Harbor already sits in lab-wilco-hf-adapter-modal"}

**Arms, all on the same recorded texts.** W: `wilco grade <exam> <answers>` (scripts/exam_grade.py). I-stock: Inspect with a replay
solver that returns the recorded text, scored by Inspect's built-in scorers with no code beyond the target (`match`, `includes`,
`exact` against the case's expected JSON as a string; for call-fields also one target per field with `includes`). I-plain: one
Inspect `@scorer` of at most 30 lines doing plain field equality after `json.loads`, no number or date normalisation: what a team
writes in an afternoon. Recap: no stock scorer expresses its properties without a judge model; if that holds, recap is reported as
"not portable without a judge" and no recap verdict is scored by Inspect.

**Numbers (unsure).** Gate: W reproduces every committed `*.graded.json` verdict (the probe's own `validate_replay.py` did 32/32 and
23/23). call-fields, per answer file of 32 cases: I-stock `exact` disagrees with W on 15 to 32 (formatting), `includes` per field on
2 to 8; I-plain on 1 to 5, every disagreement in the normalisation class (amount and currency forms, "next Tuesday" style dates,
"not stated").

**Classes.** Each disagreement gets one: normalisation (W's `numnorm` or alias rule accepts, plain equality does not), format (text
around the JSON, key order, quoting), real (the answer is wrong and one grader accepts it). Prediction: 0 real.

**Kill.** W misses one committed verdict: the replay is not a witness; nothing is posted but the miss.

**What this cannot say.** Anything about another model's text or a judge-scored exam; whether Inspect's request path changes answers
(not exercised).

**Step 1b design check (lane, before grading).** The `exact` arm is nearly decided by construction (a JSON string compared to free
text): it is run and labelled so, not leaned on. The open number is I-plain's disagreement count and its classes. The I-plain scorer
lives in this folder as an outside team's code; nothing under `sandbox/` imports it (gotcha 5).
