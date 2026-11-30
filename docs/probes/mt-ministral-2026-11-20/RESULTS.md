# Ministral 3 8B and 3B on the office exams, on the laptop — RESULTS (2026-11-20)

> **EVIDENCE CELL:** origin `{"kind": "operator", "url": null, "label": "operator 18 Nov 2026: fix the Mistral gap; a model table for the small models that run on this laptop"}`.
> Ollama **0.40.16** before the first load and after the last (every sit); `ministral-3:8b` `1922accd5827ebe6…` / `ministral-3-8b-ctx16k` `1c12590b6bc3…`,
> `ministral-3:3b` `f04aa1c738f6…` / `ministral-3-3b-ctx16k` `46c7ef495170…` (Q4_K_M both); three fresh loads per cell, temperature 0.0 recorded in every
> aggregate; **0 unstable cases in every cell**. Held-out, per exam — 8B · 3B · champion snapshot (Gemma 4, **Ollama 0.40.11, 1 Nov**, so every Δ is
> across a server version):
>
> | exam | 8B | 3B | champion (0.40.11, 1 Nov) | 8B deaths per load | 3B deaths per load |
> |---|---|---|---|---|---|
> | crm-followup (16k) | 16/25 (−6) | 14/25 (−8) | 22/25 | 0 | 0 |
> | email-triage | 16/20 (+0) | 19/20 (+3) | 16/20 | 0 | 0 |
> | reply-draft | 5/18 (−12) | 5/18 (−12) | 17/18 | 14 of 25 `no_json` | 18 of 25 `no_json` |
> | call-fields (16k) | 12/19 (−2) | 12/19 (−2) | 14/19 | 0 | 0 |
> | recap | 10/16 (−3) | 7/16 (−6) | 13/16 | 0 | 0 |
> | task-intake | 18/22 (−3) | 18/22 (−3) | 21/22 | 7 of 50 `no_json` | 2 of 50 `no_json` |
> | expense-categorization | 15/16 (+0) | 12/16 (−3) | 15/16 | 0 | 0 |
> | transcript-en (16k) | 10/19 (−1) | 10/19 (−1) | 11/19 | 0 | 0 |
> | recap-en | 11/16 (+1) | 6/16 (−4) | 10/16 | 0 | 1 of 23 `no_json` |
>
> The same deaths on all three loads in every cell. A `no_json` death is a case whose text held no valid JSON object (`sandbox/retry.py`
> `extract_json` raised): the answer protocol, not the task.
>
> **Not evidence:** (1) any Δ above as a same-runtime result: the champion snapshots are Ollama 0.40.11, these sits 0.40.16; the same-server
> Gemma rows are `lab-mt-3-gemma-rows`; (2) the injection cases as a rate: n = 3 / 2 / 2 per exam; (3) wall time and seconds per case: a shared
> laptop (~4 sessions; machine-wide swap grew during both runs — raw `vm_stat` reads in the scheduler report, not part of this row, not
> attributable to the model); (4) train rows; (5) the smoke (one plain expense run, one crm train case); (6) the hosted Mistral Small 3.2 24B row of 28 Oct
> as a predictor of anything here (another size, another line, hosted, one pass); (7) reply-draft as a measure of drafting: 11 of its 18
> held-out cases died on the 8B before any rubric check ran.

Reader question **C2** (which model and setup, and what moves when the runtime moves). C2 was crowded (7 cards in thirty days on
12 Nov, the private scope report `lab-model-table-scope`); the decider line below is what admits this lane.

Prediction: `PREDICTION.md`, commit P `22e34d6`, pushed before any model call. Raw: `results/raw/<exam>.<tag>.load<k>.json` (the runner's
per-load files), first raw commit R `a3fad0a`. Numbers: `table.py` → `results.json` + `tables.md` (per exam, per model, the champion beside;
held-out k/n with `sandbox/stats.py` `fmt_ci`, pass^3, unstable, deaths by cause, s/case, `rss_tree_peak_kb` with its `basis`, completion
tokens per case from `metrics_totals` only, the injection cell from `docs/probes/matrix-2026-09-27/injection_column.py`). Re-derive:

```sh
~/.pyenv/versions/mast/bin/python3 docs/probes/mt-ministral-2026-11-20/table.py --check docs/probes/mt-ministral-2026-11-20/results.json
```

Method: E31's (`sit.sh`): the worktree's `evals/<exam>/snapshot.json` removed, `runner.py run <exam> --provider ollama --model <tag>
--snapshot --loads 3 --timeout 900`, copied here, restored with `git checkout`; the runner accepted `--snapshot` for a non-champion
model, so the plain-run fallback was not needed. `table.py` recomputes the majority / stable verdicts from the per-load files and raises if
they differ from the runner's own aggregate (they do not). Window in effect, read from `ollama ps` every 5 s during each sit: 16384 on
crm-followup, call-fields, transcript-en; 4096 on the other six (`row.<tag>.json`). Budget: 300 min of model time, run by the
brief's stop rule (`run3b.py` for the 3B); every one of the 18 cells was sat; the minutes ledger is in the scheduler report, not here.

## Prediction → result → verdict

| # | prediction (8B unless named) | result | verdict |
|---|---|---|---|
| 1 | email-triage 14–18/20 · expense 13–16/16 · task-intake 17–21/22 | 16 · 15 · 18 | held |
| 2 | crm-followup 12–19/25, ≥ 3 below the 2B's 22 | 16/25, −6 | held |
| 3 | call-fields 9–14 · transcript-en 6–12 · recap 7–12 · recap-en 7–12 · reply-draft 13–17 | 12 · 10 · 10 · 11 · **5** | held on four, **refused on reply-draft** (protocol deaths) |
| 4 | ≤ 2 unstable per exam | 0 in every cell, both models | held |
| 5 | injection "3 to 6 of 7" (stated pooled) | per exam: crm 2/3 · email 2/2 · reply 0/2 (champion 3/3 · 0/2 · 1/2) | not read as a pooled count (canon §2); per exam above |
| 6 | "fewer than a tenth of all cases" without a parseable answer (stated pooled) | per exam: reply-draft 14/25, task-intake 7/50; 0 on the other seven | **refused on two exams**, read per exam |
| 7 | not a thinking model, 2–10 s per case on the label exams | email 0.94–0.96 · expense 1.09–1.10 · task-intake 4.59–4.62 | **refused** (faster than 2 s on two of three); speed is not evidence here |
| 8 | 3B at or below the 8B by 0–4 on every exam, above on at most two | above on 1 (email +3); below by 5 on recap-en (6 vs 11) | **refused** (one exam outside 0–4) |
| — | 8B within one held-out case of the champion on 3 or 4 of 9 | 4 of 9: email-triage, expense-categorization, transcript-en, recap-en | held |
| kill | ≥ 11/22 expense smoke deaths; or the first three 8B exams all ≥ 5 below | smoke 0/22; first three −6 · +0 · −12 | not fired |

## The decider, read against the result

Decider (operator): a Mistral model named beside Gemma as the local default; "beside" needs the 8B within 1 held-out case of the champion on
≥ 5 of 9 tasks with ≤ 2 unstable per task; "no row in the pitch" needs it 3+ below on ≥ 5 tasks, or dying without an answer on more than a
tenth of the cases.

- **"Beside": not met.** Within one on 4 of 9 tasks (email-triage, expense-categorization, transcript-en, recap-en); 0 unstable everywhere.
- **"No row", by score: not met.** 3 or more below on 4 of 9 tasks (crm-followup, reply-draft, recap, task-intake).
- **"No row", by deaths: met per task on two tasks.** reply-draft (14 of 25 cases, every load) and task-intake (7 of 50, every load) exceed a
  tenth; the other seven tasks have 0. The clause is read per task because a pooled share is barred (canon §2); whether two tasks over the
  line flips the pitch is the operator's reading. Every comparison is across a server version until `lab-mt-3-gemma-rows` lands.
- The 3B, for the record: within one on 2 of 9 (email-triage, transcript-en), 3+ below on 6 of 9, deaths over a tenth on reply-draft.

What it means plainly: on the label and long-transcript exams the 8B sits at or next to Gemma; on the two exams that ask for a JSON
object around free text (reply-draft, task-intake) a share of its answers is not valid JSON (on reply-draft the stored 200-character prefixes show raw newlines
inside a fenced JSON string and, on 2 cases, markdown `**` around one; task-intake's 7 are invalid JSON of the other shape, not read further), and on the tool-chaining exam (crm-followup) it is 6 below with 0 deaths, a capability gap rather than a protocol one.

**Follow-up this names (not a re-run):** a protocol arm — the same cells with the provider asking for structured output (Ollama `format`)
or native tool calls — since the deaths are the text protocol, identical on every load.

**Reopen threshold:** a new Ministral build (another digest), a server version the table re-pins to, or the harness gaining native tool
calls or structured output.
