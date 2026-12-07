---
origin: {"kind": "inbox", "url": "https://thinkingmachines.ai/blog/defeating-nondeterminism-in-llm-inference/", "label": "operator 24 Nov 2026: a smaller version of Thinking Machines' own tech; 'Defeating Nondeterminism in LLM Inference' (10 Sep 2025; rank C until lab-inf-14 reads it in full)"}
reader_question: B1 (Does it give the same answer twice?); here, the same request answered alone and while three other exam sittings are in flight on the one Ollama the studio ships
decider: the operator, for the studio path. Whether the flow kit's build note (in a private repo) and the demo READMEs that name Ollama get the line "one model request at a time: `OLLAMA_NUM_PARALLEL=1`, or the model step serialised in n8n", and whether the 1 Dec inference-lab card may say "also on Ollama"
flips_when: to "no line, the caveat stays MLX-only" when 0 of 60 verdicts move in every one of the four concurrent sittings AND the parsed answers differ on at most 2 of 60 in every sitting; stands (the line is written, his wording) when any sitting moves a verdict or differs on 3 or more answers
parent: inference-lab PR #24 (`lab-inf-16-batch-invariance`, merged 1 Dec 2026, `2260482`), read-only here through `git show origin/main:`
queued_by: lab-followup-scope-2026-12-03
level: private
---

# ollama-parallel-slots: prediction (committed before any model was loaded by this lane)

**For:** the operator, who gave the go for the parent and holds its card wording. Nobody asked for a new deliverable: the lane writes
this file, `RESULTS.md`, the driver, the check and one `docs/experiments.md` line, never the kit line or the card.

Written 3 Dec 2026 by the scope job `lab-followup-scope-2026-12-03`, before any model was loaded. Reader question B1. The stub is kept
verbatim below; what the lane re-derived before this commit is in "Seen before this commit", and two corrections to the stub's
mechanics are in the addendum. The flip lines are unchanged.

> **Arms.** G: two solo sittings per exam on the lane's 4-slot Ollama 0.40.19 server (gate, 60 of 60 equal or the lane stops). C: one
> copy alone on the same server. P: four copies at once, per exam. Compared with G per case on the canonical parsed answer and the verdict.
>
> **Gate G.** 60 of 60 equal across the two solo sittings (the snapshots show every case stable over 3 loads on 0.40.11; the parent's
> solo gate was byte-identical on MLX). If not, the kill has fired.
>
> **Control C.** 0 of 60 answers differ, 0 verdicts moved (the parent's batch-of-1 control: the code path is not the cause, the mates are).
>
> **Main number, P.** Per copy: parsed answers differing 10 to 40 of 60 (point 22). Why below the parent's 49 to 56: the parent compared
> raw bytes of 200-token completions, this lane compares the parsed JSON object, which hides differences in whitespace and in text the
> parser drops; the free-text fields (reply drafts, summaries, field values) still carry wording changes. Verdicts moved per copy: 1 to 6
> of 60 (point 3), in both directions, more on call-fields (long transcripts, 4,096 output budget) than on email-triage. Union across the
> four copies: 3 to 10 of 60. Cases moved in all four copies: 0 to 2.
>
> **Decider, as integers.** The flip (no kit line; the batching caveat stays MLX-only) needs BOTH, in every one of the four copies: 0
> verdicts moved AND at most 2 of 60 answers differing. The scope expects the flip NOT to be reached: the prediction is that overlapping
> requests on Ollama move verdicts, as batch mates did on MLX, and the kit line is written.
>
> **Memory gate.** Four slots at the 16,384 window of gemma4-e4b-ctx16k fit without 500 MB of new swap: unsure (point: they fit; the
> model alone is 6.1 GB on disk). If not, two slots, said in the headline.
>
> **Kill.** G fails on any case (the runtime alone is unstable: post it, no P as evidence). The lane server does not start or the runner
> cannot reach it (nothing is posted; RETRY). Swap 2 GB or more over lane start (stop, post what was sat). The app cannot be restored
> (first line of the report, the command to run by hand).
>
> **By construction, not run as evidence.** C equal to G (one request in flight is one request, whatever the slot count). A fixed set of
> four identical prompts in flight would repeat (the parent: a fixed batch repeats); not sat, the exams have no duplicate case.
>
> **What this cannot say.** One server version (0.40.19), one slot count, two models, one pass of P. Whether the answers that differ are
> better or worse (the exam's verdict is the only judge). Raw completion bytes (the runner stores the parsed object and token counts, not
> the text). Whether `OLLAMA_NUM_PARALLEL=1` makes the studio's flows slower in practice (not timed in n8n). The app server's own default
> slot count is read from a log, not measured.

## Seen before this commit (re-derived by the lane, 3 Dec 2026, 21:50–22:05 WET)

- **Case counts.** `evals/email-triage/cases.json` 28 cases, `evals/call-fields/cases.json` 32 cases: 60. The stub's "unsure" is settled.
- **Champions.** `agents/email-triage/agent.yaml`: ollama, `gemma4:e2b-it-qat`, temperature 0.0, max_tokens 2048.
  `agents/call-fields/agent.yaml`: ollama, `gemma4-e4b-ctx16k`, temperature 0.0, max_tokens 4096. Digests in `ollama list`:
  `07ea59a47401` and `3170fdf59c93`. Both on disk; nothing pulled.
- **Server.** `ollama --version` 0.40.19, `/api/version` `{"version":"0.40.19"}`. `ollama ps` lists no model. `vm.swapusage` used 0.00M.
  16 GB M1 Pro.
- **Parent numbers**, read in inference-lab `LESSONS.md` row "batch-invariance" at `origin/main`: per batched sitting 49, 52, 56, 56 of 60
  differ in bytes and 4, 4, 9, 6 verdicts move; batch-of-1 0 of 60; 9 cases moved in at least one sitting.
- **The app server's own slot count (diagnostic, not evidence).** Ollama 0.40.19 loads through `llama-server`. All 79 `starting llama-server`
  lines in the kept `~/.ollama/logs/server*.log` carry `-np 1`, and the server config line reads `OLLAMA_NUM_PARALLEL:0`. The last app
  loads of `gemma4:e2b-it-qat` (blob `3646b4c1…`) read `-c 16384 -np 1`. The `gemma4-e4b-ctx16k` blob (`e8b6a059…`) is **not found in the
  log** (no load in the kept files). So on this Mac the shipped app already runs one slot by default. That bears on the kit line's
  wording, not on this lane's question: the question is what happens when the slot count is above one.

## Addendum: two corrections to the stub's mechanics (before the commit; the flip lines are unchanged)

1. **e2b's window.** The stub's memory gate says e2b runs at "the server's default 4,096 window". The app's own log shows e2b loaded at
   `-c 16384` on 0.40.19. The lane reads the window its own server gives each slot from `server.log` (`-c`, `-np`, and llama-server's
   per-slot context line) and states it beside the slot count in the RESULTS headline. If the per-slot window on the lane server is
   below 16,384 for call-fields, every arm (G, C and P alike) runs at that window, P against G stays like for like, but RESULTS says the
   studio's shipped call-fields configuration was not the one tested.
2. **The mates in P are mostly copies of the same case.** P starts four copies of the same exam, in the same case order, within one
   second. While their answers agree, the four copies stay in lockstep, so most of the time the four requests in flight are the SAME
   prompt, which is close to the parent's "copies" condition (in the parent, a batch of copies also differed from solo, 28 of 28 in arm 1;
   for a fixed batch the answer repeated). Consequence for the numbers: the per-copy differences are expected to be correlated across
   copies, so the union should sit close to the per-copy count, and the "moved in all four" count may be higher than the stub's 0 to 2.
   The arm is not changed. `run.py` records each case's start offset per copy (cumulative wall time) so RESULTS can say whether the mates
   were copies of the same case or other cases.

**Effect check (gotcha 1), committed in advance.** `-np 4` on a command line does not prove four requests ran together. RESULTS counts the
distinct slot ids that took tasks during P in `server.log` and quotes the lines; if only one slot took tasks, P measured nothing and is
posted as such.
