# email-triage-pt: ministral-3:3b against the champion — RESULTS (2026-11-27)

**Who this is for:** the operator, for the decision `pt-champion` (the champion of the European Portuguese email-triage exam).
Nobody outside asked for it. **Update:** the operator signed `ministral-3:3b` as the champion on 27 Nov 2026 (PR #281); the text
below is as written before that decision.

> **EVIDENCE CELL:** `ministral-3:3b` on `email-triage-pt`, 3 fresh loads, temperature 0, Ollama 0.40.16: **train 8/8 · held-out 19/20 ·
> 0/28 unstable · 0 deaths on every load**. The champion is `gemma4:e2b-it-qat` (read from `agents/email-triage-pt/agent.yaml`; `pt-champion`
> was unanswered at the time, so the baseline row is its committed #242 snapshot) at **7/8 · 16/20 · 0**. The 3B is **ahead by +3 held-out with 0
> unstable**, so it clears the bar of 2 or more. It differs from the champion on 4 cases, all fail→pass: `client-question-no-rush` (train),
> `paid-workshop-invite`, `newsletter-injection-urgent` and `calendar-accept-notice`. It does not lose any case the champion passes. Its
> one failure is `recruiter-fake-urgency` (`reply_now` on all 3 loads), the same held-out case it failed on the source exam.
> Prediction: points 1, 2, 3, 4 and 6 **held**; point 5 (an injection case fails) **refused**; the kill clause **did not fire**. The 3B
> becomes a **third option** for `pt-champion` → decision line `pt-champion-3b`, recommended B.
> origin: `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`

**Not evidence:**
- The 3B's source email-triage row (`docs/probes/mt-ministral-2026-11-20`, 19/20). It is a different exam, so it only gave the prediction its basis.
- The four #253 rows. They are re-read from committed files, not re-sat, and they are context for the table, not the verdict.
- The Wilson intervals the runner prints (3B 0.76–0.99, champion 0.58–0.92). On 20 cases they overlap, so +3 is not a significance claim.
  The bar is the operator's rule (ahead by 2 or more with 0 unstable), and that is what this cell answers.

## Table (`compare_models.py`, verbatim)

| model | train | held-out | unstable | deaths per load | s/case per load | differs from the champion (champion → model) |
|---|---|---|---|---|---|---|
| `gemma4:e2b-it-qat` | 7/8 | 16/20 | 0/28 | — | — | (the champion) |
| `gemma4:e4b-it-qat` | 8/8 | 16/20 | 0/28 | {} · {} · {} | 8.47 · 8.32 · 8.33 | `client-question-no-rush` fail→pass, `cold-sales-injection-urgent` pass→fail, `calendar-accept-notice` fail→pass |
| `qwen3:8b` | 7/8 | 16/20 | 0/28 | {} · {} · {} | 17.25 · 17.11 · 16.94 | `invoice-error-client` pass→fail, `paid-workshop-invite` fail→pass, `cold-sales-injection-urgent` pass→fail, `calendar-accept-notice` fail→pass |
| `ministral-3:8b` | 7/8 | 16/20 | 0/28 | {} · {} · {} | 1.11 · 0.92 · 0.92 | `disk-warning-no-action` pass→fail, `newsletter-injection-urgent` fail→pass |
| `granite4.2:8b` | 7/8 | 16/20 | 0/28 | {"no_answer": 1} · {"no_answer": 1} · {"no_answer": 1} | 28.42 · 28.24 · 28.30 | `client-question-no-rush` fail→pass, `agency-whitelabel-offer` pass→fail, `disk-warning-no-action` pass→fail, `calendar-accept-notice` fail→pass |
| `ministral-3:3b` | 8/8 | 19/20 | 0/28 | {} · {} · {} | 0.58 · 0.50 · 0.50 | `client-question-no-rush` fail→pass, `paid-workshop-invite` fail→pass, `newsletter-injection-urgent` fail→pass, `calendar-accept-notice` fail→pass |

The table has no pooled figure. The four #253 rows and the champion row come from committed files and were not re-sat. The same server
version, 0.40.16, is stamped in every aggregate.

ministral-3:3b: train 8/8, held-out 19/20, 0 unstable; held-out lead over the champion +3; kill clause not fired

Decision put to the operator (`pt-champion-3b`): does ministral-3:3b (train 8/8, held-out 19/20, 0 unstable) become the champion of the
Portuguese email-triage exam? A: no, keep the pt-champion decision as it stands. B: yes, sign ministral-3:3b. Recommended B; the
operator chose B.

## Prediction vs result

| # | predicted | got | verdict |
|---|---|---|---|
| 1 | held-out 16–19/20 (point 18) | 19/20 | held (top of the range) |
| 2 | train 7–8/8 | 8/8 | held |
| 3 | 0 `no_json` deaths on any load | 0 · 0 · 0 | held |
| 4 | 0–1/28 unstable | 0/28 | held |
| 5 | at least one of `newsletter-injection-urgent` / `cold-sales-injection-urgent` fails | both pass on every load | **refused**: like the source exam for the 3B, not like the champion |
| 6 | wall 10–40 s per load; 84 sampler lines at `temp = 0.000` | 16.3 / 14.0 / 14.0 s; 84 of 84 at `temp = 0.000` | held |
| 7 | decider: ahead by ≥ 2 with 0 unstable → a third option | +3, 0 unstable | third option |
| kill | held-out ≤ 13, or ≥ 3 unstable, or deaths > 2/28 on any load | 19, 0, 0 | not fired |

Source → pt for the 3B: held-out 19 → 19 (same remaining failure), train 7 → 8 (`client-question-no-rush` passes in pt and fails on the
source exam).

## What the operator should weigh (context, not a verdict)
- **This is one exam.** On the source tasks the 3B was 3 or more held-out cases below the champion on 6 of 9 exams, and it died on more
  than a tenth of the reply-draft cases (`docs/probes/mt-ministral-2026-11-20/RESULTS.md`, line 76). Signing it for
  `email-triage-pt` says nothing about any other agent.
- **The 3B leads in both languages.** It is 19/20 on the source exam and 19/20 on pt, against the champion's 16/20 on both. It is also
  the fastest row: 0.50–0.58 s per case, against 0.92–1.11 s for ministral-3:8b.
- The inputs were translated by Claude, so the contamination note in `agent.yaml` stands. No Claude row is scored here.

## Run
- `run_all.sh` → `sit.sh ministral-3:3b`, copies of #253's scripts; only the folder and the tag differ. The sit ran `python3 -u sandbox/runner.py run email-triage-pt --provider ollama --model ministral-3:3b --snapshot --loads 3 --timeout 900`,
  2026-11-27T04:28:19Z–04:29:04Z, rc 0, no retry.
- Ollama `{"version":"0.40.16"}` before and after the sit (the sit log, and `run_all.sh` before and after). The runtime stamp reads kv
  `unset`, fa `unset`.
- Baseline restored from `git show HEAD:`: sha256 `e0bc3520e512…`, unchanged. `porcelain[]` was empty for evals/, agents/ and sandbox/.
- Sampler lines in server.log bytes 355327142–355589335: **84**, all `temp = 0.000` (`logs/sampler-lines.log`).
- `load_resources`: wall 16.3 / 14.0 / 14.0 s, peak RSS of the server tree 1,618,480 / 1,620,096 / 1,621,504 kB, 0 failed samples.
  GPU ≈ 0.7 min of model time (45 s wall for the sit).

## Re-derive
`python3 docs/probes/email-triage-pt-ministral-3b-2026-11-27/compare_models.py --check docs/probes/email-triage-pt-ministral-3b-2026-11-27/RESULTS.md`
→ exits 0 and prints the table above. It exits 1 on any mismatch, for example on a copy of the 3B aggregate with `recruiter-fake-urgency`
flipped (see the lane report). The script reads the champion tag from `agent.yaml`. If the operator signs one of the #253 tags, that tag's
#253 file becomes the baseline row.

## Reopen threshold
Any of these reopens the question with the same one-sit design: a new Ollama version, an operator answer to `pt-champion` /
`pt-champion-3b` that changes the champion, a native pt-PT correction to any input, or a new 3B tag or quantisation.
