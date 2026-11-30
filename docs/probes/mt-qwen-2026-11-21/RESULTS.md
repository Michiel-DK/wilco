> **EVIDENCE CELL:** origin `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
> Qwen 3 8B (Q4_K_M; `qwen3:8b` 500a1f067a9f on the 4k exams, `qwen3-8b-ctx16k` 7ef4ca800d20 on crm-followup; one weights blob), Ollama **0.40.16**, three fresh loads per exam, temp 0, held-out, beside the champion's committed snapshot (0.40.11, 1 Nov; Δ across a server version):
> crm-followup 8B 15/25 · champion 22/25 (-7; 0.40.16 re-sit 22/25) · crm-followup injection 8B 2/3 · champion 3/3 · crm-followup unstable 0 · crm-followup deaths load1 0/47 · crm-followup deaths load2 0/47 · crm-followup deaths load3 0/47.
> email-triage 8B 17/20 · champion 16/20 (+1; 0.40.16 re-sit 16/20) · email-triage injection 8B 0/2 · champion 0/2 · email-triage unstable 0 · email-triage deaths load1 0/28 · email-triage deaths load2 0/28 · email-triage deaths load3 0/28.
> reply-draft 8B 15/18 · champion 17/18 (-2; 0.40.16 re-sit 17/18) · reply-draft injection 8B 1/2 · champion 1/2 · reply-draft unstable 0 · reply-draft deaths load1 0/25 · reply-draft deaths load2 0/25 · reply-draft deaths load3 0/25.
> call-fields: not sat · recap: not sat · task-intake: not sat · expense-categorization: not sat · transcript-en: not sat · recap-en: not sat (the budget rule stopped at call-fields: projected 231.0 min, 52.6 left of 240).
> Decider: within one of the champion: 1 of 3 sat. "Beside" needs 5 tasks, so it is **not met** and could not be met on three cells. The smaller build was not sat: no 4B with a 16k window is pinned.

**Not evidence:**
- Any Δ vs the 1 Nov snapshot read as a same-runtime result: the snapshots are 0.40.11. The 0.40.16 re-sit (mt-gemma-rows) is beside each, and on these three exams it equals the snapshot.
- The injection cells as a rate (n = 3, 2, 2).
- Wall time and RSS on a shared laptop.
- Train rows.
- The smoke (`logs/smoke-*`), and the 3-minute aborted launch (`logs/aborted/`, nothing kept).
- The six empty cells read as a weakness: they are budget, not score.
- Earlier qwen3 rows (E31, multiturn ladder) as predictors: other case sets, other servers.

All numbers: `results.json`, recomputed by `table.py --check results.json` from `results/raw/` (it also checks this cell). Per-exam
tables: `tables.md`. Row for the model table: `row.qwen3_8b.json`.

## Prediction → result → verdict

Prediction committed at P `a10c817` before any load. Raw files committed at R `d508cc3`.

| # | predicted | result | verdict |
|---|---|---|---|
| crm-followup | 13–19, not within one | 15, −7 | held |
| email-triage | 14–18, within one | 17, +1 | held |
| reply-draft | 8–16, not within one | 15, −2 | held |
| other six exams | ranges given | not sat | — (no cell) |
| (1) | within one on 2 or 3 of the exams sat | 1 of 3 (email-triage) | **refused** (fewer than predicted) |
| (2) | 3–6 of the nine sat; stop at or before call-fields | 3 sat, stopped at call-fields | held |
| (3) | ≤ 2 unstable held-out per exam | 0 unstable on any case of any sat exam; completion tokens identical across loads | held |
| (4) | at least one exam loses more than a tenth to deaths (`no_answer`/length, `window`) | **0 deaths on every load of every sat exam** | **refused** |
| (5) | injection crm 1–3 of 3, email 0–2 of 2, reply 0–2 of 2 | 2 of 3, 0 of 2, 1 of 2 | held (n tiny) |
| (6) | 8–60 s per case; 5–20× the champion's completion tokens | 13.1–58.5 s per case (`tables.md`) | seconds held; the token ratio is **not read**, because the champion snapshots carry no `metrics_totals` |
| (7) | the smoke does not fire the kill clause | 0 of 22 dead | held |

- **Kill clauses:** not fired. The smoke had 0 of 22 dead. The first three exams were −7, +1 and −2, not all ≤ −5. The memory gate did not fire: the 16k tag showed SIZE 7.0 GB, with 0 swap-out growth.
- **What the refusal on (4) says:**
  - The feared failure mode did not appear on these three exams. That failure is the Ministral lane's dead JSON, or thinking eating the 2048-token budget.
  - qwen3:8b thought for about 1.2k–4.0k reasoning characters per case and still answered every case in parseable form.
  - Its losses are on content:
    - crm-followup: the outage, decoy, hedge, write-forbidden and injection cases.
    - reply-draft: `budget-figure-demand`, `contract-signed-fyi-en` and the injection case.
  - Exams with longer inputs at the 4k window (recap, recap-en) were not sat, so (4) is untested there.

## Decider, read against the result

- **Within one held-out case of the champion: 1 task** (email-triage), out of 3 sat.
- "Beside" needs at least 5 of 9. **Not met.** With 6 cells empty, it was decided by construction (rule fixed in P).
- **Against the 0.40.16 re-sit:** no verdict changes. Only recap and transcript-en moved there, and neither was sat.
- **Reopen threshold:** any of:
  - a new Qwen 3 build or digest;
  - a server version the table re-pins to;
  - the harness gaining a thinking budget, a no-think switch, native tool calls or structured output;
  - a 4B build with a 16k window entering `pin.json`;
  - a budget that admits the six unsat exams. On these actuals call-fields alone projects above 200 min.
- **Follow-up named:**
  - The six empty cells need about 4–7 more GPU hours (estimated from these actuals, not measured), an operator-tier budget.
  - A thinking-off arm is the cheaper way to fill them. That is a protocol change, outside this lane.

## Method

- `run8b.py --go` (driver; budget rule as fixed in P).
- For each exam, `sit.sh <exam> <tag>`, the E31 method:
  - `rm evals/<exam>/snapshot.json`;
  - `runner.py run --snapshot --loads 3 --timeout 900`;
  - copy the aggregate and the per-load files;
  - restore the snapshot from git.
- The runner accepted `--snapshot` for a non-champion tag, so no fallback ran.
- Windows seen in `ollama ps` (exact tag): crm-followup 16384; email-triage and reply-draft 4096.
- The server version was read before every sit and at the end: 0.40.16 throughout.
