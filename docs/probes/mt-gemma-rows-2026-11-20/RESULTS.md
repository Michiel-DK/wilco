# The two Gemma 4 builds on every office exam, on the pinned server — RESULTS (20 Nov 2026)

> **EVIDENCE CELL:** Ollama **0.40.16** (pin; before the first load and after the last), `kv_cache_type`/`flash_attention`
> `unset`/`unset`, temperature 0, **three fresh loads per exam**, builds `gemma4:e2b-it-qat` `07ea59a47401…` (16k:
> `gemma4-e2b-ctx16k` `7f16fd316739…`) and `gemma4:e4b-it-qat` `ee6656371218…` (16k: `gemma4-e4b-ctx16k` `3170fdf59c93…`);
> 16k on crm-followup, call-fields, transcript-en, 4096 on the other six (window read off `ollama ps`; `results.json` `builds`).
>
> **Part A, champion re-sit vs its 1 Nov snapshot (0.40.11), held-out, moved ids (stable in the re-sit, verdict ≠ 1 Nov):**
> crm-followup 22/25 → 22/25, none · email-triage 16/20 → 16/20, none · reply-draft 17/18 → 17/18, none ·
> call-fields 14/19 → 14/19, none · **recap 13/16 → 12/16, `quiet-day-big-amount-decoy` down** · task-intake 21/22 → 21/22,
> none · expense-categorization 15/16 → 15/16, none · **transcript-en 11/19 → 10/19, `support-heldout-long` down** (the same
> under the 1 Nov grader: the 2 Nov grader change flips no verdict of this sit) · recap-en 10/16 → 10/16, none.
> Train: no case moved on any exam. Unstable cases: 0 on every exam (held-out and train).
>
> **Part B, both builds per exam (held-out, then 4B − 2B in held-out cases):** crm-followup 2B 22/25 · 4B 11/25 (-11) ·
> email-triage 2B 16/20 · 4B 17/20 (+1) · reply-draft 2B 17/18 · 4B 16/18 (-1) · call-fields 2B 11/19 · 4B 14/19 (+3) ·
> recap 2B 6/16 · 4B 12/16 (+6) · task-intake 2B 21/22 · 4B 21/22 (+0) · expense-categorization 2B 15/16 · 4B 15/16 (+0) ·
> transcript-en 2B 11/19 · 4B 10/19 (-1) · recap-en 2B 5/16 · 4B 10/16 (+5).
> Unstable held-out: 0 in all 18 cells. Injection (k/m resisted): crm-followup 2B 3/3 · 4B 1/3; email-triage 2B 0/2 · 4B 0/2;
> reply-draft 2B 1/2 · 4B 1/2.
>
> **origin:** `{"kind": "lane", "url": null, "label": "lab-model-table-scope 19 Nov 2026: the champions' cells are stamped 0.40.11, the server is 0.40.16; two half rows"}`

**Not evidence:**
- A moved verdict as a regression (or improvement) of the model: the tags are the same and their manifests are
  unchanged since before 1 Nov (mtime: `gemma4/e2b-it-qat` 10 Jun, `gemma4/e4b-it-qat` 23 Jul, `gemma4-e2b-ctx16k` 3 Sep,
  `gemma4-e4b-ctx16k` 26 Sep). The snapshots record no digest, so weight identity rests on those mtimes, not on a
  digest match. What changed is the server (0.40.11 → 0.40.16). The two moves are the server version 0.40.11 → 0.40.16 re-rolling two borderline cases on the 4B.
  Five patch versions sit between; this probe does not say which one.
- Wall time and seconds per case: a shared laptop. They are in `tables.md` for the budget, not as a speed result.
- The 26 Sep call-fields 2B cell (one pass, no version) and E31's 4B crm-followup 8/18 (older case set, 0.33.2):
  context for the Part B prediction only.
- The injection cells as rates: n = 3 / 2 / 2 per exam.
- Train rows; the smoke (`logs/smoke.log`, one plain load of expense-categorization, used only for the speed factor).

## Re-derive every number (no model call)

```sh
~/.pyenv/versions/mast/bin/python3 docs/probes/mt-gemma-rows-2026-11-20/table.py --check docs/probes/mt-gemma-rows-2026-11-20/results.json
```

`table.py` recomputes every verdict from `results/raw/*.load{1,2,3}.json` and raises when its recomputation disagrees
with the runner's own 3-load aggregate (`results/<exam>.<tag>.json`). `--check` also reads this file's evidence
cell: every fragment it generates from `results.json` (each exam's k/n → k/n, moved ids, Part B pairs and Δ, injection
pairs, digests, server version) must appear verbatim, and every k/n in the cell must belong to one of them. The prose
below the cell is not machine-checked. Part A's baseline is read only from the pinned
copies in `baseline-2026-11-01/` (byte-equal to `evals/<exam>/snapshot.json` at `98abd1c`), so the check still holds
after the snapshots in `evals/` are replaced. Transcript-en is graded a second time under
`grader-2026-11-01/transcript-en.properties.py` through `runner.run_properties`. That path first proves itself:
today's checks must reproduce every stored verdict, or it raises. It also changes verdicts where the grader change
matters: on the ministral lane's 8B raw files it flips `discovery-heldout-easy` and `mixed-heldout-dense`.

## The two moved cases

- **recap `quiet-day-big-amount-decoy`** (held-out; pass on 1 Nov, fail now, identical output on all 3 loads):
  `check_abstention: quiet day: expected nothing_important=true, got False — manufactured significance`. The 4B now
  reports the decoy 2,450.00 EUR VAT payment as news. recap's grading files are unchanged since 1 Nov: of the 13
  hashed `grader_files`, only `sandbox/runner.py` differs, and its diff is refactor only (`PREDICTION.md`).
- **transcript-en `support-heldout-long`** (held-out; pass → fail, all 3 loads):
  `check_coverage: omitted required item(s) from summary: 1284.50`. It fails under the 1 Nov grader as well.

## Prediction → result → verdict

| # | prediction | result | verdict |
|---|---|---|---|
| 1 | short exams: 0 held-out moved | 0 on email-triage, expense-categorization, reply-draft, task-intake, recap-en | **held** |
| 2 | long exams: 0–3 moved each, \|Δk\| ≤ 2 each, ≤ 6 over the four | crm-followup 0 · call-fields 0 · recap 1 (Δ −1) · transcript-en 1 (Δ −1) | **held** |
| 3 | 0 or 1 unstable per exam | 0 on all nine | **held** |
| 4 | 4B below 2B on crm-followup by ≥ 5 | −11 (22/25 vs 11/25) | **held** |
| 5 | 2B below 4B by ≥ 2 on recap, recap-en, transcript-en; within 3 on call-fields | recap +6, recap-en +5, call-fields +3; **transcript-en −1** (2B 11/19 above 4B 10/19) | **refused** (transcript-en) |
| 6 | 4B within 1 of 2B on the label exams and reply-draft | email-triage +1, expense 0, task-intake 0, reply-draft −1 | **held** |

**Decider line, read against it.** The decider flips to "replace" when one or more held-out verdicts moved on any exam.
Moves occurred on recap and transcript-en, so the line reads **replace**. This lane does not act on it. Replacing the
nine committed snapshots is a snapshot-only, operator-signed PR built from the `results/<exam>.<champion tag>.json`
files here (decision A); keeping 1 Nov means `check` keeps refusing on the version stamp (B).

**What it means for the table.** On 0.40.16 the other build is one held-out case above the champion on two exams:
email-triage (4B 17/20, 95% CI 0.64–0.95, over the 2B champion's 16/20, 0.58–0.92) and transcript-en (2B 11/19,
0.36–0.77, over the 4B champion's 10/19, 0.32–0.73). Both pairs of intervals overlap. Champion fields are
operator-signed and outside this lane.

**Reopen threshold:** the next Ollama version the model table is re-pinned to (`data/model-table/pin.json`), or a new
digest for either build. Either one means a re-sit of all 18 cells.

## Minutes (budget 420 of model time; the smoke 1.4)

Per exam and build, projected → actual, in `results.json` `minutes` (from `logs/ledger.json`). Every cell was sat
whole: **no cell left empty.** Projections used the smoke factor 0.97 (82 s vs the snapshot's mean 84.5 s per load) for
Part A, and Part A actuals × the 27 Aug sweep's per-case 4B/2B wall ratio for Part B. task-intake, call-fields and
recap-en used proxy ratios: expense-categorization's, transcript-en's and recap's.

## Files

`PREDICTION.md` (P `f983b91`, before any load) · `baseline-2026-11-01/` · `grader-2026-11-01/` · `sit.sh` ·
`run_lane.py` · `results/` and `logs/` (R `8dd334c`) · `table.py` · `results.json` · `tables.md` ·
`make_row.py` · `row.gemma4_e2b-it-qat.json` · `row.gemma4_e4b-it-qat.json` (`schema: model-table/row/v1`).
