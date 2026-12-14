# Amendment 1 to the E4B GRPO part-1 prediction: rerun with MLX's buffer cache capped. PREDICTION (2026-12-10, written before any model load)

**Who this is for:** the operator. This answers his A of 5 Dec 2026 to decision `lab-wilco-grpo-massive-pt-e4b-cache-limit`
("one rerun, as an amendment first; the GPU go stays the operator's"). Reader question **C5**. Path: none.

**What it amends:** `docs/probes/grpo-massive-pt-e4b-2026-12-03/PREDICTION.md`, as registered at commit P `e1fd963`. That file is
merged and is not edited. Everything it says holds unless this page changes it: recipe, data, swap gate, stop rules and gate.
**The gate is unchanged:** peak ≤ 12.0 GB, swap growth < 2,048 MB, no kill, and the 39 mixed cases replay.

## What changes

1. **One call: `mx.set_cache_limit(1_000_000_000)`** (1.0 × 10⁹ B). It runs in `grpo_train.py` right after `mlx.core` is imported,
   before the model load, so it is in place before the first step. The previous limit is logged; it was 16,320,875,724 B in a no-model
   probe. The value comes in as `--cache-limit-gb 1.0` and is required.
2. **Measurement only, no effect on training:** every step's log row now also records `mx.get_active_memory()`, `mx.get_cache_memory()`,
   `mx.get_peak_memory()`, and the process's own `phys_footprint` plus its lifetime maximum. Those are read exactly with `proc_pid_rusage`
   (RUSAGE_INFO_V4); `/usr/bin/footprint` prints whole GiB above about 10 GiB, too coarse for the range that matters. This is the
   per-step trace the brief asks for. The guard `watch.py` is unchanged; it was seen red as registered.
3. Nothing else: the same 39 cases (`mixed.jsonl` sha256 `1ee9d0fa…e69c`), group 4, batch 1, rank 8, last 8 layers, gradient
   checkpointing, beta 0 with no reference model, the same seeds, the 12 GB guard, 20 steps at most, and 20 minutes at most.

## Why 1 GB

- The 12-03 run's footprint (`time -l`) was 12.549 GB against an MLX peak of 5.528 GB. That is a gap of at least 7.02 GB (the run was
  killed at step 3). MLX's default cache limit on this machine is about 16.3 GB, so nothing stopped freed buffers from piling up.
- 1 GB is the brief's starting point. It leaves about 6.5 GB of headroom against the 12 GB line on top of the live 5.5 GB, while still
  letting MLX reuse buffers for the small per-step allocations (the KV cache for 4 × about 400 tokens and the LoRA gradients). A smaller cap
  buys little more headroom and costs reallocations. A larger one (2–4 GB) would leave the verdict less clear if the run still passes
  12 GB.

## Seen before this commit, with no model loaded (`/tmp` probes; outputs go in the report)

- `proc_pid_rusage` phys_footprint against `/usr/bin/footprint` on a process holding a 1.2 GB MLX array: 1,217,249,904 B against
  "1161 MB" (= 1,217,249,904 / 2²⁰ = 1160.9). The fields match.
- **The cap works, but lazily.** With no cap, 3.0 GB of freed arrays stayed in the cache *and* in the footprint until `mx.clear_cache()`.
  With a 0.1 GB cap, the cache held one freed 1.0 GB buffer (more than the cap) until the next allocation trimmed it. The footprint then
  fell 3.0 GB → 16 MB about 2 s later. So the cache can run over the cap by one buffer, and the footprint lags the cache. Both are
  priced into the verdict band below.

## Prediction (amended)

| quantity | 12-03 (no cap) | predicted now | range |
|---|---|---|---|
| peak footprint, `time -l` | 12.549 GB (killed) | **8.5 GB** | 7.0 – 10.5 |
| MLX peak | 5.528 GB | 5.53 GB (a cache cap does not touch live tensors) | 5.3 – 6.0 |
| seconds per step, median of steps 2–20 | 12.6 (step 2) | **14 s** (anchored on 12.6–13.6 measured; a tight cap adds reallocations) | 11 – 22 |
| swap growth | +1,154 MB | under 1,024 MB | — |
| per-step footprint, max − min over steps 2–last | 5.3 → 7.7 → 10.1 → 12 GB climbing | flat: ≤ 1.0 GB | — |
| zero-std groups | 1 of 2 | 5 of 20 | 2 – 9 |
| gate | fail | **pass**, about 70% confidence | — |

## Cache verdict rule (registered now; computed by `results.py`, committed in this same commit)

gap = `time -l` peak footprint − MLX peak (both in 10⁹ B). Uncapped, it was at least 7.02 GB.

- **Explained** (capping the cache closed the gap): no kill, gap ≤ **3.5 GB**, and the per-step footprint spread over steps 2–last is
  ≤ **1.0 GB**. The 3.5 GB is the 1.0 GB cap, plus about 0.5 GB of non-MLX process memory (the 12-03 watch read 0.48 GB before the
  load), plus 2.0 GB for one buffer over the cap and the release lag. The single largest buffer is probably the logits over 4 × 400 tokens
  × a 262k vocabulary. That is unmeasured.
- **Not explained** (the gap stayed): the guard kills again, or gap ≥ **6.0 GB** (about 85% of the uncapped gap).
- **Partly:** anything between those two.

## Run and stop

- `run.sh part1 --iters 20 --max-minutes 20 --cache-limit-gb 1.0`, after a fresh swap read. Above 500 MB, nothing is loaded and the
  lane stops and waits for the operator (swap too high at start, reboot first).
- Stop on a peak footprint over 12 GB or swap growth over 2 GB (the guard, as registered). One load.
- **No part 2,** even on a pass. The number is reported, and briefing the full run is the operator's call.
- Predict-first: this commit (P′) is pushed before the load. The results commit R must have P′ as an ancestor.
