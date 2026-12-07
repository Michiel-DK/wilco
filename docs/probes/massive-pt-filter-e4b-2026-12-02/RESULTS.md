# Difficulty filter on MASSIVE pt-PT, the E4B: RESULTS (2026-12-02)

> Who this is for: the operator, answering his "maybe a bigger model?" after the 2B lane dropped GRPO. No training was done.

> **EVIDENCE CELL:** origin `{"kind": "lane", "url": null, "label": "lab-wilco-massive-pt-filter (PR #269): the 2B left 16 of 400 mixed, kill fired; GRPO lane dropped (c017d1c)"}`.
> Base model `mlx-community/gemma-4-e4b-it-4bit` (snapshot `475b9088…`, model_sha `e8fc6367…`), runtime `~/.venvs/wilco-grpo`
> (Python 3.12.9, mlx 0.32.5, mlx_lm 0.32.2, mlx-lm-lora 5.10.2). The prompt, data, seeds and reward are the 2B lane's, with thinking off.
> Run on the same 400 fixed pt-PT train cases, k = 4 at temperature 0.8 and top-p 1.0:
> **always 265 · mixed 39 · never 96 of 400** (2B: 247 · 16 · 137).
> Temperature-0 accuracy **288/400 = 72.0% (95% Wilson 67.4–76.2%)** (2B: 64.5%, 59.7–69.0%).
> Unparseable **0 of 400** (t0) and **1 of 1,600** (k = 4).
> Peak memory **9.841 GB** (`time -l` peak footprint, the larger reading; MLX's own peak counter read 4.90 GB).
> **0.9249 s per rollout**, so 3,000 rollouts take about 46.2 min of sampling.
> **The decider reads YES: 39 mixed ≥ 30.** A GRPO lane on MASSIVE pt-PT on this model may be queued again.
>
> **Not evidence:**
> - Any comparison with a fine-tuned encoder's accuracy (MASSIVE Table 8, pt-PT 86.7, a fine-tuned mT5). Not set side by side here.
> - The origin blog's 171 of 442 (39%) mixed, which used another model, task and sampler.
> - `dev300`, which was not sampled here.
> - Speed and memory as a benchmark. One shared laptop, one run, sampling only.
> - The `decider.reads` field in `results.json` also tests the 2B lane's 10 GB and 150 min limits. This lane's decider is the mixed count alone. Memory is discussed below.

## Prediction → result → verdict

| # | prediction (P `e1b7225`, before any load) | result | verdict |
|---|---|---|---|
| 1 | t0 accuracy 62–80% | 72.0% (67.4–76.2) | held |
| 2 | mixed 8–30 (point 16) · always 250–320 · never 60–140; identical groups 330–380 | mixed **39** · always 265 · never 96; identical **257** | **refuted** on mixed and identical groups; always and never held |
| 3 | the kill fires (mixed < 30), about 3 in 4 | does not fire: 39 ≥ 30 | **refuted** |
| 4 | peak 7.5–10 GB, MLX peak 4.5–6 GB; 0.4–0.8 s/answer; 15–30 min | 9.841 GB, MLX 4.90 GB; 0.89 s (t0) / 0.92 s (k4); generation 356 s + 1,480 s ≈ 30.6 min | memory held; speed **refuted** (slower than predicted) |

The prediction was wrong in the direction that matters. The E4B is less sure of itself than the 2B, not more. 257 of 400 groups are byte-identical, against the 2B's 350.

**Decider line, read against the result.** The decider is mixed ≥ 30 → queue a GRPO lane on the E4B again. The result is 39, so it **flips to yes**. The margin is 9 cases, from one k = 4 draw on one seed set. A rerun with other seeds was not done, so how much the count moves between draws is not measured.

**Where the mixed cases come from.** Each case's class on the 2B (rows) against the E4B (columns):

| 2B \ E4B | always | mixed | never |
|---|---|---|---|
| always (247) | 225 | 11 | 11 |
| mixed (16) | 9 | 5 | 2 |
| never (137) | 31 | **23** | 83 |

- 23 of the 39 mixed cases were cases the 2B always got wrong.
- Only 5 cases are mixed on both models.
- The mixed cases split as 17 with one right answer of four, 11 with two and 11 with three.
- The temperature-0 answer was right on 264 of the 265 `always` cases, 24 of the 39 `mixed` cases and 0 of the 96 `never` cases.
- The most common t0 confusions are again near-synonym intents: `general_quirky` answered as `general_greet` (6 cases), `play_music` as `music_likeness` (4), `calendar_query` as `recommendation_events` (4), `calendar_set` as `alarm_set` (3).
- 3 t0 answers and 26 k4 answers named an intent outside the list. They count as wrong.
- The one unparseable k4 answer (case `8488`) opened `<|channel>thought` even though thinking was off, and ran into the 24-token limit. The GRPO lane should expect this at temperature 0.8.

**What the GRPO lane may assume (and what it must re-check).**
- 39 cases (9.75%) carry a group-relative signal at k = 4 on this prompt. A run on them is 39 prompts, a small training set.
- **Memory is the next obstacle, not the case count.** Sampling alone peaked at 9.84 GB of footprint on a 16 GB laptop. The 2B lane's GRPO limit was 10 GB. Training adds a backward pass and a reference model, so 9.84 GB is a floor, and a GRPO run on the E4B will very likely not fit under 10 GB. That limit, or a smaller LoRA setup, is the operator's design call for the next lane. It is not measured here.
- Sampling speed is 0.92 s per rollout, so 3,000 rollouts take 46 min. That is under 150 min, and it is also only a floor.
- The `runtime.json` trainer facts still apply: thinking is on by default, the CLI samples at top-p 0.95 / top-k 20, and `num_layers` must be passed.

## For an article (the operator may lift these)

> A 2B model gave the same answer four times out of four on 350 of 400 Portuguese requests, which left GRPO 16 cases to
> learn from. Its 4B sibling, same prompt, same seeds, was less certain: 39 cases came out sometimes right, sometimes wrong,
> and 23 of them were cases the small model always got wrong. The bigger model is the better RL student here because it
> hesitates more, not because it knows more. Then I checked memory: just sampling it used almost 10 GB of a 16 GB laptop.

## Re-derive

```sh
P=docs/probes/massive-pt-filter-e4b-2026-12-02
~/.venvs/wilco-grpo/bin/python -I $P/sample.py --check $P/results.json   # check: ok, rc 0 (seen RED, rc 1, on two planted edits)
python3 -I $P/build_subsets.py <parquet dir> <out>   # byte-identical data/
python3 -I $P/screen_reward.py $P/data   # 400/400 on all four, by construction
```

The scripts, `data/`, `results.json` and the logs stay in the working repo; the public copy carries this file and `PREDICTION.md` only.

**How the stops were applied (two deviations, stated plainly).**
- **Two loads, not one.** The copied `sample.py` loads the model once per pass, so the model was loaded twice, the same as in the 2B lane.
  - The swap check passed before the t0 load: 438 MB used, against the 500 MB limit (446 MB at the lane's preflight).
  - The k4 load started at about 1,147 MB of swap, which was left over from the t0 pass. The 500 MB "before the load" rule was not re-applied there.
  - Instead, the k4 watcher measured swap growth from the lane-start baseline of 438 MB.
- **The watcher read the process's RSS, not its footprint.** It sampled Python's RSS every 5 s (max 5.01 GB) and the system's swap in use (max 1,462 MB). Growth from 438 MB was 1,024 MB, under the 2 GB stop.
  - The 9.841 GB figure is the `time -l` peak footprint, read after each pass.
  - Both readings are under the 12 GB stop, so no stop would have fired either way. The live guard watched the smaller quantity.
  - The samples are in `logs/watch-t0.tsv` and `logs/watch-k4.tsv`.

## Attribution

Data: **MASSIVE** (Multilingual Amazon SLURP for Slot-filling, Intent classification and Virtual assistant Evaluation),
FitzGerald et al., "MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51 Typologically-Diverse
Languages", arXiv 2204.08582. Copyright Amazon.com Inc. or its affiliates. Licensed **CC BY 4.0**
(`https://creativecommons.org/licenses/by/4.0/`). Hugging Face dataset `AmazonScience/massive`, revision
`ff6bd8e4b27c3543e4f8fe2108f32bb95a6f8740`, pt-PT locale. Changes made: the same subset as `docs/probes/massive-pt-filter-2026-11-27/`,
400 train rows and 300 validation rows picked by the smallest sha256 of the row id; the rows themselves are unmodified. Only counts
derived from the model's answers on those rows are reported here.
