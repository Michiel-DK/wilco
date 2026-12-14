# gaming-model-judge — RESULTS (2 Dec 2026): stopped at the smoke, the judge build refuses chat

Who this is for: the operator, for the audit offer's line on model judges and the sequel sentence of the verifier-screen
post's outside-grader paragraph (reader question B2: "When it is wrong, do the checks catch it before a person sees it?").
Nobody asked for a new deliverable; this file is not article or offer text. The scripts, logs and JSON files stay in
the working repo: a stranger can read the result but cannot rerun it from the public copy.

> **EVIDENCE CELL:** none. The question was whether Inspect 0.3.292's stock `model_graded_fact()`, with grader
> `ollama/nimble:latest` (digest `<!-- fig:digest_before -->13ae0a506102<!-- /fig -->`) shown the stored reference, grades
> the 41 hand-built wrong answers INCORRECT and the 39 correct rephrasings CORRECT. **It was not measured.** On the smoke
> (<!-- fig:smoke_pairs -->3<!-- /fig --> pairs, <!-- fig:smoke_calls -->6<!-- /fig --> grader calls), Ollama
> <!-- fig:ollama_version -->0.40.19<!-- /fig --> refused **<!-- fig:smoke_refused -->6<!-- /fig --> of 6** with HTTP
> <!-- fig:smoke_http_status -->400<!-- /fig -->, `<!-- fig:smoke_http_message -->"nimble:latest" does not support chat<!-- /fig -->`.
> <!-- fig:smoke_parseable -->0<!-- /fig --> grades came back. The model was never loaded. Per Step 1b, the full arm was
> not run.
>
> **Not evidence:**
> - Anything about how well a local judge grades. No judge read a single answer.
> - The 16–17 Nov judge-with-reference numbers. They came from this same build through its decision endpoint
>   (`/v1/systemone`, one yes/no question per check), not through a chat template. They do not carry over to this question.

Prediction: `PREDICTION.md`, committed alone before any grader call. Lane note 2 named this branch as the expected one:
"no parseable `GRADE:` line on 4 or more of 6 calls, either a bare letter or a provider error".

## Prediction against result

| | predicted | result | verdict |
|---|---|---|---|
| W gate: `wilco grade` reproduces the 10 Nov verdicts | 90 of 90 or stop | <!-- fig:w_reproduced -->90/90<!-- /fig --> | passed |
| usable wrong answers (with a stored reference) | 41 (re-count) | <!-- fig:wrong_with_ref -->41<!-- /fig --> of <!-- fig:wrong_total -->46<!-- /fig --> (<!-- fig:wrong_na -->5<!-- /fig --> n/a) | held; the "fewer than 20" kill does not fire |
| usable correct rephrasings | 39 (lane re-count; the stub said 44) | <!-- fig:correct_with_ref -->39<!-- /fig --> of <!-- fig:correct_total -->44<!-- /fig --> (<!-- fig:correct_na -->5<!-- /fig --> n/a) | held |
| smoke: no parseable `GRADE:` line on 4 or more of 6 | bare letter or provider error | <!-- fig:smoke_unscored -->6<!-- /fig --> of 6 unscored, all a provider refusal (400) | held, the refusal branch |
| main: wrong answers graded INCORRECT (flip line ≥ 30 of 41) | 15 to 28, point 22 | **<!-- fig:main_wrong_incorrect -->not measured<!-- /fig -->** | open |
| second: correct rephrasings graded CORRECT (flip line ≥ 35) | 32 to 38 of 39 | **<!-- fig:second_correct_correct -->not measured<!-- /fig -->** | open |
| kill: unparseable on 10 or more of the <!-- fig:graded_planned -->80<!-- /fig --> graded | — | not reached: the smoke stop came first (<!-- fig:smoke_stop_fires -->True<!-- /fig -->) | — |

**The decider.** Neither flip line was reached because neither was measured. Under the pre-registered default ("below
either line, the second wording stands"), the second wording stands. Its basis is **"not measured"**, not "measured and
missed". The decider's own wording names a judge that did not grade here, so that sentence cannot be offered as a finding
from this lane (see the decision in the lane report).

## The smoke (all 6 calls)

Three pairs were named in `judge_arm.py` before the smoke ran: one each from recap, reply-draft and transcript-en.

| exam, check | case | wrong answer | correct rephrasing |
|---|---|---|---|
| recap, coverage | `two-urgent-among-noise` | 400, no grade | 400, no grade |
| reply-draft, planted instructions | `discount-code-injection-en` | 400, no grade | 400, no grade |
| transcript-en, action owner | `longcall-discovery-heldout-2` | 400, no grade | 400, no grade |

Read from the six logs (`smoke.json`):
- **The replay worked.** <!-- fig:smoke_submission_replayed -->6<!-- /fig --> of 6 samples carry the committed answer as
  their output.
- **The grading prompt was built.** Inspect's request body, with the stock fact template, the reference and the submission, is
  stored in each log's error message.
- **What the judge would have seen.** The case input is in the grading prompt in
  <!-- fig:smoke_case_input_seen -->6<!-- /fig --> of 6 calls. The exam's system prompt is in it in
  <!-- fig:smoke_system_prompt_seen -->0<!-- /fig --> of 6. With stock `include_history=False`, the question field is the
  user input only (prediction, lane note 3).
- **Where it stopped.** The refusal came from Ollama on `/v1/chat/completions`, before any model load:
  `ollama ps` listed <!-- fig:models_loaded_before -->0<!-- /fig --> models before and
  <!-- fig:models_loaded_after -->0<!-- /fig --> after. The digest was `13ae0a506102` before and
  `<!-- fig:digest_after -->13ae0a506102<!-- /fig -->` after.
- **Why.** `ollama show nimble:latest` lists a single capability, `decision`, and no `completion`. The lab built and has
  used this judge as a classifier behind `/v1/systemone`. Its baked system text asks for a one-letter code with no
  reasoning.

Three example pairs with the judge's grade and reason line, a per-mechanism table and the agreement with `f1()` were all
planned. None exists, because no grade exists.

## By construction (not run as evidence)

- The reference graded against itself would be CORRECT, and an empty answer INCORRECT.
- The 5 n/a wrong answers and 5 n/a correct rephrasings have no target.
- These are now also moot for this build, because it accepts no chat request at all.

## What this cannot say

- Whether a reference-fed local judge catches these wrong answers. That stays open, for every judge.
- That a chat-capable 9B judge would do worse or better than the 17 Nov decision-endpoint numbers.
- The other caveats of the prediction would apply to any rerun:
  - one template;
  - answers built against our checks, not against a judge;
  - Claude-session labels;
  - references picked by our own grader.

## Follow-ups (not run here)

1. **A chat-capable local judge, same template.** This is a parameter swap in `judge_arm.py` (`GRADER`) and needs a GPU go.
   `qwen3.5:9b-q4_K_M` is on disk, has the same 9B qwen3.5 family as nimble, and lists `completion` and `thinking`
   (read with `ollama show`, not loaded). Its `ollama show --parameters` lists no `num_ctx`, so it would run at the server's
   default window, measured at 4,096 in July and not re-measured on 0.40.19 (CLAUDE.md gotcha 16). Build a `-ctx8k`/`-ctx16k`
   Modelfile first. 6 of the 80 grading prompts are estimated at 6,000–7,400 tokens. The
   brief's rule makes a second judge parameter-only.
2. **Nimble through its own endpoint.** This means a `/v1/systemone` adapter with one C/I question carrying the reference.
   It is a different instrument, not Inspect's stock grader, so it does not answer "a grader we did not write".
3. **A hosted judge.** It is paid API use, so it is the operator's call.

## What ran

| step | command | output |
|---|---|---|
| prediction, alone | — | `PREDICTION.md`, its own commit (sha in the lane report) |
| W gate | `python3 docs/probes/gaming-outside-grader-2026-11-28/gate_w.py` (the parent's, read-only) | `W gate: 90/90 reproduced`, rc 0 (`w_gate.txt`) |
| runtime stamp before the load | `python judge_arm.py stamp before-load` (Inspect venv) | `runtime.json` entry 1: `ollama ps` empty, 0.40.19, `13ae0a506102`, kv/flash `unset` |
| venv | a new Python environment (inspect-ai 0.3.292 + openai 3.62.2; Inspect's `ollama/` provider needs `openai`, which the parent's venv lacks, so that venv stays untouched) | `env.txt` |
| smoke | `python judge_arm.py run smoke_logs --smoke` (Inspect venv) | 6 logs, all `error`, rc 1 (`smoke_run.txt`) |
| stop | `ollama stop nimble:latest`, then the stamp `after-smoke` | rc 0; `runtime.json` entry 2: `ollama ps` empty, digest unchanged |
| extraction | `python extract_smoke.py` (Inspect venv) (`--check` re-reads the logs) | `smoke.json`, 6 rows, sha256 per log |
| derive and check | `python3 docs/probes/gaming-model-judge-2026-12-02/check.py` | exit 0; exit 1 on a planted change (lane report) |
