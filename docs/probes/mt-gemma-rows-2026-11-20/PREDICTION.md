# The two Gemma 4 builds on every office exam, on the pinned server — PREDICTION (stub, written 2026-11-19 by the scope job `lab-model-table-scope`; before any sit; no model call)

**Origin:** `{"kind": "lane", "url": null, "label": "lab-model-table-scope 19 Nov 2026: the champions' cells are stamped 0.40.11, the server is 0.40.16; two half rows"}`. Reader question: **B1** (two cards in thirty days on 12 Nov, under the cap).

Committed by the scheduler job `lab-mt-3-gemma-rows` on 2026-11-20, before any model load of this lane (the smoke included).
The stub is quoted unchanged below; corrections sit beside the fact they correct, marked **[re-checked 20 Nov]**. The
additions after the stub (definitions, confounds) are this job's, written before the first load as well.

**What runs.** Three fresh loads per exam at temperature 0, on the server version in `data/model-table/pin.json`. **Part A, the re-sit:** each of the nine exams with its own champion tag (`agent.yaml`): crm-followup, email-triage, reply-draft, expense-categorization, task-intake on the 2B (`gemma4:e2b-it-qat`; `gemma4-e2b-ctx16k` on crm-followup); call-fields, recap, recap-en, transcript-en on the 4B (`gemma4:e4b-it-qat`; `gemma4-e4b-ctx16k` on call-fields and transcript-en). **Part B, the other half of each row:** the 2B on call-fields and transcript-en (`gemma4-e2b-ctx16k`), recap and recap-en; the 4B on crm-followup (`gemma4-e4b-ctx16k`), email-triage, reply-draft, expense-categorization, task-intake.

**Pre-run facts (checked 19 Nov at source commit `a60e89b`):** snapshots of 1 Nov, Ollama 0.40.11, three loads, 0 unstable: crm-followup 22/25, call-fields 14/19, email-triage 16/20, expense-categorization 15/16, recap 13/16, recap-en 10/16, reply-draft 17/18, task-intake 21/22, transcript-en 11/19; their nine sits took 191 minutes (`load_resources[].wall_s`, summed). `check` refuses today on the version stamp alone (11 Nov: "VERSION: live ollama '0.40.15' != snapshot runtime.version '0.40.11'; re-snapshot"). Earlier server moves: 0.33.2 moved 5 of 22 transcript-en verdicts in opposite directions (gotcha 15); on 3 Nov, at 0.40.14, the runner equalled the email-triage snapshot on 28 of 28. Other-half cells that exist: the 2B on call-fields 11/19, one pass, 26 Sep, server version not recorded (`docs/probes/call-fields-2026-09-25/results/`); the 4B on crm-followup 8/18 on the older case set (E31, 0.33.2).

**[re-checked 20 Nov at source commit `98abd1c`, live server]**
- The nine snapshots: every number above holds (held-out k/n, `runtime.version` 0.40.11, `loads` 3, 0 unstable cases of
  47 / 28 / 25 / 22 / 50 / 32 / 23 / 23 / 32); their `load_resources[].wall_s` sum to 191.2 minutes. Champion tags in
  each `agents/<exam>/agent.yaml` `model:` equal the stub's. Case sets: `evals/<exam>/cases.json` ids equal each
  snapshot's ids on all nine (0 added, 0 removed).
- `check`'s refusal: the live server is now **0.40.16** (`/api/version`), the pin's version; the 11 Nov quote names
  0.40.15. The refusal reason (version stamp) is the same.
- Add: **11 Nov, at 0.40.15**, the runner control of `../n8n-temp0-2026-11-11/` also equalled the email-triage snapshot
  on 0 of 28 moved (one load).
- Other-half cells: both hold (`local-gemma4-e2b-ctx16k-2026-09-26.json` 11/19, no `runtime` key;
  `../e31-quantisation-2026-09-09/RESULTS.md` QAT arm heldout 8/18).
- Live digests (`/api/tags`): `gemma4:e2b-it-qat` `07ea59a47401…`, `gemma4:e4b-it-qat` `ee6656371218…`,
  `gemma4-e2b-ctx16k` `7f16fd316739…`, `gemma4-e4b-ctx16k` `3170fdf59c93…`: all four as the brief names them.
- KV stamp (gotcha 21): `runner.ollama_server_settings()` → `kv_cache_type: unset`, `flash_attention: unset`, the
  value all nine snapshots carry.
- **Correction: "only the server moved" is not true for transcript-en.** Of the 13 `grader_files` each snapshot
  hashes, two differ at `98abd1c`: `sandbox/runner.py` (all nine exams) and `evals/transcript-en/properties.py`.
  - `sandbox/runner.py`: five commits since the snapshots' master `4b5ce19` (verdict stamp, decision-probability
    field, Wilson-interval printing, `_scoring_trace` extraction). Read line by line: no scoring change. The one
    candidate, the multi-turn `input_text` `"\n".join(turn_texts)` → `"\n".join(turn_texts[:k+1])`, is equal by
    construction because `turn_texts` is appended inside the loop before it is read (`runner.py` lines 1071, 1083, 1108).
  - `evals/transcript-en/properties.py`: commit `7623d8a` (2 Nov) adds `src_nums |= _word_numbers(input_text)` to
    `check_grounded`, a SOURCE-side widening (strict superset). It can turn a fail into a pass, never a pass into a
    fail. The 1 Nov file is pinned in this folder as `grader-2026-11-01/transcript-en.properties.py` (blob from
    `4b5ce19`, sha256 `88f55cbd…` = the snapshot's own stamp). `table.py` re-grades every transcript-en load under it
    (a case passes under the 1 Nov grader iff it passes now and the 1 Nov `check_grounded` passes on the same `got`), so
    each transcript-en move is split into "with the 1 Nov grader" (the runtime alone) and "with today's grader". The
    decision line counts the runtime-alone moves.
- The baseline is pinned in this folder: the nine 1 Nov snapshots are copied to `baseline-2026-11-01/<exam>.snapshot.json`
  (blob shas listed in that folder's `SOURCE.md`). Part A reads its baseline only from those copies, so `--check` still
  re-derives after the operator replaces the snapshots in `evals/`.

**Prediction (the scope job's).** Part A: (1) on the five short exams (email-triage, expense-categorization, reply-draft, task-intake, recap-en) zero held-out verdicts move; (2) on the four long ones (crm-followup, call-fields, recap, transcript-en) 0 to 3 held-out verdicts move per exam, at most 6 over the four, and no exam's count changes by more than 2; (3) 0 or 1 unstable case per exam. Part B: (4) the 4B is below the 2B on crm-followup by 5 or more (it broke the answer protocol at fat payloads in August); (5) the 2B is below the 4B on recap, recap-en and transcript-en by 2 or more each, and within 3 on call-fields; (6) the 4B is within 1 of the 2B on the three label exams and on reply-draft. Unsure on (2): five patch versions and no changelog read.

*Reading of (2)'s "at most 6 over the four" (this job):* it bounds a count of moved case ids across four exams; the
table never prints such a sum. (2) is graded per exam (0–3 each, |Δk| ≤ 2 each), and the "at most 6" clause by
listing the moved ids of the four exams side by side. In the report it is either "held" or "refused, with the ids".

**Kill clause.** None on a score: a moved verdict is the result. Stopped and posted as it stands: the server version changes during the lane; half or more of an exam's cases die (the runner's outage refusal); the smoke's seconds per case project Part A alone past 300 minutes.

**Mechanism.** At temperature 0 a build repeats itself on one server version (the three loads show it); a server update changes sampling or template code and re-rolls borderline cases in both directions, which an aggregate count hides and a per-case comparison shows.

## Definitions fixed before the run (this job)

- **Verdict of a case in the re-sit:** the majority of its three loads (= `sandbox/runner.py` `aggregate_loads`);
  **stable** iff all three agree.
- **Moved:** a case whose re-sit majority verdict differs from its 1 Nov snapshot verdict AND which is stable in the
  re-sit (all 1 Nov cases are stable). This is the rule `check` gates on. Direction: `down` (pass → fail) or `up`.
- **Unstable in the re-sit:** listed on its own per exam, never counted as moved, whatever its majority.
- Held-out and train are tabled apart; the decision reads held-out only.
- `pass^3` = held-out cases passed on all three loads.
- **Decision trigger:** one or more held-out cases moved (for transcript-en: under the 1 Nov grader) on any exam →
  the `SCHED_DECISION` line is printed. Transcript-en moves that appear only under today's grader are reported beside
  it and are not counted for the decision: the weights and the server did not cause them.
- Part B Δ (4B minus 2B, held-out k) is read per exam; both builds' cells come from this lane's sits on 0.40.16
  (Part A gives the champion's own cell, Part B the other build's).
