# Does passing the champion's own reasoning back inside the tool loop change its crm-followup score? RESULTS (9 Dec 2026)

origin: {"kind": "repo", "url": "https://github.com/NielsRogge/harbor-hf-jobs/blob/main/docs/ple-results.md", "label": "public PLE results page: Codex runs through a relay that did not pass the model's reasoning back between turns scored lower and were superseded (Inkling-2-Small 27.8 then 33.5, GLM-5.3-Flash 15.2 then 21.6, Inkling-2-Mini 21.2 then 23.6); operator inbox 8 Dec 2026"}

**For:** the operator, who holds the decider on a default-off "pass the reasoning back" knob in `sandbox/runner.py`. Nobody
asked for a deliverable, and this file is not a page or an article. Parent: `docs/probes/reasoning-passback-read-2026-12-08/TABLE.md`.

> **EVIDENCE CELL:** Ollama 0.40.21, `gemma4-e2b-ctx16k`, sent the runner's own message shape (system, user, an assistant
> tool-call turn, then the tool result as `role: user`; `sandbox/runner.py:788`, `:793`). A 17-byte marker in the passed-back
> thought added **0 bytes** to the served prompt in all three shapes: 275 = 275 = 275 = 275. The matched controls, with the
> thought on an assistant turn after the last user turn, add +46 bytes with the marker IN. **None of the three shapes reaches the prompt.**
>
> **Not evidence:** the transcribed render (`step0/step0.py` `render`) is the second lock, not the first. It matches the
> served byte length on all 8 requests, which is why its text can be read as the prompt, but the verdict stands on the
> served lengths alone. No exam case was sat, so this file carries no crm-followup score for either arm.

## Step 0: what reaches the served prompt

Served `prompt_len` (bytes) is read off the second instance's log (`step0/served-prompt-len.log`, OLLAMA_DEBUG=2). The server
does not log the prompt text. A 17-byte marker that reached the prompt would change the length.

| shape | served `prompt_len` | compared with | Δ bytes | marker in prompt |
|---|---|---|---|---|
| baseline: the runner as it is (`/v1`) | 275 | — | — | — |
| (i) `reasoning` on the assistant message, `/v1` | 275 | baseline | +0 | OUT |
| (ii) `thinking` on the assistant message, native `/api/chat` | 275 | baseline | +0 | OUT |
| (iii) thought in `content` in Gemma 4's channel format (`<\|channel>thought`…`<channel\|>`), `/v1` | 275 | baseline | +0 | OUT |
| matched base for the next two: assistant turn last, no thought, `/v1` | 217 | — | — | — |
| control for (i): assistant turn after the last user turn | 263 | matched base | +46 | IN |
| control for (ii): assistant turn after the last user turn | 263 | matched base | +46 | IN |
| control for (iii): plain marker in `content` | 293 | baseline | +18 | IN |

**Verdict: decided by construction (smoke): the served template drops a passed-back thought.**

+46 = `<|channel>thought\n` (18) + the marker (17) + `\n<channel|>` (11). +18 = the marker plus one space.

**Why, from the renderer** (`model/renderers/gemma4.go` at Ollama tag v0.40.21, copy `step0/gemma4.go.v0.40.21.txt`):
- `:97` writes an assistant message's thinking only when `i > lastUserIdx`, that is, after the last user turn. The runner
  appends every tool result as `role: user`, so during a tool loop every assistant tool-call turn sits before a user turn.
  Its thought is dropped in shapes (i) and (ii). It would be kept only on the last message of the history, and the runner
  never ends a request on an assistant turn.
- `:180` runs `stripThinking` on every model turn's content, wherever it sits, so shape (iii) is removed in all positions.
- The renderer turns thinking on by default for this model. The system turn carries `<|think|>\n`, which accounts for the
  10 bytes a think-unset render misses (`step0/step0.py` docstring). This is consistent with the parent's 81,078 reasoning chars.

## Prediction → result → verdict

| # | prediction (`PREDICTION.md`, P below) | result | verdict |
|---|---|---|---|
| 1 | (i)–(iii) served = baseline; each control ≠ its matched base, marker IN | 275 ×4; controls +46, +46, +18, IN | **held** |
| 2 | render byte length = served `prompt_len` on every request | 8 of 8 equal | **held** |
| 3 | kill clause 1: decided by construction, nothing sits | no exam load sat, no knob built | **killed (by construction)** |
| — | the scope's stub A/B (arm A train 12–14/22, held-out 21–23/25; arm B train 13–16/22, held-out 21–24/25) | not sat | **killed** by kill clause 1 |

**What the stub's "unsure" lines turned out to be:**
- Ollama `/v1` does accept `reasoning` on an input assistant message. The `/v1` control puts it in the prompt (+46, IN).
- The drop happens in the renderer's position rule, not at the endpoint.

**Decider line, read against it.** The flip needs arm B to beat arm A by more than arm A's spread. Arm B's prompts are
byte-identical to arm A's, so it cannot. The knob stays off and the runner keeps dropping reasoning. **That is now a measured
choice on this runner's protocol:** with tool results sent as `role: user`, Ollama's gemma4 renderer would discard a
passed-back thought anyway. The PLE page's gain, measured with a relay that passes reasoning through a native tool protocol,
does not transfer to this harness as it is built.

## Reopen threshold

- **A runner that sends native `tool_calls` on the assistant message and the tool result as `role: "tool"`.** This is the
  arm that would actually be uncertain. Renaming `user` to `tool` alone is not enough: the renderer skips every `tool`
  message (`:82`) and renders tool responses only after an assistant message that carries `ToolCalls` (`:118`). A bare role
  swap would silently drop every tool result from the prompt. That arm is a protocol change for every tool-loop exam (arm A
  moves too), not a default-off knob, so it is the operator's decision (an open operator question).
- A new Ollama version whose `gemma4.go` changes the `i > lastUserIdx` rule or `stripThinking`, or a crm champion served by
  a different renderer. Re-run `step0/step0.py` (seconds, CPU) before any A/B.

## Compute

No exam load. The step 0 smoke ran three times on a second Ollama instance (port 11435, PID recorded and stopped by number),
with 8 requests at most per run, `max_tokens`/`num_predict` 1. The third run is the one recorded here. The first fixed the
render's think line, and the second replaced a sample e-mail address in the messages (public-leak check). The 3.8 GiB model
runner loaded with `runner.vram="0 B"`. A separate 424.1 MiB runner reported 424.1 MiB of VRAM in the same log. It is unread,
and plausibly the model's second blob (projector). Total wall time was under a minute per run.

## Re-derive

```sh
python3 docs/probes/reasoning-passback-ab-2026-12-08/check.py --check
```

`check.py` recomputes the render from each row's `request_messages` (`reasoning` on a `/v1` message mapped to `thinking`).
It never trusts the stored text. It also checks render length = served length, the log against `step0.json`, (i)–(iii)
= baseline, each control ≠ its matched base with the marker IN, and the verdict. Every table row above must be a generated row.

## Files

`PREDICTION.md` (P) · `step0/step0.py` (the smoke and the render) · `step0/gemma4.go.v0.40.21.txt` (renderer source,
github.com/ollama/ollama @ v0.40.21) · `step0/served-prompt-len.log` (the 8 served lengths) · `step0.json` (requests,
served lengths, renders) · `check.py` · this file. Only this file and `PREDICTION.md` are in the public copy; the
smoke script, the log, `step0.json` and `check.py` stay in the working repo. The renderer source is public at the tag above.
