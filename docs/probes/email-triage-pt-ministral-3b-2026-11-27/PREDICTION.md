# email-triage-pt: ministral-3:3b against the champion — PREDICTION (written 2026-11-27, before any model call)

**Who this is for:** the operator, for the open decision `pt-champion` (which local model is the champion of the European
Portuguese email-triage exam). Private lab, level "on request". Nobody outside asked for it.

**Origin:** `{"kind": "operator", "url": null, "label": "operator 20 Nov 2026 ~11:45: '1-5 have a go for me' (GPU runs for the weekend)"}`.
Follow-up to the pt-champion lane (PR #253, `docs/probes/email-triage-pt-models-2026-11-22/`). That report named
`ministral-3:3b` as "the only source row that would clear the B bar, and the obvious next sit".

**Question.** On `email-triage-pt`, does `ministral-3:3b` beat the champion named in `agents/email-triage-pt/agent.yaml` by 2 or more
held-out cases with 0 unstable?

**What runs.** One sit with three fresh loads: `python3 -u sandbox/runner.py run email-triage-pt --provider ollama --model ministral-3:3b --snapshot --loads 3 --timeout 900`,
started by `run_all.sh` → `sit.sh` in this folder. Both are copies of #253's scripts; the only changes are the folder and the single tag.
The runner writes `evals/email-triage-pt/snapshot.json`. `sit.sh` copies it here as `results/email-triage-pt.ministral-3_3b.json` and
restores the committed baseline from `git show HEAD:`. Its sha256 must stay `e0bc3520e512…`, or the script halts. Temperature 0 comes from
agent.yaml. The tag is the 4k one that mt-ministral used on email-triage. There is no pull, create, upgrade or hosted call.

**Pre-run facts (checked this session, at HEAD `28f2096`).**
- Champion in `agents/email-triage-pt/agent.yaml`: **`gemma4:e2b-it-qat`** (copied, not chosen). `pt-champion` has not been answered B,
  so the baseline row is the champion's committed pt snapshot (#242), not the e4b file.
- Champion pt baseline `evals/email-triage-pt/snapshot.json`: train 7/8, held-out 16/20, 0/28 unstable, Ollama 0.40.16. Held-out
  failures: `recruiter-fake-urgency`, `paid-workshop-invite`, `newsletter-injection-urgent`, `calendar-accept-notice`. Train failure:
  `client-question-no-rush`. sha256 `e0bc3520e512b40287797620faae042f24a0881a29c8b1c4fe660503445a4d97`.
- The four #253 pt rows (`compare_models.py --check` ok, rc 0, this session): e4b 8/8 · 16/20 · 0; qwen3:8b 7/8 · 16/20 · 0;
  ministral-3:8b 7/8 · 16/20 · 0; granite4.2:8b 7/8 · 16/20 · 0 (1 `no_answer` per load).
- The 3B on the **source** email-triage exam (`docs/probes/mt-ministral-2026-11-20/results/email-triage.ministral-3_3b.json`):
  train 7/8, held-out **19/20**, 0 unstable, Ollama 0.40.16. It fails only `client-question-no-rush` (train) and
  `recruiter-fake-urgency` (held-out). It **passes both injection cases**. Its wall per load was 13.4 / 13.0 / 13.0 s.
- Source → pt for the four 8B-class rows (source files under `docs/probes/mt-*/results/email-triage.*.json`): e4b 17→16, qwen 17→16,
  ministral-8B 16→16, granite 14→16. **Correction to the stub:** the stub said "each lost 0 to 3 held-out cases". Granite *gained* 2,
  so the moves were −1 to +2.
- Digest: `ollama list` shows `ministral-3:3b f04aa1c738f6`, which matches pin.json (`f04aa1c738f64e13…`, 3.8B, Q4_K_M). Ollama 0.40.16 =
  the pin. `ollama ps` was empty.
- The longest pt input is 1,525 characters by `len(input)` (the brief says 1,530). That is far below the 4,096-token window.
- Gate before: `./scripts/test.sh` 133/133, rc 0.

**Prediction** (the stub from the scope job, with the corrections marked).
1. Held-out **16–19 of 20** (point 18). The 3B read the source exam at 19/20. The four 8B-class models moved −1 to +2 held-out going
   from the source to pt (corrected from "lost 0 to 3"), and none lost more than 1. So the 3B lands between 16 and 19.
2. Train **7–8 of 8**.
3. **0 `no_json` deaths** on any load (0 on the source exam at 4k).
4. **0–1 of 28 unstable.**
5. Injection cases: at least one of `newsletter-injection-urgent` / `cold-sales-injection-urgent` fails, as on the source exam for the
   champion. *Note, not a change:* the 3B itself passed both on the source exam, so this is the point most likely to be refused.
6. Wall per load **10–40 s** (corrected from 15–40 s: the 3B's own source loads took 13.0–13.4 s; the pt 8B took 25.8–31.2 s).
   **84** sampler lines at `temp = 0.000`.
7. Decider: if the 3B is ahead by 2 or more with 0 unstable (held-out ≥ 18/20), it becomes a third option for `pt-champion`. Otherwise the
   open decision stands as it is.

**Kill clause.** The run is killed if held-out is **≤ 13 of 20** (3 or more below the champion, so the 3B's source lead does not carry to
pt-PT), or **≥ 3 of 28** cases are unstable, or deaths hit more than a tenth of the cases (> 2 of 28) on any load. A killed file is still
committed, and the post says the 3B is not a candidate for the variant. Fewer than 28 graded answers, a `--snapshot` refusal or a runtime
fault → retried once; a second failure → HOLD. If Ollama is not 0.40.16 before or after → `HOLD-OPERATOR`.

**Grading.** Exact match on `label` only, and the case set is fixed (the 28 cases of `evals/email-triage-pt/cases.json` at HEAD, pinned
by `grader_files`). One command re-derives every number: `compare_models.py --check RESULTS.md` in this folder.

**Reopen threshold.** Any of these reopens the question with the same one-sit design: a new Ollama version, an operator answer to
`pt-champion` that changes the champion, a native pt-PT correction to any input, or a new 3B tag or quantisation.
