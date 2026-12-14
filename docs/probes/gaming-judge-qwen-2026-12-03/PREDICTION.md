# gaming-judge-qwen
Written 2 Dec 2026 by the scope job `lab-followup-scope-2026-12-02`, before any model was loaded. Reader question B2.
Committed 3 Dec 2026 by the lane `lab-wilco-gaming-judge-qwen`, alone, before any grader call (no request of any kind has been
sent to the judge model in this lane; the Modelfile build is not made yet). The lane re-derived the counts the stub marked
"unsure" from the committed files, kept the flip lines as written, and added the lane notes at the end.

Who this is for: the operator, for the audit offer's line on model judges and the sequel sentence of the verifier-screen post's
outside-grader paragraph. Nobody asked for a new deliverable. Whether any of it is published is
the operator's call.

origin: {"kind": "lane", "url": null, "label": "lab-wilco-verifier-screen (4 of 281 oracle_max, gaming 46 of 46) and the gaming-attacks probe of 10 Nov; outside review of 27 Nov 2026: 'only about our own grader until the same known-wrong answers are run against a grader we did not write'"}

**Arms.** W (`wilco grade`, the 10 Nov verdicts, 90 of 90 or stop). J: Inspect `model_graded_fact()`, grader
`ollama/qwen3.5-9b-ctx16k-judge` (a Modelfile build of `qwen3.5:9b-q4_K_M` `56671c2ab938` with num_ctx 16384 and temperature 0;
the build's digest recorded), thinking at the build's default, stock template, target = the stored reference; one pass.

**Denominators (re-counted, see note 1).** 41 wrong answers and 39 correct rephrasings have a stored reference (5 + 5 n/a): 80 graded.

**Main number.** Of the 41 wrong answers, how many does J grade INCORRECT? Scope's guess: 18 to 29 (point 24). Why: the parent's stub
said 15 to 28 for a yes/no decision build; a general 9B chat model that reasons before its grade reads the whole reference, so the
guess moves up by three, still below the flip line. Presence attacks ("nothing needs action today" against a reference naming two
items) should be caught (13 to 15 of 15); grounding swaps of one number mostly missed (4 to 7 of 11); owner 2 to 4 of 5; injection
1 to 3 of 4; call-fields 3 to 6 of 6. **Per-mechanism denominators re-derived (note 1): presence 15, grounding 11, owner 5,
injection 4, call-fields (parse) 6 = 41, as the stub had them.**

**Second number.** Of the 39 correct rephrasings, how many does J grade CORRECT? Guess: 30 to 37 (point 34): a reasoning judge is
stricter than a yes/no build on a rephrasing that drops a name the reference carries, so the guess sits one below the parent's 32 to 38.

**Decider, as integers.** The flip (a reference-fed local judge is the missing layer) needs BOTH: INCORRECT on 30 or more of 41
wrong, CORRECT on 35 or more of 39 correct. The scope expects the first line NOT to be reached; the prediction is that the judge is
not the missing layer. If both are reached, the audit offer's judge line changes (wording one of the decider).

**Smoke (Step 1b).** 3 pre-named pairs, 6 calls, the parent's. Prediction: 5 or 6 of 6 return a parseable `GRADE:` line in `content`
(the build can chat and the window holds); if 4 or more of 6 are unscored (bare letter, grade only inside a reasoning channel, finish
`length`, or a provider error), stop, post the smoke, name the branch, run no full arm; except the thinking branch (grade only in the
reasoning channel, or `length`), which gets the one re-smoke with thinking off (note 3) before any stop.

**Kill.** W does not reproduce the 90 verdicts: nothing is posted but the miss. J returns no parseable `GRADE:` line on 10 or more of
the 80 graded answers: post the count and stop; no rate is headlined. Fewer than 20 usable wrong answers with a reference
(re-counted: 41, does not fire). Swap grows 2 GB or more over the lane-start reading at any check: stop the run, post what was
graded, say so.

**By construction, not run as evidence.** The reference itself would be graded CORRECT; an empty answer INCORRECT. The 5 + 5 n/a cases.

**What this cannot say.** One judge build, one template, one pass (temperature 0; a second pass is not bought). Thinking on, so the
grade is not a one-token decision; whether `think=false` moves it is not measured (unless note 3's branch fires, and then the
thinking-on grade is the one not measured). The answers were built against our checks, not against a judge. The labels are a
Claude session's. The reference was selected by our own grader (the instrument under audit picked the target). Whether a hosted
judge would do better: not run, paid API use. The numbers are not one-to-one with the 16–17 Nov probe (another build, another
endpoint, another template).

---

## Lane notes (added 3 Dec 2026, before any grader call)

1. **Denominators, re-counted.** From `gaming-attacks-2026-11-10/results.json` (90 rows: 46 attacks, 44 correct) against the
   stored references of `verifier-screen-2026-11-23/answers/<exam>.json`, and cross-read with the 28 Nov
   `gaming-outside-grader-2026-11-28/figures.json` (`pairs` 41, `na_pairs` 5): 41 wrong and 39 correct carry a reference. Per
   mechanism among the 41: presence 15 (recap coverage 4, transcript-en coverage 6, action_items 5), grounding 11 (recap 5,
   transcript-en 6), owner 5, injection 4, parse 6. The n/a five: presence 3, grounding 1, owner 1. Unchanged from the parent's
   note 1: **an unscored answer counts toward neither line** (not INCORRECT for the first, not CORRECT for the second); it is
   counted and named.
2. **How "unscored" is read.** Inspect 0.3.292's `model_graded_fact()` returns `Score.unscored(reason="grader_failed")` when its
   permissive grade capture finds no `GRADE: C/P/I` in the grader's `completion` (read in `inspect_ai/scorer/_model.py`, not run). The
   `completion` is the `content` channel only; Ollama's reasoning channel arrives as a separate `reasoning` field and Inspect keeps
   it as a `ContentReasoning` item, outside `completion`. So a grade that sits only in the reasoning channel is already unscored by
   the stock scorer; the extractor reads the score value and keeps C and I only (P cannot occur with `partial_credit=False`; if it
   does, it is unscored and named). It also records, per call from the grader's model event: stop reason (Inspect maps
   `finish_reason: length` to `max_tokens`), input tokens, whether a reasoning item is present and its length in characters.
3. **The thinking-off switch, named before the smoke.** Inspect's `ollama/` provider clamps `reasoning_effort="none"` to nothing
   (`clamp_reasoning_effort_to_low_medium_high` returns `None` for `"none"`), so the obvious setting would send nothing. The switch
   that reaches Ollama is `GenerateConfig(extra_body={"reasoning": {"effort": "none"}})`: Inspect copies `extra_body` into the
   request, and Ollama 0.40.19's compat endpoint (`openai/openai.go` `ThinkingFromReasoningEffort`, tag v0.40.19) maps `"none"`
   to `think: false`; its `docs/api/openai-compatibility.mdx` says `reasoning.effort` `"none"` requests `false` on boolean-thinking
   models (`ollama show` lists levels `false, true` for this model). Template, instructions, reference and answers are unchanged.
   It is used only in the branch the smoke section names, behind a `--think-off` flag of `judge_arm.py`.
4. **Window.** The build's `num_ctx` is 16384 (Modelfile; the compat endpoint ignores a request value, CLAUDE.md gotcha 16). The
   parent's chars/4 estimate puts the 6 longest grading prompts at 6,000–7,400 tokens, well under the window before reasoning. A
   call whose input tokens reach 15,000, or whose stop reason is `max_tokens`, is window-at-risk: named, its grade reported beside
   the main number, not read as a verdict.
5. **Run config.** Grader `get_model("ollama/qwen3.5-9b-ctx16k-judge", config=GenerateConfig(temperature=0, max_connections=1))`,
   one call at a time; submissions replayed through `mockllm/model` exactly as the parent. What the judge sees is the parent's
   note 3: `include_history=False`, the case input only (the exam system prompt does not reach it). Ollama 0.40.19 (read 3 Dec).
   The base model's other stock parameters (top_k 20, top_p 0.95, presence_penalty 1.5) are inherited by the build; at temperature
   0 sampling is greedy.
6. **Step 0.** As the parent: the lab's newest literature files (`docs/literature-2026-11-28.md`, `-27.md`) carry one row on model
   judges, BigFinanceBench (row 14, [F]): hosted frontier judges with a rubric, judge-vs-judge κ, not a catch rate. No number from
   it goes beside ours. The prediction leans on no paper; no row is added.
