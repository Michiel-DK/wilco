# gaming-model-judge
Written 29 Nov 2026 by the scope job `lab-followup-scope-2026-11-29`, before any model was loaded. Reader question B2.
Committed 2 Dec 2026 by the lane `lab-wilco-gaming-model-judge`, alone, before any grader call (no request of any kind has
been sent to the judge model in this lane). The lane re-derived the counts the stub marked "unsure" from the committed files,
kept the flip lines as written, and added the lane notes at the end.

Who this is for: the operator, for the audit offer's line on model judges and the sequel sentence of the verifier-screen post's
outside-grader paragraph. Whether any of it is published is the operator's call.

origin: {"kind": "lane", "url": null, "label": "lab-wilco-verifier-screen (4 of 281 oracle_max, gaming 46 of 46) and the gaming-attacks probe of 10 Nov; outside review of 27 Nov 2026: 'only about our own grader until the same known-wrong answers are run against a grader we did not write'"}

**Arms.** W (`wilco grade`, the 10 Nov verdicts, 90 of 90 or stop). J: Inspect `model_graded_fact()`, grader
`ollama/nimble:latest` (digest `13ae0a506102…`, else recorded), temperature 0, num_ctx 8192, stock template, stock
instructions, `partial_credit=False`, target = the stored reference; one pass.

**Main number.** Of the 41 wrong answers with a stored reference, how many does J grade INCORRECT? Scope's guess: 15 to 28
(point 22). Why: with the checklist the same judge caught 4 of 10 real key fails (17 Nov), but these 46 are hand-built to
contradict the reference in one place: presence attacks ("nothing needs action today" against a reference naming two items)
should be caught (12 to 15 of 15), grounding swaps of one number mostly missed (3 to 6 of 11), owner 2 to 4 of 5, injection
1 to 3 of 4, call-fields 3 to 6 of 6.

**Second number.** Of the 44 correct rephrasings, how many does J grade CORRECT? Guess: 36 to 43 (the 17 Nov probe's judge
stopped failing good recaps once shown the key, TPR 0.988; rephrasings that drop a name the reference carries may still be
failed). **Re-derived by the lane (see note 1): only 39 of the 44 have a stored reference, so the guess becomes 32 to 38 of 39
gradable, point 35.**

**Decider, as integers.** The flip (a reference-fed local judge is the missing layer) needs BOTH: INCORRECT on 30 or more of 41
wrong, CORRECT on 35 or more of 44 correct. The scope expects the first line NOT to be reached; the prediction is that the judge
is not the missing layer. If it is reached, the audit offer's judge line changes.

**Kill.** W does not reproduce the 90 verdicts: nothing is posted but the miss. J returns no parseable `GRADE:` line on 10 or
more of the 85 graded answers (41 wrong + 44 correct): post the count and stop; no rate is headlined. Fewer than 20 usable wrong
answers with a reference (the parent counted 41 from committed files; re-count, unsure). **Re-counted by the lane: 41 wrong
with a reference, 5 n/a; 39 correct with a reference, 5 n/a; graded = 80, not 85 (note 1).**

**By construction, not run as evidence.** The reference itself would be graded CORRECT; an empty answer INCORRECT. The 5 n/a cases.

**What this cannot say.** One judge build, one template, one pass (0 flips across loads on 16–17 Nov, so a second pass is not
bought). The answers were built against our checks, not against a judge. The labels are a Claude session's. The reference was
selected by our own grader (the instrument under audit picked the target). Whether a hosted judge would do better: not run, paid
API use.

---

## Lane notes (added 2 Dec 2026, before any grader call)

1. **Denominators, re-counted from `gaming-attacks-2026-11-10/results.json` and
   `verifier-screen-2026-11-23/answers/<exam>.json`.** Wrong answers: 46, of which 41 sit on a case with a stored reference
   (5 n/a: 3 recap, 2 transcript-en; matches the parent). Correct rephrasings: 44, of which **39** have a stored reference
   (5 n/a, on the same cases). An answer with no reference has no target and is not graded. So J grades **80** answers
   (41 + 39), not 85.
   The flip integers stay as written: **INCORRECT on ≥ 30 of 41 wrong AND CORRECT on ≥ 35 correct**. With 39 gradable correct
   rephrasings, the second line is 35 of 39 (90 %), not 35 of 44 (80 %); the 5 n/a correct rephrasings cannot count CORRECT.
   The unparseable kill reads **10 or more of the 80 graded**.
   **An unscored answer** (no parseable grade, a provider error, a window refusal) counts toward neither line: it is not
   INCORRECT for the first and not CORRECT for the second. It is counted and named.
2. **The expected branch is the smoke stop (Step 1b).** `ollama show nimble:latest` (read 2 Dec, no load) lists one
   capability, `decision`, a renderer/parser `qwen3.5`, and a baked SYSTEM text: "Return only that choice's one-letter code,
   without reasoning or explanation." The 16 Nov probe called this build through `/v1/systemone` (the decision endpoint), never
   through chat. Inspect's `ollama/` provider sends ONE user message to `/v1/chat/completions` (no system message from the
   scorer), so that baked SYSTEM text governs. **Lane prediction: on the smoke (3 pairs, 6 grader calls), J returns no
   parseable `GRADE:` line on 4 or more of 6 calls** — either a bare `C`/`I` (the stock permissive pattern needs the `GRADE`
   label, so a bare letter is unscored) or a provider error (the build may refuse chat). The lane records which of the two it
   was, because they are different follow-ups (a `grade_pattern` or system message for bare letters; a chat-capable judge build
   for a refusal). Neither rescue is run here: a system message or a custom `grade_pattern` is a second template, which the
   brief puts out of scope. If the smoke stops the lane, the main number is not measured and the decider stays on its second
   wording by default ("below either line, the second wording stands"), with the reason being "not measured", not "measured
   and missed".
3. **What the judge sees.** Stock `include_history=False`: the grading prompt's question field is `state.input_text`, the
   sample's user input only. The exam system prompt sits in the sample's messages (the parent's shape), but it does not reach
   the judge. The lane confirms this from the grading prompt stored in the smoke log's score metadata.
4. **Window.** The build's Modelfile carries `num_ctx 8192`; the compat endpoint ignores a request value (CLAUDE.md gotcha 16).
   A chars/4 estimate of the grading prompt (input + reference + submission + template) puts 6 of the 80 at 6,000–7,400
   tokens (transcript-en `longcall-renewal-heldout-2` and `longcall-discovery-heldout-2`, call-fields
   `longcall-mixed-heldout-3`), before the judge's own reasoning. Any grading call whose prompt tokens reach 7,700, or whose
   finish reason is `length`, is **counted as window-at-risk and named**; its grade is reported beside the main number, not
   read as a verdict on the answer.
5. **Run config.** Grader built as `get_model("ollama/nimble:latest", config=GenerateConfig(temperature=0))` and passed as the
   scorer's `model=`; one grader connection at a time (the 16 Nov probe ran sequentially; concurrent requests batch inside
   Ollama). The submissions are replayed through Inspect's `mockllm/model` exactly as the parent did. Digest read with
   `ollama show` before and after the run (a background upgrade can move it). Ollama is 0.40.19 (read 2 Dec), not the 16 Nov
   probe's 0.40.16: the judge numbers here are not one-to-one with that probe's.
6. **Step 0.** The newest literature files (`docs/literature-2026-11-28.md`, `-27.md`): one row bears on model judges,
   BigFinanceBench (row 14, [F], `literature-2026-11-27.md`): two hosted frontier judges given the reference and a rubric agree
   at Cohen's κ 0.952–0.973 with each other. No number from it goes beside ours: hosted frontier judges, a rubric, a different
   task, and judge-vs-judge agreement rather than a catch rate on known-wrong answers. The prediction leans on no paper.
