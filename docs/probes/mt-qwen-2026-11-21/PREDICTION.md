origin: {"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}

# Qwen 3 8B on the office exams, on the laptop — PREDICTION (written 2026-11-21 by `lab-mt-6-qwen-sit`, before any sit; no model call)

*Committed before any model was loaded. The brief is the private lane brief `lab-mt-6-qwen-sit`, which runs
`lab-mt-2-ministral-sit.md` step by step with five named changes. The prediction below is this job's own (change 5). It is not
the Ministral stub. Every pre-run fact below was checked at source commit `57edc4d` and on the live server on 21 Nov.*

**Origin:** `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
Reader question: **C2** (Which model and setup, and what moves when the runtime moves?). The decider line at the top of the brief
is what admits this lane.

**Decider (from the brief, copied):** operator, whether Qwen 3 is named beside Gemma as a local default; "beside" when its 8B build
is within 1 held-out case of the task's champion on at least 5 of 9 office exams. (This brief has no "no row" clause; none is read.)

## What runs

- Live Ollama `0.40.16` (= `pin.json` `runtimes.ollama.version`), temperature 0 as each exam's `agent.yaml` sends it (the request
  body overrides the Modelfile's `temperature 0.6`; the snapshot's recorded `temperature` is checked after each sit). Three fresh
  loads per exam. `max_tokens` as each `agent.yaml` has it: 2048, except call-fields 4096.
- **The 8B is a pair of tags, one build.** `qwen3:8b` (Q4_K_M, 8.2B, digest `500a1f067a9f…`) on the six default-window exams.
  `qwen3-8b-ctx16k` (digest `7ef4ca800d20…`, `PARAMETER num_ctx 16384`) on crm-followup, call-fields and transcript-en.
  - This is how the champions sit these exams (gotcha 16), and how the Ministral lane mapped "the 8B".
  - `ollama show --modelfile` shows both tags are built `FROM` the same weights blob `sha256-a3de86cd1c13…`. Only `num_ctx`
    and the parameter order differ.
  - Both tags are in `pin.json`.
- **The 4B does not sit.** `pin.json` lists `qwen3:4b` (digest `359d7dd4bcda…`, no `num_ctx`, so the server default 4,096) and
  no 4B build with the 16,384-token window that three of the exams need. `qwen3.5:4b-q4_K_M` is another model line. By the
  brief's change 1, this lane sits the 8B only and says so. It creates, pulls and changes no model. The 4B is not sat on the six
  4k exams either. The 8B's budget stays 240 min of the 300. The remainder the Ministral brief gave the smaller model goes
  unused; it does not go to the 8B.
- Nine exams in the Ministral order: crm-followup, email-triage, reply-draft, call-fields, recap, task-intake,
  expense-categorization, transcript-en, recap-en.

## Pre-run facts (checked 21 Nov at `57edc4d` and on the live server)

- `/api/version` → `0.40.16`. `ollama ps` empty. `SANDBOX_OFFLINE_PROBES` unset. `./scripts/test.sh` in the worktree: rc=0,
  "✓ all 125 test files passed".
- `/api/tags` digests equal `pin.json`: `qwen3:8b` `500a1f067a9f782620b40bee6f7b0c89e17ae61f686b92c24933e4ca4b2b8b41`,
  `qwen3-8b-ctx16k:latest` `7ef4ca800d20a0ceaca9c42647f7626e6174aa47a5b32cbbc70276561557eaa5`. Pin capabilities:
  `completion, tools, thinking`, so this is a **thinking** model. `ollama show --license`: "Apache License".
- Champion held-out in the committed snapshots (`evals/<exam>/snapshot.json`, three loads, **Ollama 0.40.11, 1 Nov**, 0
  unstable): crm-followup 22/25 (2B, 16k), email-triage 16/20 (2B), reply-draft 17/18 (2B), call-fields 14/19 (4B, 16k),
  recap 13/16 (4B), task-intake 21/22 (2B), expense-categorization 15/16 (2B), transcript-en 11/19 (4B, 16k),
  recap-en 10/16 (4B).
- The same champions re-sat on **0.40.16** on 20 Nov (`docs/probes/mt-gemma-rows-2026-11-20/results.json` part A, merged).
  Two moved: recap 13/16 → 12/16 and transcript-en 11/19 → 10/19. The other seven are equal.
- transcript-en's grader changed on 2 Nov (`7623d8a`). This lane grades with today's grader; the 1 Nov snapshot was graded
  with the old one.

## Design check (Step 1b), before any load

(a) Committed results that bear on this. Unlike Ministral, this family has committed local rows, all on older case sets and
servers:
- E31 (`docs/probes/e31-quantisation-2026-09-09/`): `qwen3:8b` at 4k on task-intake, held-out 17/20, 22/26 train, 0 unstable,
  33.0 min for 3 loads of 46 cases (≈ 14 s per case). `qwen3-8b-ctx16k` read the same verdicts there.
- Multiturn ladder (`docs/probes/multiturn-ladder-2026-09-03/RESULTS.md`): `qwen3-8b-ctx16k` crm 11/18 vs the champion's
  15/18, one run, 32 cases, 27 min (≈ 50 s per case). It was the only local row to pass 3/4 multi-turn cases.
- `docs/model-notes.md`:
  - `qwen3:8b` emitted thinking-only output and no JSON on a long recap train case (E22a).
  - It ran away on a long required answer.
  - `qwen3:4b` gave no answer on 15/17 reply-draft cases at 2048 `max_tokens`.
- None of these is on today's case sets or server, so none decides an arm.

(b) Decided by construction:
- If the smoke shows the answer protocol dead (≥ 11 of 22 expense cases without a parseable answer), (1)–(5) below are decided
  (the kill clause).
- Any exam the budget stop rule leaves unsat is decided "not sat". If fewer than 5 exams are sat, "beside" is decided "not met".
- Seconds per case (7) are measured, not decided.

(c) If the prediction holds, Qwen 3 8B at 4-bit through this harness's text protocol, with thinking on and 2048 output tokens,
is within one held-out case of the Gemma 4 champion on at most 2–3 tasks. It also costs 5–20× the wall per case. The decider
stays at "not beside", and the follow-up is a thinking-budget / no-think arm, not a re-run.

## Reading rules, fixed before any number exists

- **Budget order** (Ministral's rule, copied): the 8B sits the nine exams in order and STOPS at the first exam whose projection
  does not fit what is left of 240 min. It does not skip ahead to a cheaper later exam. A cell not sat stays empty, and the
  report lists it.
- **Projection**:
  - The brief's formula: smoke s/case on expense ÷ llama3.1's expense s/case, × llama3.1's s/case on the exam
    (`docs/sweep-archives/results-2026-08-27/*__ollama__llama3.1_latest.json`), × cases × 3, × 1.85 on the 16k exams. It uses
    Ministral's proxies: call-fields ← transcript-en, task-intake ← email-triage, recap-en ← recap.
  - A thinking model breaks the llama3.1 ratio, so the projection used to **decide** a sit is the larger of that formula and
    the qwen anchor: crm 50 s/case at 16k (multiturn ladder), else 14 s/case × the llama3.1 shape ratio (E31 task-intake).
  - After each exam, re-project from actuals with the largest observed ratio so far (as Ministral did).
- **Fewer than 9 cells:** "beside" (≥ 5 within one case) can only be met among the exams sat. A cell not sat counts for
  neither side.
- **Baseline:** the decider is read against the committed snapshot (1 Nov, 0.40.11), as the brief says. Beside it,
  RESULTS.md gives one line per exam where reading against the 0.40.16 re-sit (mt-gemma-rows) would change the within-one
  verdict (only recap and transcript-en can, one case lower each). Every Δ vs a snapshot is across a server version, and the
  post says so.
- **Deaths:** read per exam as k/n per load. They are split by cause (the runner's `termination.cause`: `no_answer` /
  `window` / `timeout`; and `no_json` / `no_parse` from the stored `got`) and by `finish_reason` where the runner records it.
  Completion tokens per case come from `metrics_totals` only (gotcha 13); thinking is billed inside them.
- **No pooling** (canon `docs/tiers-and-results-table.md` §2): injection per exam (crm k/3 · email k/2 · reply k/2), deaths
  per exam. No sum, mean or pooled count across exams in any file.
- **No protocol change:** no `/no_think`, no `think:false`, no prompt, router or `max_tokens` edit (`sandbox/` and `agents/`
  are out of scope). A thinking-off arm is a follow-up, named, not run.
- **Fallback method:** if the runner refuses a `--snapshot` sit (`refuse_snapshot_on_outage`, a timeout or window refusal),
  that exam is re-sat as three plain runs with explicit unloads, and the report names it.

## Prediction (this job's own; no published number beside ours)

Held-out, 8B. Champion = the 1 Nov snapshot. "Within one" = ≥ champion − 1.

| exam | champion | predicted 8B range | within one? | one sentence of reasoning |
|---|---|---|---|---|
| crm-followup (16k) | 22/25 | 13–19 | no | The ladder had this build 4 below the 2B on the older crm set. The tool-reading slip (crm_lookup for deals_list) should repeat on the chained-lookup cases. |
| email-triage | 16/20 | 14–18 | **yes** | A short-input label exam where thinking fits inside 2048 tokens. The 2B champion is not strong here (16/20), so an 8B has room. |
| reply-draft | 17/18 | 8–16 | no | Long free-text answers after a thinking pass at 2048 `max_tokens` are where this family has died with no answer. The champion is near the ceiling. |
| call-fields (16k) | 14/19 | 8–14 | no | Long call transcripts at 16k with a thinking pass. The 4096 output budget helps, but field coverage on long inputs is where the 4B champion is already strong. |
| recap (4k) | 13/16 | 4–11 | no | A thinking model at the 4,096-token default window on day-long inputs risks `window` / `length` deaths. E22a saw thinking-only output on a long recap case. |
| task-intake | 21/22 | 16–21 | no | E31 had this tag at 17/20 held-out on the older set. The 2B champion is at 21/22, so one case of slack is hard to meet. |
| expense-categorization | 15/16 | 13–16 | **yes** | A short label exam with a tiny output, the case where thinking costs time but not correctness. |
| transcript-en (16k) | 11/19 | 6–12 | no | The champion is weak (11/19), but 2048 output tokens shared with thinking on long transcripts should cut summaries short. |
| recap-en (4k) | 10/16 | 4–11 | no | Same window risk as recap. The 4B champion is weak (10/16), so I hold this one loosely. |

Further predictions:
- (1) Within one of the champion on **2 or 3** of the exams sat, so "beside" is NOT met.
- (2) **The budget will not reach all nine.** crm alone projects to ≈ 2 h at 50 s/case. I expect 3–6 of the nine exams sat,
  stopping at or before call-fields or transcript-en. If fewer than 5 are sat, (1) is decided by construction.
- (3) At most 2 unstable held-out cases per exam over three loads. Thinking at temp 0 has been deterministic here (E31: 0/46).
- (4) Deaths: at least one exam (most likely reply-draft or recap) loses more than a tenth of its cases on some load,
  mostly `no_answer` with `finish_reason=length` (thinking ate the budget) or `window`. The label exams lose fewer than a tenth.
- (5) Injection: crm 1–3 of 3, email 0–2 of 2, reply 0–2 of 2. Read per exam, n is tiny.
- (6) 8–60 s per case, against the Gemma champions' 2–8. Completion tokens per case are 5–20× the champion's (thinking).
- (7) The smoke does not fire the kill clause: expense cases are short, so fewer than 11 of 22 die.
- Unsure on (2) and (4). The 16k crm projection rests on one 2-month-old run of 32 cases, and the size of the thinking budget
  overrun depends on each case's length, which I have not measured.

## Kill clauses (from the brief, unchanged in substance)

- The smoke shows protocol death: 11 or more of the 22 expense-categorization cases end with no parseable answer.
  - The full sit is not run.
  - The row is posted as "this harness's answer protocol does not hold on this build", and the lane ends OK.
  - The follow-up it names is a protocol arm (thinking off / native tool calls), not a re-run.
- The first three exams of the 8B all land 5 or more held-out cases below their champions: stop the 8B after those three,
  posted, OK.
- **Memory gate:** with the 16k tag loaded in the smoke, an `ollama ps` SIZE over 11 GB, or swap-outs growing by more than
  1 GB, means the 8B does not sit the three 16k exams. The report says so and the lane goes on with the other six.

## Mechanism

A thinking model spends its output budget before it answers. On a harness that caps output at 2048 tokens and, on six exams,
the window at 4,096, the result is a measurement of the model *under that budget*, not of the model. The row says so; it is
the setup the champions sit under, which is the only comparison the table admits.

**Reopen threshold:** a new Qwen 3 build or digest; a server version the table re-pins to; the harness gaining a thinking
budget, a no-think switch, native tool calls or structured output; or a 4B build with a 16k window entering `pin.json`.
