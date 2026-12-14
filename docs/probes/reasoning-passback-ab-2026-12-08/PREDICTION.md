origin: {"kind": "repo", "url": "https://github.com/NielsRogge/harbor-hf-jobs/blob/main/docs/ple-results.md", "label": "public PLE results page: Codex runs through a relay that did not pass the model's reasoning back between turns scored lower and were superseded (Inkling-2-Small 27.8 then 33.5, GLM-5.3-Flash 15.2 then 21.6, Inkling-2-Mini 21.2 then 23.6); operator inbox 8 Dec 2026"}

# PREDICTION: does passing the champion's own reasoning back inside the tool loop change its crm-followup score? (9 Dec 2026)

**For:** the operator, who holds the go and the decider. Nobody asked for a deliverable. This is the probe
`lab-wilco-reasoning-passback-ab`, which follows up the parent read (`docs/probes/reasoning-passback-read-2026-12-08/TABLE.md`,
PR #310, merged) and its proposal (a private note). Code read at
`origin/master` `a9a655f`.

**Order, stated plainly.** The brief puts step 0 (a CPU template smoke, no exam case) BEFORE the prediction is final,
and says that if kill clause 1 fires, this file carries the step 0 result. Kill clause 1 fired. So this file was written
**after** step 0 ran and **before** anything was committed under the results path. The scored A/B was pre-registered by the
scope's stub (kept below, unchanged except where a committed file corrects it), and it was **not sat**.

## Step 0 result (decides the lane)

Ollama 0.40.21 serves `gemma4-e2b-ctx16k` with `TEMPLATE {{ .Prompt }}` and `RENDERER gemma4`. The prompt is built by the
Go renderer `model/renderers/gemma4.go` (tag v0.40.21, a copy is in `step0/`), not by a chat template. In a second
instance on port 11435 (OLLAMA_DEBUG=2, PID kept and stopped by number), the runner's own message shape was sent:
system, user, assistant (tool-call JSON as `content`), then the tool result as a **`user`** message (`sandbox/runner.py:788`, `:793`).
Every request carried a 17-byte marker in the passed-back thought. The served prompt length (`prompt_len`, bytes) was:

| shape | served `prompt_len` | marker in prompt |
|---|---|---|
| baseline: the runner as it is | 275 | — |
| (i) `reasoning` on the assistant message, `/v1` | 275 | **OUT** |
| (ii) `thinking` on the assistant message, native `/api/chat` | 275 | **OUT** |
| (iii) the thought in `content` as `<\|channel>thought\n…<channel\|>` | 275 | **OUT** |
| control: (i) with the assistant turn after the last user turn | 263 | IN |
| control: (ii) with the assistant turn after the last user turn | 263 | IN |
| control: the plain marker in `content` | 293 | IN |

Why: the renderer writes an assistant message's thinking only when `i > lastUserIdx` (after the last user turn). The runner
always sends a tool result as `role: user` after each tool-call turn. In content, `stripThinking` removes every
`<|channel>…<channel|>` block from a model turn wherever it is. **None of the three shapes reaches the prompt, so arm B
equals arm A by construction. Kill clause 1: nothing sits.**

## The stub as pre-registered by the scope (numbers re-derived; not sat)

- Question: on crm-followup (47 cases: 22 train, 25 held-out, 10 with `turns`; `evals/crm-followup/cases.json`, re-counted),
  route `ollama` / `gemma4-e2b-ctx16k`, temp 0, window 16k, 3 fresh loads per arm, does arm B (each assistant tool-call
  turn carries its own reasoning, dropped before the next user turn) pass more cases than arm A?
- Baseline: `evals/crm-followup/snapshot.json`: train 0.5909 = 13/22, held-out 0.88 = 22/25 (runtime 0.40.11; the server
  is now 0.40.21, which is why arm A was to be sat fresh). mt-gemma loads (20 Nov): 224,698 prompt tokens, 81,078 reasoning
  chars and 17,582 answer chars per load, identical on all three loads; `wall_ms` 424,078 / 422,938 / 423,384. Every stub
  number checked against these files was right.
- Arm A expected: train 12–14/22, held-out 21–23/25, across-load spread ≤ 2 per split.
- Arm B: train 13–16/22, held-out 21–24/25; mechanism as fewer tool-call repeats and fewer `neither tool nor answer`.
- Kill clause 2 (window), and the decider flip: B > A (train + held-out, loads summed) by more than A's across-load spread,
  with 0 window deaths and no new `max_steps` failure.

## What step 0 settles among the stub's "unsure" lines

- "Whether Ollama `/v1` accepts `reasoning` on an input assistant message": **it does**. The `/v1` control puts the marker
  in the prompt (263 bytes, IN). The parent's "not documented" stays true of the docs; the behaviour is now measured.
- "Whether the reasoning changes the answer JSON shape": not reachable. The thought never reaches the model in the runner's shape.

## Prediction for what remains (checked by `check.py --check`)

1. Shapes (i), (ii) and (iii) give a served prompt length equal to the baseline's; the three controls do not, and their render contains the marker.
2. The transcribed render's byte length equals the served `prompt_len` on all 7 requests.
3. Verdict: **decided by construction (smoke)**. The knob is not built, no exam load sits, and `sandbox/` is not touched.
