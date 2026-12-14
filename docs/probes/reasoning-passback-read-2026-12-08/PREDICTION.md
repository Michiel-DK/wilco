# Prediction: does the runner pass a model's reasoning back between turns? (code read, per interface)

> Written 8 Dec 2026 by the scope job (`hf-adapters-qwen4-scope-2026-12-08`) from the code pointers it read at
> `origin/master` `379c3e2`; committed here verbatim, alone, before the table (`TABLE.md`) was written. Nothing in it is
> corrected afterwards: the table is the answer.

**For:** the operator. Nobody else asked for it.

**Origin:** `{"kind": "repo", "url": "https://github.com/NielsRogge/harbor-hf-jobs/blob/main/docs/ple-results.md", "label": "public PLE results page: Codex runs through a relay that did not pass the model's reasoning back between turns scored lower and were superseded (Inkling-2-Small 27.8 then 33.5, GLM-5.3-Flash 15.2 then 21.6, Inkling-2-Mini 21.2 then 23.6); operator inbox 8 Dec 2026"}`

## Prediction (verbatim from the brief)

"Every tool-loop interface is `no` (the loop appends the answer text only, and no adapter adds a reasoning field to an assistant
message it sends). Every local champion route is `not applicable`, because thinking is off there. At least one hosted route in
`routes.yaml` or in a committed probe ran a reasoning model through the loop with reasoning on, so at least one cell is `no` on a
model that reasons. Written 8 Dec 2026 by the scope job from the lines above."

## Decider (from the brief)

The operator decides whether an A/B "reasoning passed back or not" on crm-followup is queued (it needs a GPU go or paid API use).
Flips to "propose it" when at least one cell of the table is `no` for a route whose model reasons on a multi-turn exam; stays
"nothing to test" when every such cell is `yes` or `not applicable`.
