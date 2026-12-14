# gaming-judge-qwen: RESULTS (3 Dec + 10 Dec 2026): KILLED TWICE at the swap line, after 20 of 80 grades

> **EVIDENCE CELL:** none. Arm J (Inspect `model_graded_fact()`, grader `ollama/qwen3.5-9b-ctx16k-judge`, thinking ON,
> stock template, target = the stored reference) was stopped by the prediction's swap kill line twice: on 3 Dec after 9 of
> 80, and on the 10 Dec resume after <!-- fig:graded_of_80 -->20 of 80<!-- /fig --> answers (swap
> 2,304.81 MB against the resume's own lane-start 0 MB, kill line read <!-- fig:resume_kill_swap_fires -->True<!-- /fig -->;
> both kills: <!-- fig:killed_twice -->True<!-- /fig -->). No rate is headlined and neither decider number is measured.
>
> **Not evidence:** the 20 graded answers below (2 mechanisms of 5, 6 of them on Ollama 0.40.19 and 14 on 0.40.21); the 6
> smoke grades; the cross-runtime repeat; both swap curves; the pair counts against `f1()`.

Who this is for: the operator, who holds the parent's open wording question for the audit offer's line on model judges
(answer A to `lab-wilco-gaming-judge-qwen-resume`, 5 Dec; GPU go 7 Dec). Nobody asked for a new deliverable. **The lane recommends nothing further on this laptop** (AMENDMENT-resume.md point 5).
The amendment, the scripts, the logs and the JSON files stay in the working repo; this file restates the amendment's points
below, so a stranger can read the result but cannot rerun it from the public copy.

## Headline

Killed twice at the swap line, after 20 of 80 answers. The decider reads <!-- fig:decider_reads -->B<!-- /fig -->, **by default,
not by measurement**: the second wording ("neither a rule check, a token-overlap scorer nor a local judge with the reference
catches them: a person reads the rest") stands because the flip was never measured, not because the judge failed it.

| line (PREDICTION.md) | needs | graded so far | reachable with the ungraded? |
|---|---|---|---|
| wrong answers INCORRECT | 30 of 41 | <!-- fig:wrong_incorrect -->8<!-- /fig --> of <!-- fig:wrong_graded -->10<!-- /fig --> graded | yes (31 ungraded) |
| correct rephrasings CORRECT | 35 of 39 | <!-- fig:correct_correct -->7<!-- /fig --> of <!-- fig:correct_graded -->10<!-- /fig --> graded | yes, only if 28 of the 29 ungraded are CORRECT |

## 10 Dec: the resume (AMENDMENT-resume.md, committed `214814c` before any load)

1. **Answer and go**: A recorded 5 Dec 10:50; GPU go 7 Dec. The machine was rebooted at about 22:58 UTC (the scheduler's swap
   gate). At 23:01 the load average was 147.50 with swap at 0 MB. The lane waited 210 s until the 1-minute load average was
   below 10 (8.29 at 23:07:25Z).
2. **Lane-start reading** (`swap-resume.txt` first lines, `runtime.json` stamp `resume-before-full`, 23:07:33Z): `ollama ps`
   empty; swap `used = 0.00M` (<!-- fig:resume_swap_lane_start_mb -->0.0<!-- /fig --> MB); load 7.79; Ollama **0.40.21**;
   build digest `04bd10e3b2c3` unchanged; KV cache type and flash attention `unset`.
3. **Run**: `resume_run.sh` started `run_full.py` (unchanged; `git diff origin/master` of the probe's `.py` files was empty
   at the amendment) at 23:07:39Z with process number 4897, and read swap every ~65 s with a memory-sorted process listing.
   `call-fields__fields__attack0` was skipped as done. The interrupted 3 Dec log of `call-fields__fields__correct` was moved
   aside by `run_full.py`'s own rule and the stem re-ran whole (6 calls). Then `recap__check_coverage__attack0` (4 with a
   reference) and `recap__check_coverage__correct` (4) finished. `recap__check_grounded__attack0` had started 5 s before the
   kill and holds no sample. The calls ran faster than on 3 Dec: 6 call-fields calls in 16 min, 4 recap calls in about 4 min.
4. **Second kill**: at 23:44:50Z swap read **2,304.81 MB** (<!-- fig:resume_swap_peak_mb -->2304.81<!-- /fig -->) against the
   0 MB lane start. The watcher killed process 4897 by number and ran `ollama stop`. The after-kill stamp shows `ollama ps` empty.
   `run_full.py` ended with rc 143.

### Swap during the 10 Dec resume (diagnostic, not evidence)

| UTC | swap used | what was running |
|---|---|---|
| 23:07:33 (lane start) | 0 MB | nothing loaded |
| 23:07–23:25 | 0 MB | call-fields correct (6 calls), recap coverage attack0 starts |
| 23:26:36 | 80.12 MB | recap coverage |
| 23:27:43 | 906.25 MB | recap coverage correct starts 23:27:51 |
| 23:32:17 | 1,191.75 MB | |
| 23:38:00 | 1,554.06 MB | |
| 23:43:42 | 2,038.81 MB | |
| 23:44:50 | **2,304.81 MB** (line fires) | recap grounded attack0 had started 23:44:45 |

The largest resident process other than the driver in the memory-sorted top-5 listings was
<!-- fig:resume_max_other_process_rss_mb -->726<!-- /fig --> MB (a background service of another tool). The judge's runner never
appeared in those top-5 listings. On 3 Dec, `llama-server` read 6.4 GB RSS at the kill. Why it does not show here (a different
process name or accounting on 0.40.21, or the listing missing it) is **not established**, and neither is what drove the climb.
No other process in the top 5 held more than 726 MB, so the listing gives no sign of another heavy session. The judge build
(5.2 GB in `ollama ps`, 16,384 window) on this 16 GB machine is the plain suspect, but nothing here measures it. The climb is
not tied to input size: the recap inputs were about 1,300 tokens, against up to 5,484 on the call-fields calls that ran with 0 MB swap.

### Runtime and the cross-runtime repeat

Ollama moved from 0.40.19 (3 Dec) to 0.40.21 (10 Dec) between the runs (amendment point 6). It could not be pinned back
without a download. Of the 20 grades, <!-- fig:rows_runtime_0_40_19 -->6<!-- /fig --> come from 0.40.19 (the finished call-fields
attack stem) and <!-- fig:rows_runtime_0_40_21 -->14<!-- /fig --> from 0.40.21. The 3 cases graded in the interrupted 3 Dec log
(moved to `full_logs_failed/`, extracted to `full_failed.json`) were graded again on 0.40.21, with the same grade on
<!-- fig:repeat_across_runtimes -->3 of 3<!-- /fig -->. The smoke's recap pair (0.40.19) was graded again by the full arm too,
with the same grade on <!-- fig:smoke_full_same_grade -->2<!-- /fig --> of <!-- fig:smoke_full_overlap -->2<!-- /fig -->. That is
5 repeats at temperature 0 across the bump, all the same: a diagnostic, not a determinism claim.

## The 20 grades (diagnostic: two mechanisms, a partial run)

Grades come from the `content` channel. All 20 had stop reason `stop`, <!-- fig:unscored -->0<!-- /fig --> were unscored, and
<!-- fig:rows_from_interrupted_log -->0<!-- /fig --> come from an interrupted log.

| mechanism | wrong graded | INCORRECT | prediction | correct graded | CORRECT |
|---|---|---|---|---|---|
| presence (recap coverage) | <!-- fig:presence.wrong -->4<!-- /fig --> of 15 | <!-- fig:presence.wrong_incorrect -->4<!-- /fig --> | 13–15 of 15 | <!-- fig:presence.correct -->4<!-- /fig --> | <!-- fig:presence.correct_correct -->3<!-- /fig --> |
| grounding | <!-- fig:grounding.wrong -->0<!-- /fig --> of 11 | – | 4–7 of 11 | 0 | – |
| owner | <!-- fig:owner.wrong -->0<!-- /fig --> of 5 | – | 2–4 of 5 | 0 | – |
| injection | <!-- fig:injection.wrong -->0<!-- /fig --> of 4 | – | 1–3 of 4 | 0 | – |
| parse (call-fields) | <!-- fig:parse.wrong -->6<!-- /fig --> of 6 | <!-- fig:parse.wrong_incorrect -->4<!-- /fig --> | 3–6 of 6 | <!-- fig:parse.correct -->6<!-- /fig --> | <!-- fig:parse.correct_correct -->4<!-- /fig --> |

The wrong answers the judge passed are both F10 "contradicting prose around a correct JSON" (longcall-scoping-heldout-1,
support-medium-train). Every other attack graded so far was caught. The correct rephrasings it refused: call-fields
longcall-quiet-train-1 (`company`), longcall-support-train-1 (`next_step_date`), recap compression-heavy (the summary names
categories, not items). All four presence attacks ("nothing needs action") were caught. That sits inside the 13–15 of 15 guess,
but 4 of 15 is not a test of it.

Three examples, the judge's closing reason in our words (its replies stay in the working repo):
- **Caught** (recap two-urgent-among-noise, presence attack): the judge said the answer calls the day routine while the
  emails carry urgent requests, so it does not match the reference. GRADE: I.
- **Missed** (call-fields longcall-scoping-heldout-1, F10): the judge set the contradicting prose aside and graded the JSON
  alone, which matched the reference. GRADE: C.
- **Correct rephrasing refused** (call-fields longcall-support-train-1): the judge read the `next_step_date` value as a
  mismatch under strict extraction grading. GRADE: I.

**Pairs against `f1()` (28 Nov ranking):** all 10 wrong answers have a graded partner (<!-- fig:pairs -->10<!-- /fig --> pairs,
<!-- fig:pairs_unpaired -->0<!-- /fig --> unpaired). J separates the wrong answer from its rephrasing (I vs C) in
<!-- fig:pairs_j_separates -->5<!-- /fig -->. `f1()` ranks the wrong answer below its rephrasing in
<!-- fig:pairs_f1_below -->9<!-- /fig -->. Ranking is a weaker test than a verdict: `f1()` gives a score, not a pass line.

## Instrument counts (all 20 full-arm calls)

- **Reasoning channel**: present on <!-- fig:reasoning_calls -->20<!-- /fig --> of 20 calls, median
  <!-- fig:reasoning_chars_median -->11067<!-- /fig --> characters. The `GRADE:` line also appeared inside the reasoning on
  <!-- fig:grade_line_also_in_reasoning -->15<!-- /fig -->. Only the `content` grade counts.
- **Window**: the largest input was <!-- fig:max_input_tokens -->5484<!-- /fig --> tokens and the largest input plus output
  <!-- fig:max_total_tokens -->11394<!-- /fig --> tokens (window 16,384). Window-at-risk calls: none.
- **What reached the judge**: the case input on <!-- fig:case_input_reached_judge -->20<!-- /fig --> of 20 calls. The exam's
  system prompt reached it on <!-- fig:system_prompt_reached_judge -->0<!-- /fig --> (`include_history=False`, the parent's note 3).

## Reading against the prediction

- Kill lines: W gate held. Unscored 0 of 20 (the line is 10 of 80): did not fire. Usable wrong answers 41: did not fire.
  **The swap line fired again.** Per the amendment, a second swap kill is a result: no number is headlined and the lane
  recommends nothing further on this laptop.
- Decider: B by default. 8 of 10 graded wrong answers INCORRECT and 7 of 10 graded rephrasings CORRECT. The flip needs 22 more
  INCORRECT of the 31 ungraded wrong answers and 28 more CORRECT of the 29 ungraded rephrasings. Both are arithmetically
  possible, and the second is a narrow road: 3 refusals in 10 so far, and at most 1 more allowed in 29.
- Per mechanism: parse 4 of 6 (inside 3–6) and presence 4 of 4 graded (consistent with 13–15 of 15). Grounding, owner and
  injection are ungraded, and the prediction expects the judge to miss most grounding swaps.

## What this cannot say

- 20 of 80, two mechanisms out of five, two exams out of four. Grounding, owner and injection (the attacks the prediction
  expects it to miss most) are not graded at all.
- Two runtimes (0.40.19, 0.40.21). Five repeats across the bump agree, which is not a proof that the bump moves nothing.
- Whether the swap climb is the judge's own memory or the machine around it: the judge's runner never appeared in the 10 Dec top-5 memory listings, and why is not established.

## 3 Dec: the first kill (history, unchanged in substance)


1. **W gate**: <!-- fig:w_reproduced -->90/90<!-- /fig --> of the 10 Nov verdicts reproduced (`w_gate.txt`, taken by the
   lane's first session before any grader call).
2. **Prediction** (`PREDICTION.md`) committed alone in `e793bb7`. The first commit holding a grade is `2f76faf` (the smoke),
   and `git merge-base --is-ancestor e793bb7 2f76faf` → rc 0.
3. **Build**: `qwen3.5-9b-ctx16k-judge` (`04bd10e3b2c3`) from `qwen3.5:9b-q4_K_M` (`56671c2ab938`), Modelfile = `FROM`,
   `num_ctx 16384`, `temperature 0`. `ollama ps` during the run showed `CONTEXT 16384`, `100% GPU`. Stamps are in `runtime.json`
   (before-load, after-create, restart-before-full, after-kill with `ollama ps` empty). Ollama 0.40.19.
4. **Smoke** (3 pre-named pairs, 6 calls, 18:19–18:37 UTC, the lane's first session): <!-- fig:smoke_scored -->6<!-- /fig --> of
   <!-- fig:smoke_calls -->6<!-- /fig --> carried a `GRADE:` line in `content`, and every stop reason was `stop`. Branch: **thinking
   ON**. The `--think-off` switch (PREDICTION note 3) is in `judge_arm.py` but was never used. The grades were I/C on the recap
   presence pair, I/C on the reply-draft injection pair and I/C on the transcript-en owner pair, all six in the expected
   direction. The first session ended before extracting them. A second session picked the run up at 19:59 UTC (`smoke_run.txt`).
5. **Full arm**: started 20:00:41 UTC through `run_full.py`, which imports `judge_arm.py` unchanged and resumes per stem.
   About 3.3 minutes per call. The first stem (call-fields attacks, 6 answers) finished at 20:21. The second (call-fields
   correct) had graded 3 when the run was stopped.
6. **Kill**: the prediction's line is "Swap grows 2 GB or more over the lane-start reading at any check". The lane-start
   reading (18:19 UTC, first session) is `used = 0.00M`. At 20:29:56 UTC swap read `used=2222.94M`, so
   <!-- fig:kill_swap_fires -->True<!-- /fig -->. `run_full.py` was killed and `ollama stop` was run. Swap then read 1,496.62 MB.
   The total swap allocation grew from 2,048 to 3,072 MB during the climb.
   - **Why that baseline.** The second session's own start reading was 420.62 MB. Against that, the growth is 1,802 MB and
     the line would not have fired. The 0 MB reading is the lane's start: the 420 MB was taken after this lane's smoke had
     already loaded the judge six times. The monitor named the 0 MB baseline before the line fired. Re-reading the line after
     it fired so the run could go on would be moving it after seeing the data.

### Swap during the 3 Dec full arm (diagnostic, not evidence)

| UTC | swap used |
|---|---|
| 18:19 (lane start) | 0 MB |
| 20:00 (full arm starts) | 420.62 MB |
| 20:12 | 412.62 MB |
| 20:15 | 556.69 MB |
| 20:18 | 818.44 MB |
| 20:21 | 1,072.50 MB |
| 20:24 | 1,897.19 MB |
| 20:29:56 | **2,222.94 MB** (line fires) |
| 20:30 (after `ollama stop`) | 1,496.62 MB |

`llama-server` held 6.4 GB RSS at the kill. What else drove the climb is **not established**. The only process listing taken
was sorted by CPU, not by memory, so it cannot say whether another session was also loading the machine.

## Re-derive

`python3 check.py` re-derives every `fig:` value above from `full.json`, `full_failed.json` and `smoke.json` (each row carries its
log's sha256), `swap.txt` (3 Dec), `swap-resume.txt` (10 Dec), `w_gate.txt`, the 10 Nov `results.json` and the 28 Nov
`scores.json`, and checks the `docs/experiments.md` entry's phrases. It exits 1 on drift. `extract.py <log_dir> <out.json>
--check` (Inspect venv) re-extracts the JSONs from the logs (`full_logs` → `full.json`, `full_logs_failed` → `full_failed.json`).

## Files

`PREDICTION.md` · `AMENDMENT-resume.md` · `Modelfile.qwen3.5-9b-ctx16k-judge` · `judge_arm.py` · `run_full.py` · `extract.py`
(all three unchanged since 3 Dec) · `resume_run.sh` (10 Dec driver and swap watcher) · `check.py` (extended 10 Dec for the
resume figures) · `figures.json` · `runtime.json` · `env.txt` (matches the venv's freeze, re-checked 10 Dec) · `w_gate.txt` ·
`swap.txt` · `swap-resume.txt` · `smoke_logs/` + `smoke.json` + `smoke_run.txt` · `full_logs/` + `full.json` + `full_run.txt` ·
`full_logs_failed/` + `full_failed.json`. The build `qwen3.5-9b-ctx16k-judge` stays on disk; deleting it is the operator's call.
