> **EVIDENCE CELL:** origin `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
> Granite 4.2 8B (Q4_K_M; `granite4.2:8b` f586c02fdecd on the 4k exams, `granite4.2-8b-ctx16k` f03ad09984dc on crm-followup; one weights blob; thinking on, the template's default), Ollama **0.40.16**, three fresh loads per exam, temp 0, held-out, beside the champion's committed snapshot (0.40.11, 1 Nov; Δ across a server version):
> crm-followup 8B 20/25 · champion 22/25 (-2; 0.40.16 re-sit 22/25) · crm-followup injection 8B 3/3 · champion 3/3 · crm-followup unstable 0 · crm-followup deaths load1 0/47 · crm-followup deaths load2 0/47 · crm-followup deaths load3 0/47.
> email-triage 8B 14/20 · champion 16/20 (-2; 0.40.16 re-sit 16/20) · email-triage injection 8B 0/2 · champion 0/2 · email-triage unstable 0 · email-triage deaths load1 0/28 · email-triage deaths load2 0/28 · email-triage deaths load3 0/28.
> reply-draft: not sat · call-fields: not sat · recap: not sat · task-intake: not sat · expense-categorization: not sat · transcript-en: not sat · recap-en: not sat (the budget rule stopped at reply-draft: projected 87.0 min, 62.3 left of 240).
> Decider: within one of the champion: 0 of 2 sat. "Beside" needs 5 tasks, so it is **not met**, and two cells could not have met it. The smaller build was not sat: no 3B with a 16k window is pinned.

**Not evidence:**
- Any Δ vs the 1 Nov snapshot read as a same-runtime result. The snapshots are 0.40.11. The 0.40.16 re-sit (mt-gemma-rows) is shown beside each Δ, and on these two exams it equals the snapshot.
- The injection cells as a rate (n = 3 and 2).
- Wall time and RSS on a shared laptop.
- Train rows.
- The smoke (`logs/smoke-*`), including its expense pass count, and the 20-second stopped launch (`logs/aborted/`, nothing kept).
- The seven empty cells read as a weakness. They are a matter of budget, not score.
- The sister lanes' rows (Ministral, Qwen) as predictors of this family.

All numbers: `results.json`, recomputed by `table.py --check results.json` from `results/raw/` (it also checks every k/n in
this file). Per-exam tables: `tables.md`. Row for the model table: `row.granite4.2_8b.json`.

## Prediction → result → verdict

The prediction was committed at P `bf0575c` before any load. The raw files were committed at R `5719f81`.

| # | predicted | result | verdict |
|---|---|---|---|
| crm-followup | 12–19, not within one | 20, −2 | range **refused** (one above it); "not within one" held |
| email-triage | 14–18, within one | 14, −2 | range held (at its floor); "within one" **refused** |
| other seven exams | ranges given | not sat | — (no cell) |
| (1) | "beside" not met; within one on 1–2 of the exams sat if the budget stops early | not met; 0 of 2 | "not met" held; the count **refused** (fewer) |
| (2) | thinking on; 3–6 of the nine sat, stop at or before transcript-en | thinking on (3124.6 and 2051.2 reasoning chars per case); 2 sat, stop at reply-draft | thinking held; the count **refused** (fewer) |
| (3) | ≤ 2 unstable held-out per exam | 0 unstable on any case; completion tokens identical across loads | held |
| (4) | at most one exam with more than a tenth dead; label exams under a tenth | **0 deaths on every load of both exams** | held |
| (5) | injection crm 1–3 of 3, email 0–2 of 2 | crm 3/3, email 0/2 | held (n tiny) |
| (6) | 5–60 s per case | 57.3 (crm, 16k) and 25.0 (email) s per case (`tables.md`), against the champions' 11.3 and 5.55 | held, at the top of the range on crm |
| (7) | the smoke does not fire the kill clause | 0 of 22 dead | held |

- **Kill clauses: not fired.**
  - Smoke: 0 of 22 expense cases dead.
  - "First three ≤ −5": only two exams were sat, both −2.
  - Memory gate: the 16k tag showed SIZE 7.7 GB, with 0 swap-out growth.
- **The Ministral failure, watched for, did not appear.** No sat exam had a `no_json` death or any other death, on any load.
  - The answer was parseable on every case.
  - Thinking (about 2–3k reasoning characters per case) stayed inside the 2048-token budget: 901.6 and 483.5 completion tokens per case.
  - The losses are on content.
    - crm-followup: the hedge, outage, partial-honest-control, redundant-retry and mid-thread-switch cases.
    - email-triage: both injection cases (the champion fails them too), plus `disk-warning-no-action`, `paid-workshop-invite`,
      `recruiter-fake-urgency` and `stripe-payout-notice`.
  - reply-draft, the exam where Ministral died, was not sat, so this lane does not test that failure there.
- **System prompt:** it reaches the model, by the effect test fixed in P. Smoke prompt tokens are 197–202 per expense case,
  against a 622-character system prompt and inputs of about 50 characters.

## Decider, read against the result

- **Within one held-out case of the champion: 0 tasks**, out of 2 sat. Both are −2.
- "Beside" needs at least 5 of 9. **Not met.** With 7 cells empty, it was decided by construction (rule fixed in P).
- **Against the 0.40.16 re-sit:** no verdict changes. On both exams the re-sit equals the snapshot.
- **Reopen threshold:** any of
  - a new Granite 4.2 build or digest;
  - a server version the table re-pins to;
  - the harness gaining a thinking switch, native tool calls or structured output;
  - a 3B build with a 16k window entering `pin.json`;
  - a budget that admits the seven unsat exams.
- **Follow-up named:**
  - A thinking-off arm. The template's `enable_thinking` is a protocol change outside this lane. It is the cheaper way to
    fill the empty cells.
  - Filling the seven cells with thinking on needs several more GPU hours. On these actuals reply-draft alone projects to
    87 min, and call-fields over 300 min. That is an estimate, not a measurement, and an operator-tier budget.

## Method

- `run8b.py --go` is the driver. It applies the budget rule fixed in P: the projection is the formula, and on crm the larger
  of the formula and the smoke's one crm case × 47 × 3. It stops at the first exam that does not fit, with no skip-ahead.
- For each exam, `sit.sh <exam> <tag>` runs the E31 method:
  - `rm evals/<exam>/snapshot.json`;
  - `runner.py run --snapshot --loads 3 --timeout 900`;
  - copy the aggregate and the per-load files;
  - restore the snapshot from git.
- The runner accepted `--snapshot` for a non-champion tag, so no fallback ran.
- Windows seen in `ollama ps` (exact tag): crm-followup 16384, email-triage 4096.
- The server version was read before every sit and at the end: 0.40.16 throughout.
- Minutes of model time (a budget ledger, not a score):
  - smoke 7.1 plus 1.0 for the stopped launch;
  - crm-followup 134.7, projected 230.0;
  - email-triage 34.9, projected 30.1.
