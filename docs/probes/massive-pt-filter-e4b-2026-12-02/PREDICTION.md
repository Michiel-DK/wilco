origin: {"kind": "lane", "url": null, "label": "lab-wilco-massive-pt-filter (PR #269): the 2B left 16 of 400 mixed, kill fired; GRPO lane dropped (c017d1c)"}

# Difficulty filter on MASSIVE pt-PT, the E4B: PREDICTION (written 2026-12-02 by lane `lab-wilco-massive-pt-filter-e4b`, before any model was loaded)

> Who this is for: the operator. On 27 Nov he took decision `lab-wilco-massive-pt-filter-grpo-drop` (A, drop the GRPO lane) and added "maybe a bigger model?". This lane answers that with one number. Private lab; no training.

**Reader question:** C5. **Decider:** whether a GRPO lane on MASSIVE pt-PT is queued again, on the larger model. It flips to yes only at **30 or more mixed of the 400** (the reopen threshold in the 2B lane's report). Below 30 the drop stands. Memory and time are measured and reported, but they do not decide this lane.

**What runs.** Everything is as in `docs/probes/massive-pt-filter-2026-11-27/` except the model: `mlx-community/gemma-4-e4b-it-4bit` (HF cache snapshot `475b9088…`, `model.safetensors` 5,146,800,534 B; the 2B's is 3,550,670,554 B). It is loaded once in `~/.venvs/wilco-grpo` (the `runtime.json` and `requirements.lock.txt` are copies; `pip freeze` was re-read on 2 Dec and has not changed). The scripts are copies. `sample.py` differs from the 2B's in three lines, the model id (`diff` in the report). `data/` and `screen_reward.out.json` are byte-identical to the 2B folder's: `cmp` checked them, and `build_subsets.py` re-run from the cached parquet files (sha256 values as in the 2B report) reproduced all four data files. Same prompt, same seeds (1000·j + i), t0 pass then k = 4 at temperature 0.8, top-p 1.0, 24 new tokens, same exact-match reward.

**Pre-run facts (2 Dec, tokenizer only):** prompt 362 to 398 tokens (mean 370.0), the same as the 2B's; `enable_thinking=False` leaves no `<|think|>` in the prompt. Swap in use before the load: 446 MB (`sysctl vm.swapusage`; the limit is 500 MB).

**Prediction.** Every range is derived from the 2B's committed `results.json`. Where that is the only basis, the line says so.
1. **t0 accuracy: 62% to 80%** (2B: 64.5%, 258/400). *Only basis: the 2B's number*, plus the assumption that a larger sibling is no worse. This repo has seen size not help on recap (4B/8B/14B tied), so the low end sits below the 2B's.
2. **Mixed: 8 to 30, point guess 16; always 250 to 320; never 60 to 140.** (2B: 16 / 247 / 137; 350 of 400 groups byte-identical.) *Only basis: the 2B's counts.* The 2B's errors were stable confusions, not noise. A larger model at the same temperature is, if anything, more sure of its pick, so groups stay uniform and the gain moves cases from never to always rather than into mixed. Identical-answer groups: 330 to 380.
3. **The kill fires** (mixed < 30), about 3 in 4. The drop stands.
4. **Peak memory (larger of MLX peak and `time -l` footprint): 7.5 to 10 GB**; MLX peak 4.5 to 6 GB. (2B: footprint 6.546 GB, MLX peak 3.18 GB, weights 3.55 GB.) Basis: the 2B's footprint plus the measured 1.6 GB difference in weight files. **Seconds per answer: 0.4 to 0.8** (2B: 0.314). Basis: the 2B's speed scaled by roughly 1.5 to 2.5 times the work per token. *Only basis: the 2B's numbers.* About 2,000 answers in 15 to 30 minutes.

**Stops (this lane's brief).** Swap above 500 MB before the load → no load. Peak memory past 12 GB, or swap growing past 2 GB → stop the lane. A watcher samples both during each pass and its log is committed.

**Kill clause.** Fewer than 30 mixed of 400 → the GRPO drop stands. That is a result, not a failure. More than 5% of t0 answers unparseable → the k = 4 pass is not run (same as the 2B lane).

**Mechanism.** GRPO learns only from groups whose answers differ in reward. On the 2B, 350 of 400 groups gave four byte-identical answers. A bigger model adds signal only if it is unsure on cases where the 2B was sure and wrong.
