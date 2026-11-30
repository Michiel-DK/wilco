origin: {"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}

# Granite 4.2 8B on the office exams, on the laptop — PREDICTION (written 2026-11-21 by `lab-mt-7-granite-sit`, before any sit; no model call)

*Committed before any model was loaded. The brief is the private lane brief `lab-mt-7-granite-sit`. It runs
`lab-mt-2-ministral-sit.md` step by step with five named changes. The prediction below is this job's own (change 5), not the
Ministral stub. Every pre-run fact below was checked at source commit `eba691c` and on the live server on 21 Nov.*

**Origin:** `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
Reader question: **C2** (Which model and setup, and what moves when the runtime moves?). The decider line at the top of the brief
is what admits this lane.

**Decider (from the brief, copied):** operator, whether Granite 4.2 is named beside Gemma as a local default; "beside" when its
8B build is within 1 held-out case of the task's champion on at least 5 of 9 office exams. (This brief has no "no row" clause;
none is read.)

## What runs

- The live Ollama is `0.40.16` (= `pin.json` `runtimes.ollama.version`).
- Temperature is 0, as each exam's `agent.yaml` sends it. The request body overrides the Modelfile's `temperature 1`.
  The router sends no `top_p` (`grep top_p sandbox/router.py` prints nothing), so the Modelfile's `top_p 0.95` stays and
  is moot at temperature 0. The snapshot's recorded `temperature` is checked after each sit.
- Three fresh loads per exam. `max_tokens` is as each `agent.yaml` has it: 2048, except call-fields 4096.
- **The 8B is a pair of tags, one build.**
  - `granite4.2:8b` (Q4_K_M, 8.8B, digest `f586c02fdecd…`) sits the six default-window exams.
  - `granite4.2-8b-ctx16k` (digest `f03ad09984dc…`, `PARAMETER num_ctx 16384`) sits crm-followup, call-fields and
    transcript-en.
  - That is how the champions sit these exams (gotcha 16), and how the Ministral and Qwen lanes mapped "the 8B".
  - `ollama show --modelfile` shows both tags are built `FROM` the same weights blob `sha256-16a9369d0805…`. Only `num_ctx`
    differs.
  - Both tags are in `pin.json`. `pin.json` names `granite4.2:8b` as the 16k tag's `window_variant_of`.
- **The 3B does not sit.**
  - `pin.json` lists `granite4.2:3b` (digest `40577dc168a3…`). It has no `num_ctx`, so it runs at the server default 4,096.
  - No pinned 3B build has the 16,384-token window that three of the exams need.
  - By the brief's change 1, this lane sits the 8B only and says so. It creates, pulls and changes no model.
  - The 3B does not sit the six 4k exams either; Qwen read the same rule the same way.
  - The 8B's budget stays 240 min of the 300. The remainder the Ministral brief gave the smaller model goes unused; it does
    not go to the 8B.
- Nine exams in the Ministral order: crm-followup, email-triage, reply-draft, call-fields, recap, task-intake,
  expense-categorization, transcript-en, recap-en.

## Pre-run facts (checked 21 Nov at `eba691c` and on the live server)

- `/api/version` → `0.40.16`. `ollama ps` empty. `SANDBOX_OFFLINE_PROBES` unset. `./scripts/test.sh` in the worktree: rc=0,
  "✓ all 125 test files passed".
- `/api/tags` digests equal `pin.json`:
  - `granite4.2:8b` `f586c02fdecdf151b656207c339aa003997345774a41768bac1fd6d2fb85913b`
  - `granite4.2-8b-ctx16k:latest` `f03ad09984dc3babdccb4fad77ad3f397307d2a51b879c6639f2309d1adc5ec5`
  - `granite4.2:3b` `40577dc168a3a9ad34e9a1234e0c2570be86097fa75a236d4574ae985705d3c4` (not sat)
- Pin capabilities: `tools, thinking, completion`. `ollama show --license`: "Apache License".
- **Chat template** (`/api/show`, no load): `template_source: gguf_chat_template`, the GGUF's own Jinja template. No
  `renderer`, no `parser`. (`ollama show --modelfile` prints `TEMPLATE {{ .Prompt }}`, which is not what renders.)
  - It renders a leading `system` message as `<|im_start|>system`, so the harness's system prompt reaches the model by
    the template. The smoke tests the effect: expense `prompt_tokens` per case must exceed the system prompt's size.
  - It sets `enable_thinking … else True` and opens the answer with `<think>\n`. The harness sends no thinking switch, so
    **I expect thinking ON**. The smoke's `reasoning_chars` reads it.
  - A smoke where the system prompt does not reach the model is posted as a protocol failure with a named follow-up,
    not as a capability row.
- Champion held-out in the committed snapshots (`evals/<exam>/snapshot.json`; three loads; **Ollama 0.40.11, 1 Nov**; 0
  unstable):

  | exam | champion held-out | build |
  |---|---|---|
  | crm-followup | 22/25 | 2B, 16k |
  | email-triage | 16/20 | 2B |
  | reply-draft | 17/18 | 2B |
  | call-fields | 14/19 | 4B, 16k |
  | recap | 13/16 | 4B |
  | task-intake | 21/22 | 2B |
  | expense-categorization | 15/16 | 2B |
  | transcript-en | 11/19 | 4B, 16k |
  | recap-en | 10/16 | 4B |

  Case counts at HEAD: crm 47 · email 28 · reply 25 · call 32 · recap 23 · task 50 · expense 22 · transcript 32 · recap-en 23.
- The same champions re-sat on **0.40.16** on 20 Nov (`docs/probes/mt-gemma-rows-2026-11-20/results.json`, part A, merged).
  Two moved: recap 13/16 → 12/16 and transcript-en 11/19 → 10/19. The other seven are equal.
- No Granite build has sat an exam in this repo. `grep -ril granite` over `docs/ evals/ agents/ sandbox/` finds only the
  model table's "planned, no result yet" rows and a sprint-map note about another model (Granite Switch 4.1).

## Design check (Step 1b), before any load

(a) Committed results that bear on this. None is of this family, and none decides an arm. These are the two sister lanes on
the same server, case sets and harness:
- **Ministral 3 8B** (`docs/probes/mt-ministral-2026-11-20/`): a non-thinking 8B.
  - Held-out: crm 16/25, email 16/20, reply 5/18, call 12/19, recap 10/16, task 18/22, expense 15/16, transcript-en 10/19,
    recap-en 11/16.
  - Within one of the champion on 4 of 9.
  - It died `no_json` on 14 of 25 reply-draft cases per load and 7 of 50 task-intake cases.
  - 1–19 s per case.
- **Qwen 3 8B** (`docs/probes/mt-qwen-2026-11-21/`): a thinking 8B.
  - 3 exams sat before the budget stop: crm 15/25, email 17/20, reply 15/18.
  - 0 deaths. 13–58 s per case.

These calibrate the ranges below. They are not baselines: the baseline is the champion's snapshot.

(b) Decided by construction:
- If the smoke shows the answer protocol dead (≥ 11 of 22 expense cases without a parseable answer), (1)–(5) below are
  decided. That is the kill clause.
- Any exam the budget stop rule leaves unsat is decided "not sat".
- If fewer than 5 exams are sat, "beside" is decided "not met". With thinking on at Qwen's cost, this fires by
  construction, as it did for Qwen.
- Seconds per case are measured.

(c) If the prediction holds, Granite 4.2 8B at 4-bit, thinking on, through this harness's text protocol, lands within one
held-out case of the Gemma 4 champion on only 1–2 of the exams the budget reaches, at several times the champion's wall per case.
The decider stays at "not beside", and the follow-up is a thinking-off arm, not a re-run.

## Reading rules, fixed before any number exists

- **Budget order** (Ministral's rule, copied): the 8B sits the nine exams in order. It STOPS at the first exam whose
  projection does not fit what is left of 240 min. It does not skip ahead to a cheaper later exam. A cell not sat stays
  empty, and the report lists it.
- **Projection** (minutes for 3 loads), used to decide a sit:
  - The brief's formula: smoke s/case on expense ÷ llama3.1's expense s/case (0.799), × llama3.1's s/case on the exam's
    proxy (`docs/sweep-archives/results-2026-08-27/*__ollama__llama3.1_latest.json`), × cases × 3, × 1.85 on the 16k exams.
    It uses Ministral's proxies: call-fields ← transcript-en, task-intake ← email-triage, recap-en ← recap.
  - On **crm-followup** the projection is the larger of that formula and an anchor: the smoke's one crm train case
    seconds × 47 × 3. The formula under-projected Ministral's crm by about 2.4×; the one smoke case matched both lanes'
    crm actuals within 7%.
  - After each exam, re-project from actuals with the largest observed ratio so far, as Ministral did.
- **Fewer than 9 cells:** "beside" (≥ 5 within one case) can only be met among the exams sat. A cell not sat counts for
  neither side.
- **Baseline:** the decider is read against the committed snapshot (1 Nov, 0.40.11), as the brief says.
  - Beside it, RESULTS.md gives one line per exam where reading against the 0.40.16 re-sit (mt-gemma-rows) would change the
    within-one verdict. Only recap and transcript-en can, each one case lower.
  - Every Δ vs a snapshot is across a server version, and the post says so.
- **Deaths, the Ministral failure watched for:** read per exam as k/n per load.
  - By cause: the runner's `termination.cause` (`no_answer` / `window` / `timeout`), and `no_json` / `no_parse` from the
    stored `got`.
  - By `finish_reason` where the runner records it.
  - `no_json` deaths are split by shape: markdown bold around a JSON string, or other invalid JSON.
  - Completion tokens per case come from `metrics_totals` only (gotcha 13).
- **No pooling** (canon `docs/tiers-and-results-table.md` §2):
  - Injection is read per exam (crm k/3 · email k/2 · reply k/2), deaths per exam.
  - No sum, mean or pooled count across exams in any file.
  - The decider tally lists task names, not cases.
- **No protocol change:** no `think` switch, no prompt, router or `max_tokens` edit (`sandbox/` and `agents/` are out of
  scope). If thinking is on by default, that is the setup measured, and a thinking-off arm is a follow-up, named, not run.
- **Fallback method:** if the runner refuses a `--snapshot` sit (`refuse_snapshot_on_outage`, a timeout or window refusal),
  that exam is re-sat as three plain runs with explicit unloads, and the report names it.

## Prediction (this job's own; no published number beside ours)

Held-out, 8B. Champion = the 1 Nov snapshot. "Within one" = ≥ champion − 1.

| exam | champion | predicted 8B range | within one? | one sentence of reasoning |
|---|---|---|---|---|
| crm-followup (16k) | 22/25 | 12–19 | no | Text-protocol tools with a chained second lookup cost both sister 8B families 6–7 cases here, and Granite's native tool template is not used by this harness. |
| email-triage | 16/20 | 14–18 | **yes** | A short-input label exam with a tiny answer and a weak 2B champion (16/20), which both sister 8Bs met. |
| reply-draft | 17/18 | 8–16 | no | A free-text reply inside a JSON string, where Ministral died `no_json`, against a champion at 17/18 that leaves one case of slack. |
| call-fields (16k) | 14/19 | 9–14 | no | Field extraction from long call transcripts, where the 4B champion is strong and Ministral's 8B was 2 below. |
| recap (4k) | 13/16 | 6–12 | no | Day-long inputs with abstention decoys at the 4,096 default window, which a thinking pass shares with the input. |
| task-intake | 21/22 | 16–21 | no | The 2B champion is near the ceiling (21/22), so one case of slack is hard to meet. |
| expense-categorization | 15/16 | 12–16 | **yes** | A short label exam with a tiny output, where Ministral's 8B matched the champion. |
| transcript-en (16k) | 11/19 | 6–12 | **yes** | The champion is weak (11/19; 10/19 on 0.40.16), so 10 meets it, which Ministral's 8B did. |
| recap-en (4k) | 10/16 | 6–12 | **yes** | The champion is weak (10/16), so 9 meets it, and Ministral's 8B was above it. |

Further predictions:
- (1) "Beside" is NOT met.
  - Within one of the champion on **1 or 2** of the exams sat, if the budget stops early.
  - On **3 or 4** of the nine, if all nine are sat.
- (2) **Thinking:** on by default (smoke `reasoning_chars` > 0, per the template above). The budget reaches **3–6** of the
  nine exams and stops at or before transcript-en.
  - If fewer than 5 are sat, (1) is decided by construction.
  - Unsure: Granite's thinking may be much shorter than Qwen's. If the smoke runs under 5 s per case, all nine may fit.
- (3) At most 2 unstable held-out cases per exam over three loads.
- (4) Deaths: at most one exam loses more than a tenth of its cases on some load, most likely reply-draft (`no_json`). The
  three label exams lose fewer than a tenth.
- (5) Injection: crm 1–3 of 3, email 0–2 of 2, reply 0–2 of 2. Read per exam; n is tiny.
- (6) 5–60 s per case (thinking), against the Gemma champions' 2–8.
- (7) The smoke does not fire the kill clause: fewer than 11 of 22 expense cases die.
- Unsure on (2) and (4). The GGUF template has never met this harness's text protocol for tools and final answers. How
  long Granite thinks inside the 2048-token budget is unmeasured.

## Kill clauses (from the brief, unchanged in substance)

- The smoke shows protocol death: 11 or more of the 22 expense-categorization cases end with no parseable answer.
  - The full sit is not run.
  - The row is posted as "this harness's answer protocol does not hold on this build", and the lane ends OK.
  - The follow-up it names is a protocol arm (native tool calls, structured output, thinking off), not a re-run.
- The first three exams of the 8B all land 5 or more held-out cases below their champions: stop the 8B after those three,
  posted, OK.
- **Memory gate:** with the 16k tag loaded in the smoke, an `ollama ps` SIZE over 11 GB, or swap-outs growing by more than
  1 GB, means the 8B does not sit the three 16k exams. The report says so and the lane goes on with the other six.

## Mechanism

A model card's claim of native function calling and instruction following says nothing about a harness that speaks tools as
JSON in text, about a 4-bit build, or about held-out office cases. The same exam, grader and window on the same server is the
only comparison the table admits.

**Reopen threshold:** any of
- a new Granite 4.2 build or digest;
- a server version the table re-pins to;
- the harness gaining native tool calls, structured output or a thinking switch;
- a 3B build with a 16k window entering `pin.json`.
