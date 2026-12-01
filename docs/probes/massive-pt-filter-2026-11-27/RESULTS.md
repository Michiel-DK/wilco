# Difficulty filter on MASSIVE pt-PT for a GRPO run: RESULTS (2026-11-27)

> **EVIDENCE CELL:** origin `{"kind": "inbox", "url": "https://huggingface.co/blog/harness-adapters-at-scale", "label": "HF blog 'Introducing harness adapters' (20 Nov 2026): the difficulty filter before GRPO; operator inbox 23 Nov, try-later §5"}`.
> Base model `mlx-community/gemma-4-e2b-it-4bit` (model_sha `35f96acf…`, the I2 runs' base), runtime `~/.venvs/wilco-grpo`
> (Python 3.12.9, mlx 0.32.5, mlx_lm 0.32.2, mlx-lm-lora 5.10.2), one fixed English prompt listing the 60 intents with
> thinking off. Run on the 400 fixed pt-PT train cases, k = 4 at temperature 0.8 and top-p 1.0:
> **always 247 · mixed 16 · never 137 of 400.** Temperature-0 accuracy **258/400 = 64.5% (95% Wilson 59.7–69.0%)**.
> Unparseable **0 of 400** (t0) and **0 of 1,600** (k = 4). Peak memory **6.546 GB**: `time -l` peak footprint, the larger
> of the two readings; MLX's own peak counter read 3.18 GB. **0.3141 s per rollout**, which makes 3,000 rollouts about 15.7 min.
> **Kill FIRES: 16 mixed < 30.** The GRPO decider reads **no**.
>
> **Not evidence:**
> - Any comparison with a fine-tuned encoder's accuracy. MASSIVE's published pt-PT number (86.7, mT5 T2T, Table 8) comes from a
>   580M model fine-tuned on all locales. Ours is a 2B chat model prompted zero-shot. They are not set side by side here.
> - The origin's 171 of 442 (39%) mixed. It is another model (27B), another task (coding) and another sampler.
> - `dev300`: it was not sampled here and is kept for the GRPO lane.
> - Speed and memory as a benchmark. One shared laptop, one run, sampling only. They are a floor for training, not an estimate of it.

## Prediction → result → verdict

| # | prediction (scope job, before any load) | result | verdict |
|---|---|---|---|
| 1 | t0 accuracy 45–70% | 64.5% (59.7–69.0) | held |
| 2 | mixed 60–140 · always 130–240 · never 60–150 | mixed **16** · always **247** · never 137 | **refuted** on mixed and always; never held |
| 3 | the kill does not fire | fires: 16 < 30 | **refuted** |
| 4 | peak < 8 GB; < 2 s/answer; 2,000 answers < 70 min | 6.546 GB; 0.32 s (t0) / 0.31 s (k4); generation 128 s + 502 s ≈ 10.5 min | held |

**Decider line, read against the result.** Each number is set against its threshold:

| measure | threshold | result | reading |
|---|---|---|---|
| mixed cases | ≥ 30 | 16 | flips to no |
| peak memory | ≤ 10 GB | 6.546 GB | stays go |
| 3,000 rollouts | ≤ 150 min | 15.7 min | stays go |

The decider reads **no**, and the only reason is the mixed count.

**Why so few mixed.** The model answers almost deterministically even at temperature 0.8:
- In **350 of 400** groups, all four raw answers are byte-identical.
- The temperature-0 answer predicts the class: it was right on all 247 `always` cases, wrong on all 137 `never` cases, and right on 11 of the 16 `mixed` cases.
- The mixed cases break down as 4 with one right answer, 3 with two and 9 with three.

The errors are confusions between near-synonym intents, and they are stable. The most common t0 confusions:
- `general_quirky` answered as `general_greet` (8 cases)
- `calendar_query` answered as `recommendation_events` (5)
- `calendar_set` answered as `calendar_query` (4)

7 t0 answers and 32 k4 answers named an intent outside the list. They score 0 and are counted as wrong, not as unparseable.

The registered mechanism line ("a one-word label from a 2B model has less room to vary") is borne out more strongly than the scope job guessed.

**What the GRPO lane may assume.** On this prompt, sampler and set:
- Only 16 cases (4%) carry a group-relative signal at k = 4. A run on them is 16 prompts.
- At this rate, 30 mixed cases would take roughly 750 fixed train cases. That is an extrapolation and was not measured.
- Raising k or the temperature changes the design. It is not a retune of this lane, and it is the operator's call.
- Memory and time are not the obstacle for sampling.
- Training adds a reference model and a backward pass, so 6.5 GB and 0.31 s are floors.
- The trainer facts the GRPO lane must handle are in `runtime.json`: thinking is on by default for this tokenizer, and the CLI sampler defaults to top-p 0.95 and top-k 20.

**Reopen threshold.** The no can be reopened on one condition. A re-registered design (more train cases, a larger k, or another temperature, written down before it runs on train-only data) must reach **≥ 30 mixed** cases. A run on this design alone cannot reopen it.

## For an article (the operator may lift these)

> Before spending a night on RL, I checked whether my model fails these cases sometimes or always. On 400 Portuguese
> voice-assistant requests, a 2B model asked four times at temperature 0.8 gave the same answer all four times on 350 of
> them. Only 16 cases came out sometimes right, sometimes wrong, and those are the only ones GRPO can learn from. The
> filter cost ten minutes of laptop time and showed the run would have had almost nothing to learn from.

## Re-derive

```sh
P=docs/probes/massive-pt-filter-2026-11-27
~/.venvs/wilco-grpo/bin/python -I $P/sample.py --check $P/results.json      # check: ok, rc 0 (seen RED on two planted edits)
python3 -I $P/build_subsets.py <parquet dir> <out>  # byte-identical data/ (sha256s in data/README.md)
python3 -I $P/screen_reward.py $P/data           # 400/400 on all four, by construction
```

Lessons read before the run (i0, i2 v1–v4, mlx-s1): all four I2 runs are supervised fine-tunes on the CRM exam's own train
rows. None of them sampled a base model k times or used an outside dataset, so none of them decided the mixed count. I0's
note that this base model emits a thought channel is what led to the explicit `enable_thinking=False`, which was fixed before P.

## Attribution

Data: **MASSIVE** (Multilingual Amazon SLURP for Slot-filling, Intent classification and Virtual assistant Evaluation),
FitzGerald et al., "MASSIVE: A 1M-Example Multilingual Natural Language Understanding Dataset with 51 Typologically-Diverse
Languages", arXiv 2204.08582. Copyright Amazon.com Inc. or its affiliates. Licensed **CC BY 4.0**
(`https://creativecommons.org/licenses/by/4.0/`). Hugging Face dataset `AmazonScience/massive`, revision
`ff6bd8e4b27c3543e4f8fe2108f32bb95a6f8740`, pt-PT locale. Changes made: a subset of 400 train rows and 300 validation rows, picked
by the smallest sha256 of the row id; the rows themselves are unmodified (fields kept: id, utterance, intent, partition). Only
counts derived from the model's answers on those rows are reported here.
