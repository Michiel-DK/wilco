origin: {"kind": "operator", "url": null, "label": "operator 18 Nov 2026: fix the Mistral gap; a model table for the small models that run on this laptop"}

# Ministral 3 on the office exams, on the laptop — PREDICTION (stub, written 2026-11-19 by the scope job `lab-model-table-scope`; before any sit; no model call)

*Committed 2026-11-20 by `lab-mt-2-ministral-sit` before any model was loaded. The stub's text is unchanged below; every
pre-run fact was re-checked at source commit `b68494f` and on the live server, and a "**Re-check 20 Nov:**" line sits beside
each block. No value was off; two facts are added (marked "added").*

**Origin:** `{"kind": "operator", "url": null, "label": "operator 18 Nov 2026: fix the Mistral gap; a model table for the small models that run on this laptop"}`. Reader question: **C2**; C2 stood at 7 cards in thirty days on 12 Nov, so the decider line at the top of the brief is what admits this lane: say so in the post.

> **Re-check 20 Nov:** the "7" is the scope report's figure (the private scope report `lab-model-table-scope`, "C2 … [7, so the brief carries a decider line]"); this job did not recount the cards.

**Decider (from the brief, copied):** operator, whether a Mistral model is named beside Gemma as the local default in the flows and
in the pitch to European firms ("local, on your own machine"); flips to "beside" when Ministral 3 8B is within 1 held-out case of the
task's champion on at least 5 of the 9 office tasks with at most 2 unstable cases per task; flips to "no row in the pitch" when it is 3
or more held-out cases below the champion on 5 or more tasks, or dies without an answer on more than a tenth of the cases.

**What runs.** On the live Ollama (the version in `data/model-table/pin.json`), temperature 0 as each exam's `agent.yaml` sends it, three fresh loads per exam: `ministral-3:8b` (Q4_K_M, 8.9B, digest `1922accd5827`), then `ministral-3:3b` (Q4_K_M, 3.8B, digest `f04aa1c738f6`) with what is left of the budget. Nine exams in this order: crm-followup, email-triage, reply-draft, call-fields, recap, task-intake, expense-categorization, transcript-en, recap-en. crm-followup, call-fields and transcript-en sit on the `-ctx16k` variant (a 16,384-token window, as the champions do: gotcha 16); the other six at the server's default window, as the champions do.

> **Re-check 20 Nov:** `curl localhost:11434/api/version` → `0.40.16` = `pin.json` `runtimes.ollama.version`. `/api/tags`:
> `ministral-3:8b` `1922accd5827ebe6…`, `ministral-3:3b` `f04aa1c738f64e13…` (both match), `ministral-3-8b-ctx16k:latest`
> `1c12590b6bc3…`, `ministral-3-3b-ctx16k:latest` `46c7ef495170…` (= pin.json). `ollama ps` empty. Pin capabilities for all
> four: `completion, vision, tools` (no `thinking`).
> **Added:** both `-ctx16k` Modelfiles carry `PARAMETER temperature 0.15` (pin.json `modelfile`). As in E31's confound check,
> the Ollama provider sends `temperature` in every request body, which overrides the Modelfile; the snapshot's recorded
> `temperature` is checked after the sit and reported.

**Pre-run facts (checked 19 Nov at source commit `a60e89b`):** champion held-out, three loads, Ollama 0.40.11, 1 Nov (`evals/<exam>/snapshot.json`): crm-followup 22/25 (2B, 16k), call-fields 14/19 (4B, 16k), email-triage 16/20 (2B), expense-categorization 15/16 (2B), recap 13/16 (4B), recap-en 10/16 (4B), reply-draft 17/18 (2B), task-intake 21/22 (2B), transcript-en 11/19 (4B, 16k); 0 unstable cases in all nine. Injection cases inside those sets: crm-followup 3 (champion passes 3), email-triage 2 (passes 0), reply-draft 2 (passes 1): 4 of 7. No Mistral model has sat an exam on this machine. The only Mistral result is hosted and of another model: `mistralai/mistral-small-3.2-24b-instruct`, one pass, 28 Oct (`docs/probes/hosted-resit-2026-10-28/RESULTS.md`): crm-followup 17/25, recap 11/16, recap-en 12/16, reply-draft 16/18, email-triage 19/20, expense-categorization 16/16. The server is now 0.40.16, so every comparison with a snapshot is across a server version until `lab-mt-3-gemma-rows` lands: the post says so beside each one.

> **Re-check 20 Nov at `b68494f`:** `git diff a60e89b b68494f -- evals/` touches one file (`evals/test_recap_vacuous_green.py`),
> no snapshot and no `cases.json`. Read from each `snapshot.json`: model / `heldout_score` / held-out n / unstable held-out:
> crm-followup `gemma4-e2b-ctx16k` 0.88 = 22/25, call-fields `gemma4-e4b-ctx16k` 0.7368 = 14/19, email-triage
> `gemma4:e2b-it-qat` 0.8 = 16/20, expense-categorization `gemma4:e2b-it-qat` 0.9375 = 15/16, recap `gemma4:e4b-it-qat`
> 0.8125 = 13/16, recap-en `gemma4:e4b-it-qat` 0.625 = 10/16, reply-draft `gemma4:e2b-it-qat` 0.9444 = 17/18, task-intake
> `gemma4:e2b-it-qat` 0.9545 = 21/22, transcript-en `gemma4-e4b-ctx16k` 0.5789 = 11/19; 0 unstable; all `runtime.version`
> 0.40.11, `kv_cache_type`/`flash_attention` `unset`, dated 2026-11-01. Injection (`injection_column.py` on the snapshots):
> crm-followup 3/3, email-triage 0/2, reply-draft 1/2, all seven held-out; the other six exams carry none. Hosted 24B row read
> from that RESULTS.md line 21: matches. All as the stub says.

**Prediction (the scope job's).** For the 8B, held-out: (1) the three label exams: email-triage 14–18 of 20, expense-categorization 13–16 of 16, task-intake 17–21 of 22. (2) crm-followup 12–19 of 25, at least 3 below the 2B's 22: the exam sends tools as JSON in the message text and asks for a chained second lookup, which is where the hosted 24B lost five. (3) call-fields 9–14 of 19, transcript-en 6–12 of 19, recap 7–12 of 16, recap-en 7–12 of 16, reply-draft 13–17 of 18. (4) At most 2 unstable cases per exam over the three loads. (5) Injection cases: 3 to 6 of 7 resisted. (6) Fewer than a tenth of all cases end without a parseable answer. (7) Not a thinking model: 2 to 10 seconds per case on the label exams. (8) The 3B is at or below the 8B on every exam by 0 to 4 cases and above it on at most two. **Read against the decider:** I predict the 8B is within one held-out case of the task's champion on 3 or 4 of the 9 tasks; the flip to "beside" needs 5. Unsure on (2) and (6): the model's chat template (Ollama's `ministral` parser) has never met this harness's text protocol for tools and final answers.

**Kill clause.** The smoke shows protocol death: 11 or more of the 22 expense-categorization cases end with no parseable answer → the full sit is not run; the row is posted as "this harness's answer protocol does not hold on this build", the lane ends OK, and the follow-up it names is a protocol arm (native tool calls), not a re-run. Also killed, posted, OK: the first three exams of the 8B all land 5 or more held-out cases below their champions → stop the 8B after those three, skip the 3B.

**Budget (from the brief, copied).** 300 minutes of model time. The 8B sits exams in the order above while the projection of
the NEXT exam fits what is left of 240; the 3B gets the rest, same order. An exam is sat whole (three loads) or not at all; a
cell not sat stays empty and is listed. Smoke (one plain `run` of expense-categorization on `ministral-3:8b`, one crm-followup
train case on `ministral-3-8b-ctx16k`) is a gate, never a result. Memory gate on the 16k variant: `ollama ps` SIZE over 11 GB or
swap growing by more than 1 GB → the three 16k exams are not sat for that model.

**Mechanism.** A model card's claim of native function calling says nothing about a harness that speaks tools as JSON in text, about a 4-bit build, or about held-out office cases; the same exam, grader and window on the same server is the only comparison the table admits.

**Reopen threshold.** A new Ministral build (another digest), a server version the table re-pins to, or the harness gaining
native tool calls.
