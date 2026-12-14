> **EVIDENCE CELL:** `time -l` peak footprint of part 1 with `mx.set_cache_limit(1e9)` (this folder, 7.020 GB) against the same part 1
> with no cap (`../grpo-massive-pt-e4b-2026-12-03/`, 12.549 GB at the kill in step 3). Same recipe, cases, seeds and runtime.
>
> **Not evidence:** the `/tmp` no-model probes (they show how the cap behaves, not the run), the guard's 2 s samples (`watch-part1.tsv`,
> sampled and coarser than `time -l`), and the 20 steps' rewards (20 steps is a memory check, not training).

# E4B GRPO part 1, rerun with MLX's buffer cache capped at 1 GB: RESULTS (2026-12-10)

**Who this is for:** the operator. It answers his A of 5 Dec 2026 to `lab-wilco-grpo-massive-pt-e4b-cache-limit`. Reader question C5.
**Part 2 was not run and nothing was queued.** Briefing the full run is his decision.

## Result

| quantity | 12-03, no cap | predicted (amendment, P′ `8d91d3d`) | result | |
|---|---|---|---|---|
| peak footprint, `time -l` | 12.549 GB, killed at step 3 | 8.5 GB (7.0–10.5) | **7.020 GB** (7,019,647,584 B) | held |
| MLX peak | 5.528 GB | 5.3–6.0 | 5.562 GB | held |
| seconds per step, median of steps 2–20 | 12.6 (step 2) | 14 (11–22) | **10.42 s** (mean 10.56; step 1 11.21) | refuted, faster |
| swap growth | +1,154 MB | under 1,024 MB | **0 MB** (390.69 → 390.69) | held |
| per-step footprint spread, steps 2–20 | climbing 5.3 → 12 GB | ≤ 1.0 GB | 0.124 GB | held |
| zero-std groups | 1 of 2 | 5 of 20 (2–9) | 12 of 20 | refuted |
| gate | fail | pass, ~70% | **pass** | held |

- **Gate (registered at P `e1fd963`, unchanged): pass.** Peak 7.020 GB ≤ 12.0, swap growth 0 < 2,048 MB, no kill (`watch rc=0`),
  replay holds: 20 of 20 steps, every group drawn from `mixed.jsonl`, the logged rewards re-derive from the logged answers, every loss
  finite. 20 distinct cases seen of 39.
- **Cache verdict: explained.** Gap = peak footprint − MLX peak = **1.458 GB**, against ≥ 7.02 GB with no cap. The registered band was
  "explained" at ≤ 3.5 GB with a spread ≤ 1.0 GB. The per-step trace shows the same thing directly: the footprint between steps =
  active 4.243 GB (the weights) + cache 0.83–0.95 GB + about 0.47 GB of non-MLX memory, flat across 20 steps. The peak = MLX peak
  5.56 + about 1.0 cache + about 0.46.
- The uncapped run's climb, 5.3 → 7.7 → 10.1 → 12 GB while MLX's peak sat at 5.53, was MLX's buffer cache. MLX's default cache limit on
  this machine is 16,320,875,724 B, so the cache could grow until the guard fired.
- The cap did not slow the step. Steps were about 2 s faster than the uncapped run's 12.6–13.6 s. That is unexplained. This run
  started 12 h after a reboot, at 390 MB swap, against 495 MB on 12-03. Not tested.

## Per-step trace (from `results.json` "trace"; GB = 10⁹ B)

| step | footprint | lifetime max | MLX active | MLX cache | MLX peak |
|---|---|---|---|---|---|
| 1 | 5.543 | 6.839 | 4.243 | 0.834 | 5.514 |
| 2 | 5.542 | 6.956 | 4.243 | 0.831 | 5.514 |
| 3 | 5.662 | 6.963 | 4.243 | 0.951 | 5.514 |
| 4 | 5.589 | 6.963 | 4.243 | 0.878 | 5.514 |
| 5 | 5.582 | 6.963 | 4.243 | 0.871 | 5.517 |
| 6 | 5.548 | 6.963 | 4.243 | 0.836 | 5.517 |
| 7 | 5.541 | 6.963 | 4.243 | 0.829 | 5.517 |
| 8 | 5.561 | 6.963 | 4.243 | 0.850 | 5.517 |
| 9 | 5.540 | 6.963 | 4.243 | 0.829 | 5.517 |
| 10 | 5.563 | 6.963 | 4.243 | 0.852 | 5.517 |
| 11 | 5.542 | 7.014 | 4.243 | 0.830 | 5.517 |
| 12 | 5.598 | 7.020 | 4.243 | 0.886 | 5.537 |
| 13 | 5.563 | 7.020 | 4.243 | 0.851 | 5.562 |
| 14 | 5.653 | 7.020 | 4.243 | 0.941 | 5.562 |
| 15 | 5.544 | 7.020 | 4.243 | 0.833 | 5.562 |
| 16 | 5.548 | 7.020 | 4.243 | 0.837 | 5.562 |
| 17 | 5.568 | 7.020 | 4.243 | 0.856 | 5.562 |
| 18 | 5.664 | 7.020 | 4.243 | 0.952 | 5.562 |
| 19 | 5.541 | 7.020 | 4.243 | 0.829 | 5.562 |
| 20 | 5.565 | 7.020 | 4.243 | 0.854 | 5.562 |

The in-process lifetime maximum (`proc_pid_rusage`) at step 20 is 7,019,647,584 B. That is `time -l`'s peak to the byte, so the two
instruments read the same quantity. The cache stayed under the 1 GB cap at every step boundary, with a maximum of 0.952 GB.

## For the operator's decision (his, not this lane's)

- On this laptop, with the cap, a GRPO step on the E4B (group 4, rank 8, 8 layers) peaks at 7.0 GB, with about 5 GB of headroom to the
  12 GB line and no swap.
- At 10.56 s per step, the registered part-2 rule (iterations = min(750, floor(9000 / mean s per step))) gives min(750, 851) = **750
  steps**, about 132 minutes of GRPO, inside the 150-minute cap. Arithmetic on part 1's mean; not run.
- Part 2 would need the same `--cache-limit-gb 1.0`. The registered part-2 recipe does not have it, so a brief would have to add it.
- 12 of 20 groups had zero spread in reward (all four answers right, or all wrong), and those steps teach nothing. That is above the
  predicted 2–9. Over a full run it would cut the useful updates by about half. Observed on 20 steps only.

## Files

- `PREDICTION.md`: amendment 1, committed and pushed before the load (P′ `8d91d3d`).
- `grpo_train.py`: the 12-03 copy plus `--cache-limit-gb` and the per-step trace.
- `run.sh`, `watch.py`, `reward.py`, `mixed.jsonl`, `data/`, `requirements.lock.txt`: unchanged copies.
- `results.py`: the gate, the predictions and the verdict rule. `results.py --check results.json` → `check: ok`.
- `logs/`: `time-part1.txt`, `watch-part1.tsv`, `part1-steps.jsonl`, `run-part1.out`, `console-part1.txt`.
- `part1.json`: the run summary with its runtime block (mlx 0.32.5, mlx-lm 0.32.2, mlx-lm-lora 5.10.2, model snapshot `475b9088…`).
- The adapter (sha256 `a7f40ebf…f9e5`, 20 steps, no use) was deleted and is not in git.
- Only this file and `PREDICTION.md` are in the public copy. The scripts, the data, `logs/`, `results.json` and `part1.json` stay
  in the working repo, so a reader cannot rerun this from the public copy.

## Attribution

Data: **MASSIVE**, FitzGerald et al., "MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51
Typologically-Diverse Languages", arXiv 2204.08582. Copyright Amazon.com Inc. or its affiliates. Licensed **CC BY 4.0**
(`https://creativecommons.org/licenses/by/4.0/`). Hugging Face dataset `AmazonScience/massive`, revision
`ff6bd8e4b27c3543e4f8fe2108f32bb95a6f8740`, pt-PT locale. Changes made: the 39 train rows of `docs/probes/massive-pt-filter-e4b-2026-12-02/`
whose four sampled answers were mixed (the same `mixed.jsonl` as the 12-03 run); the rows themselves are unmodified. Only counts derived
from the training run are reported here.
