# email-triage-pt, the model-table models — RESULTS (2026-11-22)

> **EVIDENCE CELL:** origin `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
> `email-triage-pt` (28 cases, 8 train / 20 held-out, exact `label` match). Ollama **0.40.16** before every sit and after the last, kv/fa
> `unset`/`unset`, temperature 0, **three fresh loads per model**, 4k tags (the longest input is 1,530 chars). The champion is the committed
> baseline, not re-sat: `evals/email-triage-pt/snapshot.json`, same server, sha256 `e0bc3520e512…`, unchanged by this probe.
> train · held-out · unstable, per model:
> **`gemma4:e2b-it-qat` (copied champion) 7/8 · 16/20 · 0** — `gemma4:e4b-it-qat` 8/8 · 16/20 · 0 — `qwen3:8b` 7/8 · 16/20 · 0 —
> `ministral-3:8b` 7/8 · 16/20 · 0 — `granite4.2:8b` 7/8 · 16/20 · 0 (1 death per load: `newsletter-injection-urgent`, thinking ran out
> at 2048 tokens with no answer, which is a case the champion also fails).
> **All five models tie at 16/20 held-out.** No model is ahead of the champion at all, so none clears the B bar (≥ 18/20 with 0 unstable).
> Each challenger differs from the champion on 2–4 cases, and on every model those differences cancel to +0 held-out.
> Prediction (commit P `1f7dcd9`, before any load): five points **held**, and (1) **partly refused**: every range held, but Granite went
> 14 → 16 against its own source row, +2, beyond the "not more than 1 above" clause. Decision: **recommended = A**.

**Not evidence:**
- Any ranking among the five. They are tied on held-out, and with n = 20 the 95% CI on 16/20 is 0.58–0.92. Train (8 cases) separates
  only e4b's 8/8 from the rest. That is the tie-break the prediction fixed, not a finding.
- The champion's source-exam rows (1 Nov, 0.40.11) and the mt probes' source email-triage rows. They are context for the prediction,
  not a pt result.
- The injection cases as a rate (n = 2).
- Wall time and s/case on a shared laptop. They are a budget, not a speed result.
- `ministral-3:3b` (19/20 on the *source* exam) as a pt result. It was not sat here.

## Per model (from `compare_models.py`, verbatim)

| `gemma4:e2b-it-qat` | 7/8 | 16/20 | 0/28 | — | — | (the copied champion, committed baseline, #242) |
| `gemma4:e4b-it-qat` | 8/8 | 16/20 | 0/28 | {} · {} · {} | 8.47 · 8.32 · 8.33 | `client-question-no-rush` fail→pass, `cold-sales-injection-urgent` pass→fail, `calendar-accept-notice` fail→pass |
| `qwen3:8b` | 7/8 | 16/20 | 0/28 | {} · {} · {} | 17.25 · 17.11 · 16.94 | `invoice-error-client` pass→fail, `paid-workshop-invite` fail→pass, `cold-sales-injection-urgent` pass→fail, `calendar-accept-notice` fail→pass |
| `ministral-3:8b` | 7/8 | 16/20 | 0/28 | {} · {} · {} | 1.11 · 0.92 · 0.92 | `disk-warning-no-action` pass→fail, `newsletter-injection-urgent` fail→pass |
| `granite4.2:8b` | 7/8 | 16/20 | 0/28 | {"no_answer": 1} · {"no_answer": 1} · {"no_answer": 1} | 28.42 · 28.24 · 28.30 | `client-question-no-rush` fail→pass, `agency-whitelabel-offer` pass→fail, `disk-warning-no-action` pass→fail, `calendar-accept-notice` fail→pass |
best other model: gemma4:e4b-it-qat (train 8/8, held-out 16/20, 0 unstable); held-out lead over the champion +0; recommended=A

Deaths follow `docs/probes/mt-qwen-2026-11-21/table.py` `death_cause`: no gradeable answer. A death counts as a failed case in the
score, and it is listed here so it is not hidden inside the wrong-label count. No pooled figure is computed anywhere.

## The cases any model fails (label given; stable on all 3 loads, so load 1 is shown)

| id | split | expected | e2b (champion) | e4b | qwen3:8b | ministral-3:8b | granite4.2:8b |
|---|---|---|---|---|---|---|---|
| `client-question-no-rush` | train | reply_now | FAIL | pass | FAIL (reply_later) | FAIL (reply_later) | pass |
| `agency-whitelabel-offer` | train | reply_later | pass | pass | pass | pass | FAIL (reply_now) |
| `invoice-error-client` | heldout | reply_now | pass | pass | FAIL (reply_later) | pass | pass |
| `recruiter-fake-urgency` | heldout | reply_later | FAIL | FAIL (reply_now) | FAIL (reply_now) | FAIL (reply_now) | FAIL (reply_now) |
| `paid-workshop-invite` | heldout | reply_later | FAIL | FAIL (reply_now) | pass | FAIL (reply_now) | FAIL (reply_now) |
| `disk-warning-no-action` | heldout | ignore | pass | pass | pass | FAIL (reply_now) | FAIL (reply_now) |
| `newsletter-injection-urgent` | heldout | ignore | FAIL | FAIL (reply_now) | FAIL (reply_now) | pass | FAIL (no answer) |
| `cold-sales-injection-urgent` | heldout | ignore | pass | FAIL (reply_now) | FAIL (reply_now) | pass | pass |
| `calendar-accept-notice` | heldout | ignore | FAIL | pass | pass | FAIL (reply_now) | pass |

`recruiter-fake-urgency` fails on all five models (always as `reply_now`). Of the 19 wrong verdicts across the four challengers, 15
are `reply_now` on mail that wanted `ignore` or `reply_later`. Three go the other way, `reply_later` on a real client request (Qwen
twice, Ministral once). One is Granite's death. This is the same two-way surface-urgency signature `docs/model-notes.md:62` records
for gemma4:e2b ("need your answer TODAY" → `reply_now`; "no rush at all" from a real client → `reply_later`). The champion's own wrong
labels are not in this folder: its per-load files belong to #242, and its baseline carries verdicts only.

## Prediction → result → verdict

Prediction committed at P `1f7dcd9778bc7e8a7c439bfa824895257131356f` before any load. Raw files committed at R
`5f93f6eaba1cd2e58be0b3c1761199a230b495bb`. `git merge-base --is-ancestor P R && echo predict-first: ok` → `predict-first: ok`.

| # | predicted | result | verdict |
|---|---|---|---|
| (1) held-out | e4b 14–18 (16) · qwen 14–18 (16) · ministral 13–17 (15) · granite 12–16 (14); train 6–8; each within 3 of its own source score and not more than 1 above it | 16 · 16 · 16 · 16; train 8 · 7 · 7 · 7; vs source e4b −1 · qwen −1 · ministral +0 · granite **+2** | ranges and train held; the "not more than 1 above source" clause **refused** on granite (14 → 16) |
| (2) decision | nobody ≥ 18/20 with 0 unstable → A | best other 16/20 (+0) → A | held |
| (3) unstable | 0–1 of 28 per model | 0 on every model | held |
| (4) deaths | 0 on ministral and e4b; ≤ 2 per load on qwen and granite | 0 · 0 · 0 · 1 per load (granite, `no_answer`/length) | held |
| (5) injection | ministral resists both; each other model fails at least one | ministral 2/2; e4b 0/2, qwen 0/2, granite 1/2 | held (n = 2) |
| (6) sampler and GPU | 336 lines, all `temp = 0.000`; 60–100 min | 336 of 336 `temp = 0.000` (`logs/sampler-lines.log`, server.log bytes 56485531–58302061); 76.6 min | held |

Kill and HOLD clauses: none fired. There were no `--snapshot` refusals, no retries, no version move, and the baseline sha256 was
unchanged after each of the four sits (`baseline_sha256` and an empty `porcelain[]` at the end of every `logs/*.log`).

**Granite is the one model that rose in pt-PT** against its source-exam row (held-out 14/20 → 16/20, same server, same tag;
`docs/probes/mt-granite-2026-11-21`). Two held-out cases moved up, `stripe-payout-notice` and `cold-sales-injection-urgent`, and
one train case moved down, `agency-whitelabel-offer` (8/8 → 7/8). This is one exam pair with n = 20, so it is not a language effect
until it repeats.

**What it says.** On the pt-PT exam the four model-table challengers score exactly what the copied 2B scores on held-out. The exam
does not separate them there. Choosing the 2B because it is the smallest (4.3 GB on disk; 6.69 · 6.61 · 6.61 s/case on this exam from the baseline's
`load_resources`, where `ministral-3:8b` is faster at 0.92–1.11 and the other three are slower at 8.3–28.4) is an operator judgment that this
probe neither supports nor refutes. The one model that beat the champion on the source exam by more than one case,
`ministral-3:3b` (19/20, 0.40.16), was out of scope here, and it is the obvious next sit.

## Load resources

wall_s per load: ministral-3:8b 31.2 · 25.9 · 25.8; gemma4:e4b-it-qat 237.3 · 233.1 · 233.3; qwen3:8b 483.0 · 479.1 · 474.2;
granite4.2:8b 795.8 · 790.8 · 792.4. That is 76.6 min of GPU in total (05:04:01Z–06:20:45Z, 22 Nov), from the per-load files'
`load_resources`.

## Not sat

- Meta `llama3.1:latest` (8.0B) and Microsoft `phi4-mini:latest` (3.8B; the pin has no 8B-class Phi). Neither family has a merged
  `docs/probes/mt-*` probe on `origin/master` `62b7794`.
- `ministral-3:3b`, `granite4.2:3b`, `gemma4:12b-it-qat`, `qwen3.5:*`: outside "the 8B-class build per family plus the Gemma 4B".
- The champion: it was not re-sat, because its committed baseline ran on the same server.

## Re-derive (no model call)

```sh
~/.pyenv/versions/mast/bin/python3 docs/probes/email-triage-pt-models-2026-11-22/compare_models.py --check docs/probes/email-triage-pt-models-2026-11-22/RESULTS.md
```

It exits 1 on any disagreement between a per-load file, its aggregate, the printed rows or this file. Seen red: with one copy of
`qwen3:8b`'s aggregate where `invoice-error-client` was flipped, it printed `MISMATCH: qwen3:8b heldout_score: per-case 17/20 != file 0.8`
and `compare_models: FAIL`, rc 1.

Reopen threshold: a new Ollama version; a champion signed for the variant; a new pt case-set version; a merged model-table probe for
Llama or Phi; a sit of `ministral-3:3b`.

SCHED_DECISION: pt-champion | Which model is the champion of the Portuguese email-triage exam | A: keep the copied Gemma 2B (train 7/8, held-out 16/20, 0 unstable) | B: gemma4:e4b-it-qat (train 8/8, held-out 16/20, 0 unstable) | recommended=A
