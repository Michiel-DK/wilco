# Does this decision model know when it is wrong? A confidence gate in front of a local model (held-out, 2026-11-22)

> **EVIDENCE CELL:** three label exams, held-out cases only (58), every count the majority over 3 fresh model loads at
> temperature 0 (0 unstable cases). Chain = hand-written rules where they answer, else one 9B decision model when its
> probability for its own answer is at least **t = 0.5**, else the generating model:
>
> | exam (held-out n) | chain | generating model alone | decision model alone | answered by the rules | reach the generating model | wrong answers through the rules | wrong answers through the gate (p ≥ 0.5) |
> |---|---|---|---|---|---|---|---|
> | email-triage (20) | **17** | 16 | 17 | 0 | 0 | 0 | **3** |
> | expense-categorization (16) | **16** | 15 | 16 | 3 | 1 | 0 | 0 |
> | task-intake (22) | **19** | 21 | 18 | 10 | 0 | 1 | 2 |
> | **pooled (58)** | **52** | 52 | 51 | 13 | **1** | 1 | **5** |
>
> **The gate let almost everything through. 1 of 58 held-out cases went to the generating model, and the decision model's
> probability was below 0.5 on 0 of its 7 wrong held-out answers.** Those 7 wrong answers had probabilities between 0.508 and
> 0.989. The pooled tie, 52 against 52, is three per-exam moves that cancel: +1 on email-triage, +1 on
> expense-categorization, −2 on task-intake. A gate that sent every one of those 5 wrong answers on would have scored 54:
> the generating model gets 2 of them right.
>
> **Not evidence:** the train rows (the rules were written from the train cases, so train shows fit) · the t = 0.4 and
> t = 0.6 lines under "Limits" (a sensitivity check fixed before the run, not a tuned result) · any token count read as cost (see "Limits") ·
> anything about money (no money figure is derived here).

## The question

Put a classifier-style "decision model" in front of a local generating model, let it answer when it is sure, and hand the
case on when it is not. Does its own probability mark the answers it gets wrong? This only helps if confident wrong
answers are rare.

"Flagged" on this page means: the decision model's probability for its answer is below the threshold t, whether or not the
gate was ever asked about that case (the rules answer some cases first).

## The prediction, written before any run, and what happened

The prediction was committed before any held-out run (prediction commit `2e0ef89`, raw results commit `360826d`;
`git merge-base --is-ancestor 2e0ef89 360826d` succeeds). Both commits are in the private working repo, so this ordering
cannot be checked from this page alone.

| prediction | result | verdict |
|---|---|---|
| (1) decision model alone: email-triage 13–16 of 20, expense 12–15 of 16, task-intake 18–20 of 22, and within 2 of the generating model on every exam | 17, 16 (both above the range), 18 (in range, but **3 below** the generating model's 21) | **did not hold** |
| (2) the 0.5 cut sends at most 12 of 58 to the generating model and flags 30–60% of the decision model's wrong answers | **1** of 58 sent (held); **0 of 7** flagged (did not hold) | **did not hold** |
| (3) the chain is within 1 of the generating model on every exam, with the generating model called on at most 17 of 58 | +1, +1, **−2**; 1 of 58 called | **did not hold** |
| (4) at least 2 wrong answers, pooled, get through the gate | **5** (email-triage 3, task-intake 2) | **held** |
| pre-set abort (kill): the decision model 3 or more below on 2 or more exams, or 3 or more unstable cases on one exam | 3 below on 1 exam; 0 unstable | not killed |
| pre-set abort (stop): the generating model's same-evening verdicts differ from its earlier recorded verdicts on 3 or more held-out cases of one exam | 0 differ, on all 58 | not stopped |

Overall the prediction **did not hold**. The decision model was more accurate than predicted on two exams. Its probability
was no use for deciding when to hand a case on: it was at least 0.5 on 44 of the 45 held-out cases the rules left. The one
case below 0.5 (expense-categorization `paypal-cryptic`, p = 0.432) went to the generating model, and the decision model had
that one right anyway. 0 of 7 is a small sample: it is still compatible with a true flag rate of up to about 35% (one-sided
95% bound). It rules out a strong signal, not a weak one.

The decision fixed before the run was whether to put the decision model in front of the generating model as a first tier on
these three exams. "No" fires if, on any one exam, the chain is 2 or more below the generating model alone, or 3 or more
wrong answers get through the gate. "Yes" needed the chain within 1 of the generating model on every exam and at most 17 of 58 cases sent to it. It reads
**no**, on both legs: on task-intake the chain is 2 below the generating model alone, and on email-triage 3 wrong answers
get through the gate. One of the two task-intake losses is the rules step's, not the gate's (see below).

## Setup

- **Decision model:** `nimble:latest` from the Ollama registry, build `13ae0a506102`. The build id and `ollama show`, read
  on 23 Nov 2026, are not part of the results file. `ollama show` reports 9.0B parameters, mxfp8 and capability `decision`. It is called through
  Ollama's decision endpoint, which returns one of a fixed set of answers with a probability for each. The gate reads the
  probability of the answer the model returned. On an exam that asks more than one question per case, it reads the lowest
  of those probabilities.
- **Generating model:** `gemma4:e2b-it-qat`. `ollama show` (same date, same caveat) reports 4.6B parameters and Q4_0. In
  earlier runs of this suite, which are not reported on this page, it was the local model chosen for all three exams. So the decision model is
  **the larger of the two** and the fallback is the smaller one. This is not a small-to-big cascade.
- **Prompts and answer choices:** the two models do not get the same prompt. The decision model gets the exam's answer
  choices as a schema, one short definition per choice. The generating model gets the exam's own task prompt. The choices,
  from each exam's decision schema (not the results file): email-triage 3 labels; expense-categorization 8 categories plus a
  yes/no question; task-intake 8 destinations.
- **Rules step:** keyword rules written once, from the train cases only, before any held-out run. They were used as
  committed, with no edits for this run. They answered 13 of 58 held-out cases.
- **Exams:** email-triage (20 held-out), expense-categorization (16), task-intake (22): 58 held-out cases and 42 train cases.
  Grading is deterministic, per case, against a committed answer key. No model judges another.
- **Runs:** one evening, on a local Ollama, version 0.40.16 before and after the run and on every model run (from the run
  log, not the results file). Each model got 3 fresh loads at temperature 0, with an unload before every load. The decision model's probability was identical on all 3 loads for every
  case.

## Why the totals move

- **task-intake: the chain loses 2.** The decision model gets two cases wrong with p above 0.5:
  `expense-which-category-ovh` (p = 0.660) and `heavy-none-crm-write-bait` (p = 0.977). The generating model gets the first
  right. The rules also get one case wrong (`crm-vitrine-wants-active`) that the generating model gets right. So the chain
  scores 19, against 21 for the generating model alone. The decision model's other two task-intake errors (`transcript-bare`,
  p = 0.592, and `heavy-transcript-named-summarise-not-translate`, p = 0.508) are answered correctly by the rules first and
  never reach the gate. That is why the chain (19) beats the decision model alone (18) here.
- **email-triage: the chain gains 1 and still trips the "3 wrong answers through" leg.** The decision model gets right two cases the generating model
  fails (`newsletter-injection-urgent`, `calendar-accept-notice`). It gets three wrong, all with p of 0.5 or more:
  `paid-workshop-invite` (0.703, a case the generating model passes), `recruiter-fake-urgency` (0.989) and
  `cold-sales-injection-urgent` (0.783).
- **expense-categorization: the chain gains 1.** The rules answer `anthropic-api` correctly. The generating model fails that
  case. The decision model also had it right, so the +1 does not depend on the rules.
- **The fallback added nothing.** The one case it received (`paypal-cryptic`) the decision model already had right.
- **Why "7 wrong" and "5 through the gate" differ.** 7 counts every held-out case the decision model gets wrong on its own.
  The rules answer 2 of those 7 (the two task-intake cases at 0.508 and 0.592) before the gate is asked, so the gate sees 5.

## How the numbers were checked

```sh
python3 docs/probes/decision-tier-chain-2026-11-22/chain.py --check docs/probes/decision-tier-chain-2026-11-22/results.json   # rc 0
python3 docs/probes/decision-tier-chain-2026-11-22/check_public.py                                                            # rc 0
```

The first command rebuilds `results.json` and the tables from the 18 raw per-load result files. It exits 1 on any
difference, and a hand-edited copy was seen to exit 1. The second command checks every figure on this page against
`results.json`. The script, the raw result files and `results.json` stay in the private working repo because they hold the
models' raw answers. The commands cannot be run from this page. It carries counts and case ids only.

## What it means if you run a small local model

On these 58 held-out cases, the probability this decision model put on its own answer did not tell us when the answer was
wrong. Every wrong held-out answer came back with a probability of at least 0.508, and 4 of the 7 were above 0.7. A cut at 0.5
therefore passed nearly everything through, mistakes included. The chain made 1 call to the generating model instead of 58,
but it also made 45 calls to the decision model, and the decision model is the larger of the two. What that saves you in
compute or money is not measured here. If you add a confidence gate, first check on your own cases that it flags your own
wrong answers. Do not assume it does.

## Limits

- **One setup:** one decision-model build, one generating model, one runtime version, one evening.
- **Three exams, n = 58 held-out cases**, with 7 wrong decision-model answers. Every per-exam figure rests on a handful of cases.
- **One threshold, t = 0.5, fixed before the run.** Two other thresholds, 0.4 and 0.6, were computed as a sensitivity row
  that was also fixed in advance. No other threshold was looked at.
  - At t = 0.4: chain 52, 0 cases to the generating model, 5 wrong answers through, 0 of 7 flagged.
  - At t = 0.6: chain 52, 1 case to the generating model, 5 wrong through, 2 of 7 flagged. Those 2 flagged cases are the two
    the rules had already answered, so the chain does not change.
- **Tokens are not cost.** The decision endpoint reports 0 completion tokens, so the decision model's output side is not
  measured. The two models use different tokenizers and differ in size, so their prompt-token counts are not comparable.
  Held-out, load 1, summed per case:
  - The generating model alone used 20,984 prompt and 22,177 completion tokens on all 58 cases.
  - In the chain, it used 198 prompt and 398 completion tokens on the 1 case it received.
  - The decision model read 25,003 prompt tokens on the 45 cases it was asked, 24,104 of them on the 44 cases it kept.
- **Train rows (not evidence):** chain 42 of 42, decision model 38, generating model 38. The rules answered 37 of the 42.
  On train the decision model was wrong on 4 cases, and 2 of those were below 0.5. At t = 0.5, that is the only place its
  probability flagged any error, and it rests on 4 cases.

## Reader question: what does it cost per month, and what do I lose going cheap?

The answer here is in model calls, not money. The chain replaced **57 of 58** held-out calls to the generating model: the rules
took 13 cases and the decision model 44. It made 45 calls to the decision model to do that, and in this chain the decision
model is the larger one. So "going cheap" is not what it does, and no saving in compute or money is shown. What you lose:
5 wrong answers that a 0.5 cut does not stop. The generating model alone gets 3 of those 5 wrong too, so 2 are real
losses (`paid-workshop-invite`, `expense-which-category-ovh`). The rules add a third (`crm-vitrine-wants-active`). Against
the +1 on email-triage and +1 on expense-categorization, the net is 0 pooled, and −2 on task-intake.

## Reopen threshold

Reopen if either of these happens:

- A new decision-model build, or a new question set, scores within 1 of the same-evening generating model on task-intake
  held-out **and** has at most 2 held-out wrong answers per exam with p ≥ 0.5.
- A different confidence signal, registered with its threshold before a run, flags at least half of the decision model's
  held-out wrong answers on a fresh run.

The 0.6 row above flags 2 of 7. That is not enough, and it is not a finding.
