# GRPO LoRA on the Gemma 4 E4B: memory measurement (part 1). RESULTS (2026-12-03)

> **EVIDENCE CELL:** a GRPO LoRA training run on `mlx-community/gemma-4-e4b-it-4bit` (mlx 0.32.5, mlx-lm 0.32.2, mlx-lm-lora 5.10.2,
> Route A `train_grpo`, one model copy, no reference model, no KL term; group 4, batch 1, LoRA rank 8 on the last 8 of 42 layers,
> gradient checkpointing on, 24 tokens) on the 39 mixed MASSIVE pt-PT cases of the filter lane, under `/usr/bin/time -l` and a live
> guard. **The guard killed the run during step 3 of 20. The peak memory footprint was 12.549 GB (`time -l`,
> 12,548,690,696 B), above the 12 GB line, while MLX's own peak was 5.528 GB. Swap went from 495.44 MB to 1,649.62 MB (+1,154.18 MB,
> under the 2 GB line). Steps took 13.603 s and 12.575 s. The gate reads FAIL, so part 2 (the full run) did not run and the drop
> stands.**
> origin: `{"kind": "lane", "url": null, "label": "lab-wilco-massive-pt-filter-e4b (PR #293): 39 of 400 mixed on the E4B, decider yes; sampling alone peaked at 9.84 GB"}`
> first brief's origin: `{"kind": "inbox", "url": "https://huggingface.co/blog/harness-adapters-at-scale", "label": "HF blog 'Introducing harness adapters' (20 Nov 2026): GRPO LoRA with a verifier as the reward; operator inbox 23 Nov, try-later §5"}`
>
> **Not evidence:**
> - the watcher's sampled footprint (12,884,901,888 B). `/usr/bin/footprint` prints whole GB above about 10 GB: the two readings
>   10,737,418,240 and 12,884,901,888 are exactly 10 × 2³⁰ and 12 × 2³⁰. The number reported is `time -l`.
> - the two GRPO losses (−3e-8 and 0.0). On-policy, the importance ratio is 1 and the advantages sum to zero within a group, so the
>   loss value is about 0 by construction; the gradient is not.
> - wall time on a shared laptop.
> - anything about learning. Two updates at learning rate 1e-5 measure nothing about MASSIVE accuracy.

**Who this is for:** the operator. It answers his A of 3 Dec 2026 to `lab-wilco-massive-pt-filter-e4b-grpo-requeue` ("memory measured
first, GPU go separate").

## Prediction against result

| registered (PREDICTION.md, commit P `e1fd963`) | result | verdict |
|---|---|---|
| peak footprint 11.0 GB, range 10.0–12.5 | **12.549 GB**, at the moment of the kill. The unconstrained peak is unknown and was still rising | refuted |
| MLX peak 5.3–7.5 GB | 5.528 GB | held |
| seconds per step after the first: median 4.5, range 2.5–8 | 12.575 s (only one step after the first). Step 1: 13.603 s | refuted (about 3× slower) |
| swap growth under 1 GB | +1,154.18 MB | refuted (under the 2 GB stop) |
| all losses finite | 2 of 2 finite | held, on 2 steps |
| zero-std groups 2–9 of 20 | 1 of 2 (step 2: 4 of 4 correct) | not readable on 2 steps |
| gate passes (expected, not with confidence) | **fails**: peak > 12 GB, guard kill, replay 2 of 20 steps | refuted |

## What ran

- **Preconditions:**
  - PR #293 merged on `origin/master` (2026-12-02 12:56 UTC).
  - Model cached; nothing downloaded or installed, and Ollama was not touched.
  - `./scripts/test.sh` passed 142 of 142 test files in the worktree, run with a Python 3.10 environment. A first run with Homebrew's
    python 3.14 first on PATH failed 121 files on `import requests`, an environment fault, not the tree.
  - The verifier screen shows `email-triage-pt` with 0 failures on every check, train 8 and held-out 20.
  - 141 GiB free.
- **Swap gate:** `run.sh` read 495.44 MB, under 500, immediately before the start. `grpo_train.py` read it again before the load and it
  passed. One load.
- **Guard seen red before the run:** a planted 0.5 GB limit against a 1.27 GB dummy process gave `watch rc=2`, and the dummy was
  killed. With no breach, the watcher exited rc 0.
- **Run:** `run.sh part1 --iters 20 --max-minutes 20`, 23:51:51 to 23:52:28 WET, 36.36 s real.
  - Step 1, case `149` (gold `music_likeness`): answers `music_dislikeness ×2, music_likeness ×2`, rewards 0 0 1 1 (our function,
    re-derived from the logged answers by `results.py`).
  - Step 2, case `11850`: 4 of 4 `recommendation_movies`, a zero-std group.
  - During step 3 the guard's footprint reading reached `12 GB`, and it sent SIGTERM (train rc 143, watch rc 2).
- **Footprint over time** (`logs/watch-part1.tsv`, seconds since the process started, which includes the model load; the load time
  itself was not recorded because the summary is written only at the end):
  - 5.3 GB at 2 s;
  - 7.6–7.7 GB from 9 to 15 s;
  - 8.4, 9.0, then 10.1 GB from 17 to 28 s;
  - the whole-GB reading `10 GB` at 30–33 s;
  - `12 GB` at 35 s, then the kill.

  MLX's own peak stayed flat at 5.528 GB through both logged steps. The footprint grows step by step while the live tensors do not.
  That is consistent with MLX's buffer cache holding freed memory, which a cache limit (`mx.set_cache_limit`) might bound. **Not
  tested here.**
- **Swap:** it jumped from 495 to 1,011 MB at 21.7 s, then reached 1,650 MB at the kill (35.2 s). It read 1,650 MB right after the run and 1,138 MB a few minutes later, above 500 either way, so the
  brief's 500 MB rule forbids any further load tonight.

## Check

```
$ python3 -I docs/probes/grpo-massive-pt-e4b-2026-12-03/results.py --check docs/probes/grpo-massive-pt-e4b-2026-12-03/results.json
check: ok        (rc=0)
```

Seen red twice, rc captured directly:
- planted `"peak_gb": 11.9` in results.json → `check: FAILED (1)`, rc=1;
- last line of `logs/watch-part1.tsv` deleted → `check: FAILED (3)`, rc=1.

Both files were restored with `/bin/cp -f`, and the check is `ok` again. `results.py`, `results.json` and `logs/` stay in the working
repo; the public copy carries this file and `PREDICTION.md` only.

## Verdict and decider

**Killed: the memory gate fails.** On this laptop, GRPO training of the E4B with this recipe passed 12 GB of footprint by its third
step. The decider's condition (peak ≤ 12 GB, swap growth < 2 GB, the 39 cases replay) is not met, so the full GRPO run on the E4B is
**not** briefed, and the drop stands. Part 2 did not run: no SFT arm, no `dev300`, no `email-triage-pt` sit, and no ARTICLE.md. The
first brief's article is about the full run's answer, and there is none.

**Reopen threshold:**
- a machine with 24 GB or more of unified memory; or
- a part-1 rerun on this laptop after a reboot (swap < 500 MB), the same recipe plus an MLX cache limit, registered first as an
  amendment. It reopens only if the footprint then stays ≤ 12 GB for all 20 steps.

The second is the operator's GPU go, not this lane's.

## Attribution

Data: **MASSIVE**, FitzGerald et al., "MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51
Typologically-Diverse Languages", arXiv 2204.08582. Copyright Amazon.com Inc. or its affiliates. Licensed **CC BY 4.0**
(`https://creativecommons.org/licenses/by/4.0/`). Hugging Face dataset `AmazonScience/massive`, revision
`ff6bd8e4b27c3543e4f8fe2108f32bb95a6f8740`, pt-PT locale. Changes made: the 39 train rows of `docs/probes/massive-pt-filter-e4b-2026-12-02/`
whose four sampled answers were mixed; the rows themselves are unmodified. Only counts derived from the training run are reported here.
