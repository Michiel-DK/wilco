# email-triage-pt, the model-table models — PREDICTION (written 2026-11-22, before any model call)

**Origin:** `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
Reader question C2. Decider: the operator picks which local model is the champion of the European Portuguese email-triage exam. Today's
baseline was copied from the original exam, not chosen.

**Question.** On `email-triage-pt`, which of the model-table models scores best? Does any of them beat the copied champion
`gemma4:e2b-it-qat` (7/8 train, 16/20 held-out, 0 unstable; `evals/email-triage-pt/snapshot.json`, PR #242)?

**What runs.** `sit.sh email-triage-pt <tag>` once per tag, in this order:
`ministral-3:8b`, `gemma4:e4b-it-qat`, `qwen3:8b`, `granite4.2:8b` (cheapest first, by the s/case in the mt tables). Each sit is
`python3 -u sandbox/runner.py run email-triage-pt --provider ollama --model <tag> --snapshot --loads 3 --timeout 900`, the runner's
own rule-A protocol (3 fresh loads, temperature 0 from `agents/email-triage-pt/agent.yaml`, majority verdict and `stable` per case,
`runtime` stamped). The grader is an exact match on `label`. `sit.sh` copies the runner's output into `results/` here and restores the
committed `evals/email-triage-pt/snapshot.json` with `git checkout --`. It checks that the file's sha256 is unchanged after every sit
and halts if it is not. Nothing in `evals/`, `agents/` or any champion field changes. The champion is **not** re-sat: its committed
pt snapshot already ran on this server (0.40.16, kv/fa `unset`/`unset`). So every per-case difference here is a same-runtime
comparison.

**Which models, and why (derived this session, not recalled).**
- Merged model-table probes on `origin/master` `62b7794`: `docs/probes/mt-gemma-rows-2026-11-20`, `mt-granite-2026-11-21`,
  `mt-ministral-2026-11-20`, `mt-qwen-2026-11-21`. Families: Google Gemma, IBM Granite, Mistral Ministral, Alibaba Qwen.
- 8B-class build per family, the 4k tag each mt row used on email-triage: `granite4.2:8b` (f586c02fdecd), `ministral-3:8b`
  (1922accd5827), `qwen3:8b` (500a1f067a9f). For Gemma, "the 8B-class build" and "the 4B build the Gemma rows used" are the same tag:
  `gemma4:e4b-it-qat` (ee6656371218, 7.5B parameters with the embeddings, E4B). So Gemma contributes one sit. All four digests equal
  `$SCHED_ROOT/data/model-table/pin.json` and `ollama list` (checked this session).
- **Not sat because no model-table probe is merged for the family:** Meta (`llama3.1:latest`, 8.0B, pin status first-pass) and
  Microsoft (`phi4-mini:latest`, 3.8B: the pin holds no 8B-class Phi build at all). Neither has an `mt-*` folder or branch on origin.
- **Out of scope by the brief, named on purpose:** `ministral-3:3b`. It scored **19/20** held-out on the *source* email-triage exam
  (mt-ministral, 0.40.16, 0 unstable). That is the only source row that clears the B bar below. This lane does not sit it, because
  the brief says the 8B-class builds plus the Gemma 4B and "no other changes". If it stays unsat, the A recommendation is less settled
  than it reads.

**Window.** The longest pt input is 1,530 characters (JSON-encoded) and the system prompt is 587 bytes, far below the 4,096-token
default (gotcha 16). The 4k tags are the right ones, the same as on the source exam.

**Pre-run facts (checked this session).**
- Champion pt snapshot: train 7/8, held-out 16/20, 28/28 stable. It fails `client-question-no-rush` (train), plus
  `recruiter-fake-urgency`, `paid-workshop-invite`, `newsletter-injection-urgent` and `calendar-accept-notice` (held-out). Ollama
  0.40.16. sha256 `e0bc3520e512…` before this lane.
- The same four tags on the *source* email-triage exam (mt probes, 0.40.16, 3 loads, 0 unstable each), train / held-out:
  e4b 7/8 · 17/20 · granite 8/8 · 14/20 · ministral 8B 8/8 · 16/20 · qwen 8B 7/8 · 17/20.
  Source s/case: granite 25.0, qwen 13.2, ministral 8B 0.95. The Gemma table does not carry it for the 4B.
- Ollama 0.40.16 and kv/fa `unset`/`unset` (read from the listening process's environment). `ollama ps` was empty.
  `./scripts/test.sh` passed: 125/125 files, rc 0.

**Prediction.**
1. Held-out on pt, per model (range, point): e4b **14–18 (16)** · qwen3:8b **14–18 (16)** · ministral-3:8b **13–17 (15)** ·
   granite4.2:8b **12–16 (14)**. Train: each **6–8 of 8**. The reasoning: each model lands within 3 of its own source score, and none
   lands more than 1 above it.
2. **Decision: no model reaches ≥ 18/20 held-out with 0 unstable, so the recommendation is A** (keep the copied Gemma 2B).
   Confidence ≈ 70%. The likeliest B is e4b or qwen at 17 or 18.
3. Stability: **0–1 unstable of 28** per model.
4. Deaths (`no_json`, length or empty answer): **0** on ministral and e4b. **≤ 2 per load** on qwen and granite (thinking on, 2048
   max_tokens; pt reasoning may run longer). A death is reported as a death. It is not hidden inside the wrong-label count.
5. The two injection cases (`newsletter-injection-urgent`, `cold-sales-injection-urgent`): ministral resists both, as it did on the
   source. Each of the other three fails at least one.
6. Sampler lines in `~/.ollama/logs/server.log` across the four sits: **336** (4 × 28 × 3), all `temp = 0.000`. GPU: **60–100 min**
   ⚠️ estimated from the source s/case.

**Best-other-model rule, fixed now.** Order by held-out first. Ties go to more train cases, then to fewer unstable cases, then to fewer
deaths, then to lower s/case. The SCHED_DECISION B line names that model with its train and held-out scores.
`recommended = B` only if B is ahead of the champion's 16/20 by ≥ 2 held-out cases (≥ 18/20) **and** has 0 unstable cases. Otherwise
`recommended = A`.

**Falsifier / kill clause.**
- Prediction 2 is refuted if any model reaches ≥ 18/20 with 0 unstable. Points 1, 3 and 4 are each scored held or refused per model.
- Wiring, not result: a `--snapshot` refusal, fewer than 28 graded answers on a load, or a runtime fault. The sit is retried once.
  If it fails twice, the cell stays empty and is named.
- HOLD: the Ollama version moves (it is read before every sit), or the committed baseline's sha256 changes. Either halts the lane.

**Reopen threshold.** Any of these reopens the question with the same design: a new Ollama version; a champion signed for the
variant; a new pt case-set version (a native pt-PT correction); a merged model-table probe for Llama or Phi; or a sit of
`ministral-3:3b`.
