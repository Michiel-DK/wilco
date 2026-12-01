# inspect-replay — RESULTS (26 Nov 2026)

Who this is for: the operator, and any reader asking C1 ("Can I rerun your evals myself?"). Whether it is published
is the operator's call, not this lane's.

> **EVIDENCE CELL:** the same 11 recorded call-fields answer files (352 case verdicts, Claude Haiku 5.5 text from the
> 3 Nov probe) graded by wilco (W, `scripts/exam_grade.py`) and by Inspect 0.3.292 with a JSON-equality `@scorer` of
> 22 lines (I-plain). **I-plain agrees with W on 352 of 352.** Stock per-field `includes` (AND over fields) disagrees
> on 29, all of them false passes on `next_step_date`. That is +1 to +3 held-out cases per file.
>
> **Not evidence:** `match`, `includes` and `exact` on the whole answer (0 disagreements; this is decided by the
> text's form, see below). The `field_or` arm is a demonstration of Inspect's any-of target, not a grader anyone
> should use. `sensitivity.py` is the seen-red check for the zeros, not a measurement. Recap is not scored by Inspect.

Prediction, committed before any grading: `PREDICTION.md` (commit `2f718f1`).

## What ran

- **Text.** 20 answer files from `docs/probes/n8n-two-exams-2026-11-03/`. sha256 per file is in `manifest.json`.
  - **Arm A** (4 call-fields + 3 recap): Claude Haiku 5.5 on Anthropic's native Messages API. Settings come from
    `native_arm.py:16` (that probe's PREDICTION.md does not cover arm A): `claude-haiku-5-5`, max_tokens 4096 / 2048,
    no temperature, thinking not requested. The replies carry `thinking` blocks, but only `type == "text"` blocks
    were kept (`native_arm.py:28`), so no thinking is in the graded text.
  - **Arm N** (3 + 3): n8n, the same model.
  - **Arm R** (4 + 3): our runner, the same model. The runner kept the *parsed* answer, not the raw text.
    `answers_armR/` re-serialises it with `json.dumps`, as `validate_replay.py` did. On R, "text around the JSON"
    cannot occur by construction, so R is reported in its own row.
- **W.** `run_w.py` runs `exam_grade.py <exam> <file> --label <label>` on all 20 files with the repo interpreter
  (pyenv 3.10.6, not the Inspect venv) and copies each result into `w/`.
- **Inspect.** venv `~/.venvs/lab-wilco-inspect` on Python 3.12.9, `inspect-ai==0.3.292` (`env.txt`).
  - **Replay** goes through Inspect's own mock provider: `get_model("mockllm/model", custom_outputs=<callable>)`
    (`inspect_ai/model/_providers/mockllm.py:40-56, 88-93`). It is keyed by the user message text and raises on a
    miss.
  - **Seen red:** with `--drop discovery-short-train`, all 3 tasks end `status=error` with the KeyError, and the
    exit code is 1. No sample was scored empty.
  - **Tasks** are in `inspect_replay.py`:
    - `case_level`: target `json.dumps(expected)`; scorers `match()`, `includes()`, `exact()`, `plain_fields()`.
    - `field_and`: one sample per (case, field), `includes()`, AND computed in `compare.py`.
    - `field_or`: one sample per case, `Target([all field values])`, `includes()`.
- **Logs.** The 11 `case_level` `.eval` logs are committed (2.8 MB). The 22 field logs (about 1.8 MB each) are not.
  Their every verdict and sha256 are in `inspect_verdicts.json`.
- **Check.** `/opt/homebrew/bin/python3 compare.py --check` exits 0. It re-derives everything from the logs:
  - the gate
  - the answers' sha256
  - the extract, against all 33 logs that were on disk
  - `counts.json` and `disagreements.csv`, byte for byte
  - the one-way rule "I-plain pass ⇒ W pass"

  Seen red: changing one count in `counts.json` gives `MISMATCH: counts.json differs` and rc 1. The `.eval` files
  are zstd zips, so reading them needs Python ≥ 3.14. Without logs on disk, any python3 checks the committed extract.

## Results

**Gate (kill clause): held.** W reproduces **559 of 559** committed verdicts over 20 files. That is every
`*.graded.json` of arms A and N, and arm R's own run files. The replay is a witness on this text.

call-fields, disagreements with W per arm (11 files × 32 cases = 352 verdicts per arm):

| arm | A (4 files) | N (3) | R (4) | total | class |
|---|---|---|---|---|---|
| I-plain (JSON equality, 22 lines) | 0 | 0 | 0 | **0** | — |
| I-stock `exact` / `match` / `includes`, whole answer | 0 | 0 | 0 | 0 | — |
| I-stock `includes` per field, AND | 9 | 9 | 11 | **29** (1–4 per file) | 29 real |
| I-stock `includes` per field, `Target([...])` | 18 | 14 | 28 | 60 (4–8 per file) | 60 real |

- **Every disagreement is a false pass.** Inspect accepts an answer that W, by the exam key, rejects.
- **The 29 AND rows cover 7 cases, all on `next_step_date`.** `discovery-heldout-easy` "next Tuesday" for key
  "Tuesday" appears in all 11 files. `support-heldout-long` "in three business days" for "three business days"
  appears in 7.
- **Held-out per file.** W 13–16 of 19. AND 15–18, which is +1 to +3. The `Target([...])` arm gives 19 of 19 on
  every file, because Inspect reads a list target as any-of (`scorer/_common.py:50-58`).
- **No "format" or "normalisation" rows at all.**
  - Format: all 224 A/N answers are bare JSON objects, in the key order of `cases.json`, with `json.dumps`
    spacing. R's answers are re-serialised.
  - Normalisation: W's call-fields path has no `numnorm`, no date rule and no alias rule. It is
    `retry.extract_json`, then `strip().lower()` equality (`sandbox/runner.py:267-275`). No answer differed from
    its key only by case or whitespace.
- **Sensitivity (seen red for the zeros, `sensitivity.json`).** Three mutants of cases W passes leave W's verdicts
  unchanged and move each Inspect arm:
  - upper-casing one field moves I-plain
  - a ```json fence moves I-plain and `exact`
  - reversed keys move `match`, `includes` and `exact`

  My first expectation said `match` would also move on the fence. It did not: `match` matches at the end and
  ignores punctuation, so the trailing ``` is stripped.

**recap: not portable to stock scorers.** No recap verdict was scored by Inspect. Per check in
`evals/recap/properties.py`:

| check | stock fit |
|---|---|
| `check_coverage` (must-mention, case-insensitive substring) | `includes`, one sample per item, AND outside Inspect (the `field_and` shape) |
| `check_output_shape` | partial: `pattern` can find the keys, but it cannot type-check them |
| `check_abstention` | partial: the flag fits `pattern`; the quiet-day character cap fits nothing |
| `check_grounded` (no invented number) | nothing: no stock scorer tests absence against the source |
| `check_compression` (length budget per case) | nothing |

The stock fallback is `model_graded_qa` / `model_graded_fact` (`scorer/_model.py:37, 119`), which is a judge.

## Against the prediction

1. **Gate: held**, 559/559.
2. **`exact` disagrees on 15–32 per file: refuted, 0.** The Step 1b label "decided by construction" pointed the
   wrong way. `exact` casefolds and strips punctuation per token (`scorer/_classification.py:189-216`). On bare
   JSON in the key's order, that makes it equal to W. It is still decided by the text's form, and it would move on
   a fenced or reordered answer (sensitivity).
3. **Per-field `includes` disagrees on 2–8 per file: held on 10 of 11 files, missed on `R-call-fields-p3` (1).**
   The AND arm gives 1–4. The any-of arm (4–8) is inside the range, but it is the trap demonstration, not the
   grader the stub meant.
4. **I-plain disagrees on 1–5, all normalisation: refuted, 0.** The mechanism the prediction named does not exist
   on this path: W does no number or date normalisation for call-fields.
5. **0 real: refuted.** All 29 (AND) and 60 (any-of) disagreements are real by the exam key.
   - Some are arguably the key being strict, not Inspect being loose: "next Tuesday" vs "Tuesday", "tomorrow
     morning" vs "tomorrow". That is a question about call-fields' key, not about Inspect, and this probe does not
     settle it.
6. **Recap "not portable without a judge": held for the exam as a whole.** One of five checks fits a stock scorer.

## What this does and does not say

- **C1, for call-fields on these answers:** a team that reruns our exam in Inspect with a plain JSON-equality
  scorer gets our number on every case. A team that reaches for stock `includes` per field gets 1–3 more held-out
  passes per file. A team that puts the fields in one list target gets 19/19 on every file.
- **It says nothing about:**
  - another model's text (bare JSON in key order is what Haiku produced; a model that wraps or reorders would hit
    the format class)
  - recap scored by anything
  - whether Inspect's own request path changes answers (no model was called)
- **The "real" count uses W's key as ground truth.**

## Files

`PREDICTION.md` · `run_w.py` · `w/` · `manifest.json` · `answers_armR/` · `inspect_replay.py` · `plain_scorer.py` ·
`logs/*/…case-level….eval` · `inspect_verdicts.json` · `compare.py` · `counts.json` · `disagreements.csv` ·
`sensitivity.py` · `sensitivity.json` · `env.txt` · `FRAMEWORK-NOTE.md`
