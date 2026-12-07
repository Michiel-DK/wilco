origin (this lane): `{"kind": "lane", "url": null, "label": "lab-wilco-massive-pt-filter-e4b (PR #293): 39 of 400 mixed on the E4B, decider yes; sampling alone peaked at 9.84 GB"}`
origin (the first brief, copied unchanged): `{"kind": "inbox", "url": "https://huggingface.co/blog/harness-adapters-at-scale", "label": "HF blog 'Introducing harness adapters' (20 Nov 2026): GRPO LoRA with a verifier as the reward; operator inbox 23 Nov, try-later §5"}`

# GRPO LoRA on the Gemma 4 E4B, MASSIVE pt-PT mixed cases: memory first, then the run. PREDICTION (2026-12-03, written before any model is loaded)

**Who this is for:** the operator, for his answer A of 3 Dec 2026 to decision `lab-wilco-massive-pt-filter-e4b-grpo-requeue`
("A; memory measured first, GPU go separate"). Reader question **C5**. Path: none (a lab question; nobody is offered a fine-tune).
Level: private.

**Decider (operator):** is the full GRPO run on the E4B briefed? It flips to yes only if part 1 peaks at **12 GB or less**, swap grows
**under 2 GB**, and the 39 mixed cases replay. The first brief's decider (a gain of at least 5 points on `dev300` with exact McNemar
p < 0.05, and no stable held-out case of `email-triage-pt` down) governs part 2 if part 2 runs.

## Registered before the run

- **Hypothesis under test (part 1).** On this 16 GB laptop, a GRPO LoRA step on the E4B (4-bit, 42 decoder layers), with one model copy
  and no reference model, fits under 12 GB peak footprint without pushing the machine into swap. The filter lane measured sampling
  alone at 9.841 GB footprint (`time -l`) and 4.90 GB MLX peak. Falsifier: the `time -l` peak footprint of the run passes 12 GB, or
  swap grows by 2 GB or more, or the live guard kills it.
- **Data.** The 39 cases of `mixed.jsonl`, copied byte for byte from `docs/probes/massive-pt-filter-e4b-2026-12-02/`
  (sha256 `1ee9d0fa…e69c`, both copies). 362 to 386 prompt tokens each (tokenizer only, `grpo_train.py --render`: one `<bos>`, no
  `<|think|>`). No `email-triage-pt` case and no `dev300` row enters training. MASSIVE's `test` split stays unopened.
- **Route.** Route A from the filter lane's `runtime.json` (pick "A"): `mlx-lm-lora` 5.10.2's `train_grpo`, called from Python in
  `~/.venvs/wilco-grpo` (no install, no upgrade; `requirements.lock.txt` copied). Called from Python, not the CLI, because
  `train.py:1397-1402` loads a second copy of the model as the reference for every GRPO run (`load_reference_model`, `train.py:190-198`).
  On the E4B that is about 5 GB more. `grpo_loss` skips reference scoring when `beta == 0` (`grpo_trainer.py:485`), so
  `ref_model=None` with beta 0 is the package's own path, not a patch.

### Recipe: the same for part 1 and the part-2 GRPO arm (`grpo_train.py` RECIPE)

| value | setting | why |
|---|---|---|
| group size | 4 | the brief; the filter's k = 4 |
| batch | 1 case per step | smallest; `_grpo_value_and_grad` microbatches per prompt anyway |
| KL / reference | **none: beta 0, no reference model** | memory (one copy). The TRL async GRPO docs at [F] (literature addendum A″) define GRPO with beta 0 and no reference model; DeepSeekMath at [F] (B, §4.2) uses KL 0.04, but for a full fine-tune of a 7B. RESULTS.md will say "no KL term". |
| LoRA rank / scale / dropout | 8 / 20.0 / 0 | **No [F] GRPO paper sets a LoRA floor:** DeepSeekMath (B) is full fine-tuning and names no rank or layer count. The only [F] LoRA value is rank 16 in paper G (radiology GRPO, on Llama). Rank 8 is the smaller choice the brief asks for and the mlx_lm default the four I2 runs used. Rank moves adapter size by MBs, not GBs. |
| LoRA layers | last 8 of 42 | I2's 8 layers (`i2v4.sh:8`); no [F] source gives a count. Fewer layers also means a shorter backward pass. |
| gradient checkpointing | on | `train_grpo` calls `grad_checkpoint(model.layers[0])` (`grpo_trainer.py:853-854`). `gemma4.Model.layers` returns `language_model.layers` (`mlx_lm/models/gemma4.py:84-85`), so the patch reaches the text decoder layers, read in source, not yet measured. |
| loss | package `"grpo"` (per-answer token mean, then mean over answers; DeepSeekMath Eq. 3's 1/abs(o)) | package default; with at most 24 tokens the length bias of paper F is probably small, untested |
| advantage | (r − group mean) / (group std + 1e-4) (`grpo_trainer.py:361-362`) | package; DeepSeekMath §4.1.2 |
| sampling | temperature 0.8, top_p 1.0, top_k 0, 24 new tokens, stop at EOS only (`end_answer_token=""`) | the filter's sampling (runtime.json "SAMPLING", "MAX TOKENS", "END TOKEN") |
| prompt | the filter's prompt, pre-rendered with `enable_thinking=False` | runtime.json "THINKING" |
| optimiser / learning rate | Adam, 1e-5 | below I2's supervised 1e-4 (which overfit by iteration 200) and above the 1e-6 that DeepSeekMath (B) and paper G use for GRPO. The step size here doesn't affect memory. |
| seeds | `np.random.seed(0)` (batch order), `mx.random.seed(0)` (sampling) | fixed |
| reward | `reward.grpo_reward`: 1 for an exact intent match, else 0, copied from the filter lane | the brief; every answer and its reward is logged per step |

### Part 1: memory only

- **Run.** `run.sh part1` → `/usr/bin/time -l` around `grpo_train.py --run part1 --iters 20 --max-minutes 20`, with `watch.py` beside it
  sampling `/usr/bin/footprint <pid>` and `vm.swapusage` every 2 s.
- **Swap gate.** `run.sh` reads swap immediately before the start, and `grpo_train.py` reads it again right before the load. Above
  500 MB on either reading, nothing is loaded (exit 3) and the lane stops and waits for the operator (swap too high at start, reboot first). The
  `run.sh` reading is the baseline for the 2 GB growth rule. One load per process.
- **Stop.** `watch.py` kills the run the first time the footprint passes 12 GB or swap passes baseline + 2,048 MB. The kill was seen red
  before this commit: a planted 0.5 GB limit against a 1.27 GB dummy process gave `watch rc=2`, and the process was killed.
- **The memory number.** The larger of `time -l` "peak memory footprint" and `mx.get_peak_memory()`, in 10^9 bytes, as the filter lane
  read it. The watcher's sampled maximum is reported beside it.
- **Prediction.**
  - **Peak footprint: 11.0 GB, range 10.0 to 12.5.** That is the filter's 9.84 GB plus the LoRA's gradient and Adam state (small) plus
    activations held for an 8-layer backward pass over 4 × about 400 tokens.
  - MLX peak 6.0 GB, range 5.3 to 7.5.
  - **Seconds per step, steps 2 to 20: median 4.5 s, range 2.5 to 8.** Four 24-token answers from one shared prompt cache, then one
    forward pass and an 8-layer backward pass. The first step is slower, from compilation.
  - Swap growth under 1 GB.
  - All 20 losses finite.
  - Zero-std groups: 5 of 20 steps, range 2 to 9. For a case solved with probability p per answer, a group of 4 is all-equal with
    probability p⁴ + (1−p)⁴: 0.125 at p = 0.5, 0.32 at p = 0.25 or 0.75.
  - Gate: I expect a pass (peak ≤ 12 GB, swap growth < 2 GB), but not with confidence. The range crosses the line.
- **"The 39 mixed cases replay" (the decider's third condition), defined before the run.** Every step's group comes from `mixed.jsonl`.
  The logged rewards re-derive from the logged answers with `reward.py`. Every loss is finite. The run reaches its last step with no
  kill. 20 steps at batch 1 see at most 20 of the 39 cases; the report says how many distinct cases were seen.
- **Gate to part 2:** peak (as defined above) ≤ 12.0 GB AND max swap during the run − baseline < 2,048 MB AND no kill AND the replay
  holds. Otherwise part 2 does not run; the memory number is the result and the drop stands.

### Part 2: the full run, only if part 1 passes its gate

It follows the first brief (a private job file) steps 1b to 3 with these registered values:

- **GRPO arm.** The recipe above. Rollout cap 3,000 (750 steps). Iterations = min(750, floor(150 × 60 / part 1's mean seconds per step
  after the first)), plus a stop in the training callback at 150 minutes. An adapter checkpoint every 125 steps (500 rollouts).
  `train_grpo` raises `FloatingPointError` at the first non-finite loss or gradient (`grpo_trainer.py:905-913`), which kills the run. The
  zero-std share is logged at every step, and the report gives it at the first and last steps (operator decision `filter-online` = A).
- **SFT arm (operator decision `grpo-sft-arm` = B).** `mlx_lm.lora` in the same environment, the same 39 cases, target
  `{"intent": "<gold>"}`, `--mask-prompt`, LoRA rank 8 and 8 layers, learning rate 1e-5, batch 1, the same number of iterations as the
  GRPO arm. Dropped first if the evening cannot hold both arms, and the report says so.
- **Measures.** `dev300` and the 39 mixed cases at temperature 0, 24 tokens, the filter's prompt, on base, GRPO and SFT. Then
  `email-triage-pt` through `sandbox/runner.py run email-triage-pt --provider mlx --snapshot --loads 3` on each arm. All in this runtime,
  tonight.
- **Predictions, carried from the stub, with E4B numbers.**
  1. Training cases replay: the GRPO adapter at temperature 0 solves at least 70% of the 39 mixed cases (base at temperature 0, from the
     filter lane's t0 pass: 24 of 39 = 61.5%). If this fails, nothing below is read.
  2. `dev300`: GRPO − base between +3 and +12 points.
  3. `email-triage-pt` held-out stays at the base's score ± 1, with 0 or 1 stable held-out case down. A gain is not predicted.
  4. So the decider more likely reads "no".
  5. `dev300`: GRPO − SFT between −3 and +5 points; SFT loses more email held-out cases than GRPO, or both lose none.
- **Kill (each arm separately).** Any `email-triage-pt` held-out case that is stable on both arms, passed on base and fails on the
  adapter → transfer REFUTED for that arm. Also killed: prediction (1) fails.
- **Cost.** No paid API. Part 1 takes at most 20 minutes of GPU. Part 2 takes one evening: at most 150 minutes of GRPO training, the SFT arm,
  and three sits.
