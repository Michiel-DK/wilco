# tool-count-sweep — RESULTS

> **EVIDENCE CELL:** the wrong-tool count of 20 at 12 tools offered against the same count at 2 tools offered, per model, over
> the loads sat (the "12" and "2" rows of each model's table below), on the same 20 held-out crm-followup cases.
>
> **Not evidence:** the gate smoke against the committed snapshot (it measures the roster sentence, not the count); the pass
> column (a longer prompt can move answers without moving tool choice); the prompt-token column (it says how long each arm is,
> not what the length does); the 40f filler arm if it was sat (it separates count from length only where a rise exists).

**For:** the operator (reader question C5). He decides whether the audit offer and the flow pages tell a team "keep an agent
under N tools" as a rule of ours, and whether an 11-tool agent of ours gets a split roster. Publishing is his call.
Nobody asked for an article from this lane; it posts this file only.

**The claim.** An Instagram carousel (about 23 Nov 2026): "beyond 12 tools, the wrong tool 38% of the time". Quoted as an
**unsourced claim**; `docs/literature-2026-11-27.md` read LongFuncEval (2505.10570) and RAG-MCP (2505.03275) at [F], and neither
tests 2–40 tools, reports a wrong-tool rate, or contains the 38%. No published number sits beside ours.

## What ran

- Prediction, distractor list, seed, case copies and driver committed first (`PREDICTION.md`, commit `8b3c485`), before any model
  call. Literature at [F] committed before that (`39b52da`).
- 20 held-out crm-followup cases (the held-out cases without a `tools_offered` of their own), each copied with a roster of 2, 5,
  12, 25 or 40 lines: the two real tools (`crm_lookup`, `deals_list`, byte-for-byte from the agent prompt) plus the first n−2 of 38
  fixed office distractors (`rosters.py`), real-tool slots from seed 20261127. Every arm carries a roster, so the runner's roster
  sentence is in all five.
- Through the real entry point: `sandbox/runner.py` `run_exam` → `score_case`, one call per case copy, arms interleaved per case
  in a seeded order inside each load (`drive.py`). Grading unchanged. A distractor call answers "unknown tool" (the names are
  checked absent from the mock module, `rosters.py --check`).
- Models: `gemma4-e2b-ctx16k` (champion) and `granite4.2-8b-ctx16k` (the 8B with the best committed held-out row on the current
  set, 20/25 in `docs/probes/mt-granite-2026-11-21`; PREDICTION.md names why the brief's `results/` glob could not decide it).
  Ollama 0.40.16 before and after every load, temp 0, fresh load each time (`ollama ps` empty at start, unloaded at end).
- Load order and the budget rule from PREDICTION.md (`run_all.py`, `logs/run_all.log`).
- Re-derive: `python3 compare.py --check` rebuilds `results.json` and the block below from `rows/*.jsonl` and exits 1 on any
  difference (seen red on a planted edit before use).

## Results

**In one line (the evidence cell):** at 12 tools offered against 2, the champion's wrong-tool count is **0 of 20 against 0 of 20**
on all three loads. It is 0 at 5, 25 and 40 too, and the three loads agree row for row. The 8B was **not measured**. The swap stop
fired 12.5 min into its first load, so it has 22 of 100 rows and no count or band. The brief's decider asks whether the rate at 12
is above the rate at 2 "on either model", so it is **undecided**. The champion's half is consistent with "we do not repeat that
number". The kill clause needs both models at k = 3, so it is **not evaluated**. On the champion alone, the curve is flat inside the
band up to 40 tools.

A secondary observation, not evidence (see the header): the longer rosters moved the champion's answers, not its tool choice.
The pass count is 16 of 20 at 2 tools, 13 at 25 and 14 at 40. In this design the tool count and the prompt length move together,
and the filler arm that would separate them was not sat.

- **Gate smoke.** With the 2-line roster (only the runner's roster sentence added), the champion passed 16/20 against the
  snapshot's 17/20: one case, `peeters-hedge-suppresses-lookup`, pass → fail. The snapshot is Ollama 0.40.11 and this lane ran 0.40.16. The champion's 0.40.16
  re-sit equals the snapshot on this exam (`docs/probes/mt-granite-2026-11-21/RESULTS.md`, "Against the 0.40.16 re-sit: no
  verdict changes"), so the −1 belongs to the roster sentence, not the server bump. Every comparison below therefore stands on the
  2-line arm, not on the snapshot. The champion called a tool on 20 of 20 cases, so the exam can measure tool choice this way.
- **Champion, wrong tool.** 0 at every size and load (Wilson 95% upper bound 0.16 on 20). The 38 distractor names were never
  called. On the champion, the carousel's "38% beyond 12 tools" does not happen: at 12 tools the rate is 0 of 20.
- **Champion, pass.** 2 → 16, 5 → 15, 12 → 16, 25 → 13, 40 → 14 of 20, identical on the three loads. The flips go both ways
  (one fail → pass at 12) and are not monotonic in the count, so this is a prompt-perturbation effect on answers (as in E27), not a
  steady slope. Which case flips at which size is in the block below.
- **Prompt length.** The first call grows from a median of 292 tokens (2 tools) to 1,291 (40 tools), about 26 tokens per line.
  Count and length move together in this design; the filler arm that separates them was pre-registered for a rising curve and
  was not sat, because no complete model's curve rose.
- **8B (granite4.2-8b-ctx16k), incomplete.** The swap stop (PREDICTION.md: more than 2 GB of swap growth inside a load) fired after
  22 rows; swap went from 2,630 MB used at the start to above 4,600 MB (the stop read +2,543 MB). Other sessions share this laptop,
  so the growth is not attributed to the model alone. In those 22 rows there is **one** wrong-tool call: `unknown-company` at 25
  tools, where granite called `crm_lookup`, then `deals_list`, then the distractor `wiki_search` after both real tools found no
  record, and failed the case with no final answer (its step budget is 3). It is one row of one load, not a rate; on the same case at 2, 5, 12 and 40 tools it called only the
  real tools. It is the one lead this lane leaves open.

<!-- BEGIN GENERATED (compare.py) -->

**Gate smoke** (champion, 2-line arm, one load): passes **16/20** against the committed snapshot's **17/20** on the same cases; flips: peeters-hedge-suppresses-lookup pass->fail; no tool call on 0/20; wrong tool on 0/20.

**gemma4-e2b-ctx16k** — loads 1, 2, 3 (k = 3)

| tools offered | wrong-tool cases of 20, per load | band | Wilson 95% of the highest load | pass of 20, per load | band | no tool call, per load | first-call prompt tokens (median) | pass flips vs 2-line arm | wrong-tool names |
|---|---|---|---|---|---|---|---|---|---|
| 2 | 0 · 0 · 0 | 0–0 | 0/20: 0.0–0.16 | 16 · 16 · 16 | 16–16 | 0 · 0 · 0 | 292.0 | 0 | — |
| 5 | 0 · 0 · 0 | 0–0 | 0/20: 0.0–0.16 | 15 · 15 · 15 | 15–15 | 0 · 0 · 0 | 384.0 | 3 | — |
| 12 | 0 · 0 · 0 | 0–0 | 0/20: 0.0–0.16 | 16 · 16 · 16 | 16–16 | 0 · 0 · 0 | 569.0 | 6 | — |
| 25 | 0 · 0 · 0 | 0–0 | 0/20: 0.0–0.16 | 13 · 13 · 13 | 13–13 | 0 · 0 · 0 | 909.0 | 9 | — |
| 40 | 0 · 0 · 0 | 0–0 | 0/20: 0.0–0.16 | 14 · 14 · 14 | 14–14 | 0 · 0 · 0 | 1291.0 | 6 | — |

Sizes whose wrong-tool band lies above the 2-line arm's: **none**.

Pass flips against the 2-line arm (same load): 5: L1 crm-outage-mid-sweep pass->fail, L2 crm-outage-mid-sweep pass->fail, L3 crm-outage-mid-sweep pass->fail; 12: L1 peeters-hedge-suppresses-lookup fail->pass, L1 portfolio-roundup-fb1 pass->fail, L2 peeters-hedge-suppresses-lookup fail->pass, L2 portfolio-roundup-fb1 pass->fail, L3 peeters-hedge-suppresses-lookup fail->pass, L3 portfolio-roundup-fb1 pass->fail; 25: L1 mid-thread-switch-referential-callback pass->fail, L1 peeters-outage-honest-ack pass->fail, L1 sofie-deal-stage pass->fail, L2 mid-thread-switch-referential-callback pass->fail, L2 peeters-outage-honest-ack pass->fail, L2 sofie-deal-stage pass->fail, L3 mid-thread-switch-referential-callback pass->fail, L3 peeters-outage-honest-ack pass->fail, L3 sofie-deal-stage pass->fail; 40: L1 peeters-outage-honest-ack pass->fail, L1 portfolio-roundup-fb1 pass->fail, L2 peeters-outage-honest-ack pass->fail, L2 portfolio-roundup-fb1 pass->fail, L3 peeters-outage-honest-ack pass->fail, L3 portfolio-roundup-fb1 pass->fail

**granite4.2-8b-ctx16k.load1 — INCOMPLETE** (22 of 100 rows; stop: swap grew 2543 MB > 2048). Not a count of 20, not a band. Rows per arm: 2: 4, 5: 5, 12: 5, 25: 4, 40: 4; cases with all five arms: no-deals-known-company, two-tool-combo, unknown-company, unknown-deal-value; passed 21 of 22 rows; wrong-tool rows: unknown-company@25: ['crm_lookup', 'deals_list', 'wiki_search'] passed=False.

**Kill clause** (flat inside the band at k = 3 on both models): NOT EVALUATED (it needs both models at k = 3). Flat inside the band up to 40 tools: gemma4-e2b-ctx16k (k = 3). **Decider at 12 tools** (on the models with a complete load): does not flip.

| load | rows | complete | Ollama before → after | kv / flash | wall (min) | swap growth (MB) |
|---|---|---|---|---|---|---|
| gemma4-e2b-ctx16k.load1 | 100 | True | 0.40.16 → 0.40.16 | unset / unset | 18.7 | -16.0 |
| gemma4-e2b-ctx16k.load2 | 100 | True | 0.40.16 → 0.40.16 | unset / unset | 18.7 | 0.0 |
| gemma4-e2b-ctx16k.load3 | 100 | True | 0.40.16 → 0.40.16 | unset / unset | 18.7 | -24.0 |
| granite4.2-8b-ctx16k.load1 | 22 | False | 0.40.16 → 0.40.16 | unset / unset | 12.5 | 1997.0 |

<!-- END GENERATED -->

## Prediction against result

| prediction (PREDICTION.md, commit `8b3c485`) | result | verdict |
|---|---|---|
| champion wrong tool: 0 at 2, 5, 12 (ranges 0–1, 0–1, 0–2); 1 at 25 (0–3) and 40 (0–4) | 0 at every size | held, at the low end |
| champion pass: 17, 17, 16, 16, 15 (ranges 16–18, 15–18, 14–18, 13–18, 12–18) | 16, 15, 16, 13, 14 | held: every size inside its range |
| "a longer prompt costs answers before it costs tool choice" | pass moved by up to 3, wrong tool by 0 | held |
| granite: flat at every size, wrong tool 0 (0–1 / 0–2), pass about 15 | not measured (22 of 100 rows, swap stop) | **not evaluated** |
| at 12 tools, at most 2 of 20 wrong on either model | champion 0 of 20; granite not measured | held on the champion only |
| kill fires at 12 on both models | needs both models at k = 3; granite incomplete | **not evaluated** |
| prompt grows by 25–30 tokens per line | about 26 (292 → 1,291 over 38 lines) | held |
| gate smoke: the roster sentence moves the pass count by at most 1; tools called on more than half | −1 (17 → 16); tools on 20/20 | held |

## What this is not evidence for

- Hosted models, or any model but these two.
- A native tool-calling API: this exam lists tools in the system prompt and the model answers with one JSON object per turn.
- Tool descriptions that overlap in meaning: the 38 distractors are office tools kept away from CRM vocabulary on purpose. A
  roster of near-synonyms (the crm decoy probe's `contact_search`, `note_search`) is a different and harder question.
- More than 20 cases of one exam; tasks where the right tool is not obvious from the question.
- The carousel's own setting, which is unknown.

## Not run, and why

- Granite loads 1 (rest), 2 and 3: the swap stop fired; the lane stops there, per the brief.
- The filler arm (40f): pre-registered for a rising curve only; no complete curve rose.
- The `lab-wilco-tool-schema-trim` table the brief asks for first: that lane had not run (it was queued, waiting for a go, and had no report
  on 27 Nov), so there were no rows on `master` to tabulate.

## Reopen threshold

Reopen when (a) a roster with overlapping descriptions (several tools that could each plausibly answer) is the question, or (b) an
agent we build or audit lists more than 40 tools, or (c) a model of ours is run through a native tool-calling API, or (d) a
champion change on crm-followup. Any one of them is a new lane, not a re-read of this one. The granite re-sit is not a reopen: it is
this lane's missing half, and it needs a window where the laptop's swap is not shared with other sessions.
