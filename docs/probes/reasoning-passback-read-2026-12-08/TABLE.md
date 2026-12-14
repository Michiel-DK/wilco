# Does the runner hand a model its own reasoning back on the next turn? Per interface (8 Dec 2026)

**For:** the operator. Nobody else asked for it. It decides whether an A/B "reasoning passed back or not" on crm-followup
is worth a go. Code read at `origin/master` `379c3e2`; the prediction was committed alone
first (`PREDICTION.md`, commit `4c516c3`). No model was called: every `yes`/`no` below is either a capture by `capture.py`
(the runner's own loop, fake HTTP, sockets refused) or a code read with file and line.

> **EVIDENCE CELL:** the crm-followup champion route (`ollama` / `gemma4-e2b-ctx16k`) reasons on this exam: 81,078
> reasoning chars against 17,582 answer chars on all 47 cases, every case making at least 2 model calls
> (`docs/probes/mt-gemma-rows-2026-11-20/results/raw/crm-followup.gemma4-e2b-ctx16k.load1.json`, `metrics_totals`).
> That reasoning arrives in a separate field (0 inline think tags in its `raw_steps`). The runner drops it: capture
> `ollama.reasoning-field` shows the marker missing from request 2. Gemma 4's model card asks for it to be kept on tool-call turns. **Cell = `no` on a model that reasons, so the decider flips to "propose it".**
>
> **Not evidence:** the inline-tag rows (`*.inline-think`) are dialect probes: they show what the runner WOULD do if an
> engine left thinking inside `content`. No committed crm run shows that shape. The `anthropic.if-returned` row is
> hypothetical, because that endpoint returns no reasoning.

## Prediction against the table

- **Holds:** "every tool-loop interface is `no`" holds for every interface that returns reasoning in a separate field.
  That covers all observed routes. The one exception is reasoning inline in `content`, which goes back verbatim (`yes`),
  but no committed crm run has that shape. "At least one cell is `no` on a model that reasons" holds: Kimi-k3, GLM-5.3,
  qwen3-14b, Gemini 3.1 Pro and others on OpenRouter.
- **Refuted:** "every local champion route is `not applicable`, because thinking is off there." Thinking is **on** for
  the crm-followup and crm-security champion (Ollama's default for gemma4; its Modelfile `agents/crm-followup/Modelfile`
  is `FROM gemma4:e2b-it-qat` + `PARAMETER num_ctx 16384` and sets no thinking switch). Its reasoning is dropped on
  every tool step. So the champion cell itself is `no`, not `not applicable`.

## Where a second request is built (column 1, shared by every chat interface)

The only code path that sends a model a second request carrying its own earlier output is `_run_tool_loop`
(`sandbox/runner.py:572`).
- **Tool step:** `sandbox/runner.py:788` appends `{"role": "assistant", "content": raw}`, then `sandbox/runner.py:793`
  appends the tool result as a `user` message. A parse failure appends `exc.raw` at `sandbox/runner.py:695`. An
  answer appends at `sandbox/runner.py:741`, which the next user turn reuses.
- **`raw` is the adapter's return value** (`sandbox/router.py:501`, `return content, meta`), where
  `content = message.get("content")` (`sandbox/router.py:362`). Reasoning is read at `sandbox/router.py:389` only to
  count `reasoning_chars`, and is never put on a message.
- **The request body** sends `messages` as given (`sandbox/router.py:205`).
- **Reached by:**
  - `run_trajectory_case` (`sandbox/runner.py:848`): a no-`turns` case, a tool loop of up to `max_steps` calls.
  - `_run_turns` (`sandbox/runner.py:1096-1097`): a `turns` case, where the history is reused across user turns. Under
    `--assembly scoped` the history is a projection of the same content-only messages (`sandbox/runner.py:979`, `:985`).
- **Exams on this path:**
  - **crm-followup** (mode `trajectory`, 47 cases, 10 of them `turns`; the same path runs `evals/test_multiturn.py`'s cases).
  - **crm-security** (mode `trajectory`, 12 cases, no `turns`).
  - The `live` command for tool agents (`_live_attempt` calls `run_trajectory_case` at `sandbox/runner.py:4096`).
- **Every other exam is one call per case:** `run_plain_case` (`sandbox/runner.py:501-506`), with fresh messages. So
  are the bake-off strategies (`sandbox/runner.py:4561`, `:4573`, fresh system+user each), the judge
  (`sandbox/judges.py:79`), the replay path (`sandbox/replay/attempt.py:187`) and the parse-level re-ask in
  `sandbox/retry.py` (same messages, not a new turn). n8n and kit build no message history of their own in this repo
  (grep: no assistant-role message in `integrations/` or `kit/` outside tests).

## The table

`cap:` = the capture id in `captures.json` (`python3 capture.py --check captures.json` re-derives it; `capture.py` and `captures.json` stay in the working repo,
this public copy carries the table and the prediction only).

| interface (provider → adapter) | 1. second model turn on | 2. reasons on that route? | 3. how response 1 carries reasoning | 4. sent back next turn | 5. what the provider's docs ask |
|---|---|---|---|---|---|
| **ollama**: crm-followup + crm-security champion `gemma4-e2b-ctx16k` (`agents/crm-followup/agent.yaml:3-4`, `agents/crm-security/agent.yaml:3-4`, `routes.yaml:37`) → `ChatCompletionsAdapter` | crm-followup (tool loop + `turns`), crm-security (tool loop): `runner.py:788`/`793`, `:741`, `:1096` | **on, model default**: no switch in `agents/crm-followup/Modelfile`; 81,078 reasoning chars on crm-followup (`mt-gemma-rows-2026-11-20/.../crm-followup.gemma4-e2b-ctx16k.load1.json`) | separate field `reasoning` on the compat endpoint, read at `router.py:389`; 0 inline tags in the committed `raw_steps` | **no**: `runner.py:788`, `router.py:501`. cap: `ollama.reasoning-field`, and `ollama.reasoning-field.turns` (6 requests over 3 user turns, 0 reasoning markers in any later request) | Ollama docs: "The reasoning output and answer use separate fields." Nothing on sending it back. The compat page does not document reasoning on an input assistant message (**not documented**, which is not the same as "no"). Gemma 4 card (HF `google/gemma-4-E2B-it`): "Thoughts from previous model turns must _not be added_ before the next user turn begins … with the exception of tool call turns where thinking content should be preserved." |
| **ollama**: crm-followup fallback `qwen3-8b-ctx16k` (`routes.yaml:38`) | same as above | **on, model default**: 185,904 reasoning chars (`mt-qwen-2026-11-21/results/raw/crm-followup.qwen3-8b-ctx16k.load1.json`) | separate field `reasoning`; 0 inline tags | **no**: same lines, same captures | Qwen3-8B card: "the historical model output should only include the final output part and does not need to include the thinking content" (across turns; the card says this lives in the chat template) |
| **ollama**, any model that leaves thinking inline in `content` | same | not observed on any committed crm run | inline tags in `content` | **yes**, verbatim inside `content`: cap `ollama.inline-think` (marker at `messages[2].content`). A dialect probe, not an observed route | — |
| **ollama** with `SANDBOX_STREAM_TIMING=1` (local tiers only, `router.py` `get_adapter`) | same | as the model | `delta.reasoning` folded into `message.reasoning` (`router.py:550`, `:561`) | **no**: cap `ollama.stream-timing` (body `stream: true`) | as Ollama above |
| **openrouter** (crm-followup probes only; no crm tier in `routes.yaml`. Its tiers there are email-triage `routes.yaml:42` and transcript-en `:55`, both single-turn → not applicable) | crm-followup in hosted probes (`matrix-2026-09-27`, `hosted-resit-2026-10-28`, `e33-hosted`, `frontier-direct`) | **on** for kimi-k3, glm-5.3, qwen3-14b, deepseek-v4-pro, gemini-3.1-pro, gpt-5.6-sol, grok-4.6, gpt-oss-20b (`reasoning_chars` > 0 in at least one committed crm `metrics_totals`); off/none for gemma-4-26b/31b, mistral-small, gpt-5.4-mini (0). `reasoning_effort` unset in every committed agent (`runner.py:93-95`) | separate fields `reasoning` and `reasoning_details` | **no**: cap `openrouter.reasoning+details` and `.turns`. gpt-oss-20b leaked harmony `<\|channel\|>commentary` tool-call markup into `content` 3 times (0 `analysis` channel), so no reasoning went back that way either | OpenRouter: "To preserve reasoning context across multiple turns, you can pass it back … `message.reasoning` … `message.reasoning_details` … Preserving reasoning blocks is useful specifically for tool calling." |
| **anthropic** (`router.py:68`; crm-followup in `frontier-direct-2026-10-28`) | crm-followup (probe only) | **on**, according to the router's comment ("thinking is always on for the 5.5 family", `router.py:63`); not visible to the runner | **not returned**: 0 reasoning chars on all 4 Claude crm runs | **no**: the reasoning never reaches the runner, so it cannot be sent back. cap `anthropic.not-returned`; cap `anthropic.if-returned` shows the adapter would also drop a `reasoning_content` field | OpenAI-compat page: "The response doesn't include Claude's thinking." Thinking page: the signature is "an encrypted copy of the full reasoning that you pass back unchanged in multi-turn and tool-use conversations" (native Messages API only). Passing it back would need a different wire protocol, a new adapter and not a config line, so this row stops here. |
| **openai** (`router.py:60`; no committed agent, route or crm run names it) | crm-followup if pointed at it | no committed run | not returned on Chat Completions | **no**, same reason as anthropic: cap `openai.not-returned` | OpenAI reasoning guide: "pass back the reasoning items returned with the function calls along with the tool outputs" (Responses API); "Reasoning models work better with the Responses API". Same wire-protocol limit as anthropic |
| **scaleway / ovh / nebius** (`router.py:29-31`) | crm-followup if pointed at it | no committed run | assumed `reasoning_content` (vLLM dialect; the router calls this "DEFENSIVE, NOT MEASURED", `router.py:369-376`) | **no**: caps `scaleway/ovh/nebius.reasoning_content` | **not read** |
| **mlx** (`router.py:45`; crm-followup in `i0b-champion-thinking`, `i2*-crm-lora`) | crm-followup (probe only) | **on** for the base `gemma-4-e2b-it-4bit` (35,590 reasoning chars, `i0b-champion-thinking-2026-09-20/results-crm-mlx-base.json`); 0 for the LoRA adapter (`i2-crm-lora-2026-09-20/results-adapter.json`) | separate field (0 inline tags in the committed `raw_steps`) | **no** for the observed shape: cap `mlx.reasoning-field`. **yes** if the server left thinking inline: cap `mlx.inline-think` (dialect probe) | mlx-lm `SERVER.md`: says nothing on separating reasoning or on history |
| **llamacpp** (`router.py:83`) | crm-followup if pointed at it | **no committed crm run** | `reasoning_content` under `--reasoning-format deepseek`/`auto`; inline under `--reasoning-format none` | **no** for `reasoning_content` (cap `llamacpp.reasoning_content`); **yes** for inline (cap `llamacpp.inline-think`). Neither is observed | llama.cpp server README: `--reasoning-format` "none: leaves thoughts unparsed in `message.content`". `--reasoning-preserve` "preserve reasoning trace in the full history, not just the last assistant message (default: enabled)" (from a summary of a cut-off page, not verbatim) |
| **stub** (`router.py:720`, `StubAdapter`) | none: its canned `{"label": …}` is neither a tool call nor an answer, so the loop stops after 1 call | not a model | — | **not applicable**: cap `stub` (1 request) | — |
| **systemone** (`router.py:736`, `SystemOneAdapter`) | none: `adapter_for` exits for crm-followup ("needs agents/crm-followup/decision.yaml"); the adapter sends only the last user message as state (`router.py:624-628`) | decision model, no generation | — | **not applicable**: cap `systemone` (0 requests, refusal recorded) | — |

## What could not be captured or read

- **Ollama's `/v1` accepting reasoning on an input assistant message:** undocumented (the compat page lists only content
  fields). Whether a passed-back thought would even reach gemma4's prompt depends on the served chat template. The runner
  sends tool results as `role: user` (`runner.py:793`), so to the template there are no tool turns, and a template that
  strips thoughts before a user turn may strip a passed-back one anyway. That is step 0 of any A/B, not this read.
- **Gemma 4's prompt-formatting page** (ai.google.dev redirected off-site to gemma.ai, so it was not fetched). The HF card was read.
- **Scaleway, OVH and Nebius docs:** not read.
- **Docs quotes marked "from a summary"** (llama.cpp `--reasoning-preserve`, parts of OpenRouter and Anthropic) came
  from the fetch tool's summary of a cut-off page, not verbatim text.

- **10 Dec 2026, follow-up:** the A/B was not sat. Ollama 0.40.21's gemma4 renderer drops a passed-back thought in all three shapes when the tool result arrives as `role: user`; this is decided by construction. See `docs/probes/reasoning-passback-ab-2026-12-08/RESULTS.md`.
