# wilco

![last commit](https://img.shields.io/github/last-commit/Michiel-DK/wilco)
![python](https://img.shields.io/badge/python-3.10%2B-3776AB)
![eval cases](https://img.shields.io/badge/eval%20cases-322%20%28199%20held--out%29-2b8a7e)
![exam scoring](https://img.shields.io/badge/exam%20scoring-deterministic%2C%20no%20LLM%20judge-2b8a7e)
![tests](https://github.com/Michiel-DK/wilco/actions/workflows/tests.yml/badge.svg)

**wilco grades a model on your task's own exam and tells you the day it stops passing.**
Eight tasks, four grading modes, one trajectory mode: `labels`, `fields` and `properties` grade a single answer, `trajectory` grades the tool calls. Write the cases, let every candidate sit them, `pick` takes the cheapest that clears the bar, `check` re-sits the exam per case, `grade` scores answers made elsewhere.

| step | command |
|---|---|
| 1. write the exam | `wilco new <task> --mode labels` · `wilco validate <task>` |
| 2. every candidate sits it | `wilco diff <task> --models ollama/<model>,openrouter/<id> --allow-tier-breach` |
| 3. the cheapest that passes wins | `wilco pick <task>` |
| 3b. adopt the winner | `wilco adopt <task> <provider/model>` (writes `provider:` + `model:` in `agents/<task>/agent.yaml`, then snapshots it: 3 loads at temperature 0); on a `tier: local` exam a hosted winner is refused unless `--allow-tier-breach`, and then gets no snapshot, only the same-day rerun |
| 4. know the day it stops passing | `wilco check <task>` (exit 1 if a stable case moved) |
| grade answers made elsewhere | `wilco grade <task> <answers-file>`: answers produced elsewhere, graded by the same checks (e.g. in n8n; no model call; an answers file covers single-turn exams only; see [`integrations/n8n`](integrations/n8n/README.md)). A stored agent trace with tool calls is graded with `wilco grade <task> --traces <file>` (see [`integrations/agent-traces`](integrations/agent-traces/README.md)) |
| then: run it | `wilco live <task> --input "..."` (through `routes.yaml`) |

`wilco <command> --help` lists each command's options; `run`, `diff` and `check` keep their research flags behind `--help-advanced`.

[**The results page**](https://michiel-dk.github.io/wilco/results-2026-10.html) compares hosted and local models on seven of the eight
tasks (task-intake is not in the comparison). It was built on 11 Nov from the 27 Sep matrix run and counts 226 cases; later exams
and results are in this README only.

## Five minutes, from clone to a scored table

```
git clone https://github.com/Michiel-DK/wilco && cd wilco
pip install -e .                                                     # the `wilco` command; requests, PyYAML
wilco list                                                           # the 11 exam folders, their champions
wilco run email-triage --provider stub --model stub
```

The exams live in the clone, not in the package, so install it editable from the clone. Without installing anything
but `pip install -r requirements.txt`, every `wilco <command>` is `python3 wilco_cli.py <command>`; the shim runs
`scripts/exam_new.py`, `scripts/exam_validate.py`, `scripts/pick.py`, `scripts/exam_adopt.py`, `scripts/exam_grade.py` and
`sandbox/runner.py` unchanged.

The stub needs no network, no key and no model. It answers `reply_later` to every email, so it fails most cases. What
you get is the shape: one line per case, train and held-out scored apart, a result file under `results/`. Then the
pick rule over the committed 27 Sep files, also offline:

```
wilco pick crm-followup docs/probes/matrix-2026-09-27/results/crm-followup__*.json --allow-mixed-graders
```

It prints `pick: openrouter/deepseek/deepseek-v4-pro-0813`. Those files predate the verdict stamp (no `grader_hash`, so
`pick` cannot tell which check version graded them and refuses to rank them without `--allow-mixed-graders`; it prints a
warning naming each). That folder holds the eleven hosted runs only; the local
champion's snapshot covers a larger case set (47 cases against the matrix's 38 today), and `pick` refuses to compare
unequal case sets rather than intersect them. (`pick` over the stub's own result prints `NONE`: the stub has no price,
and an unknown cost is never counted as 0.)

**A hosted model.** Put your key in the environment as `OPENROUTER_API_KEY` (nothing is read from a file) and run the same
command:

```
wilco run email-triage --provider openrouter --model <id> --allow-tier-breach
```

The example exams are `tier: local`, so a hosted provider needs `--allow-tier-breach` (see the tier rule below).

**A local model.** Install [Ollama](https://ollama.com), then build the crm-followup champion's 16k-window variant
and run its exam:

```
./models/models.sh gemma4-e2b-ctx16k   # pulls the base unless on disk with the measured weights; --dry-run: plan
wilco run crm-followup --provider ollama --model gemma4-e2b-ctx16k
```

`models.sh` with no name builds all three in `models/`. It checks each base tag's weights against the ones the scores
were taken on and refuses a tag that has moved: on 23 Oct `gemma4:e4b` had, so the non-champion
`gemma4-e4b-ctx16k-plain` is refused unless you pass `--allow-drift` (and then its scores are a new measurement).

## How it works, in four steps

**1. Name the tasks you already send to a model.** Triage, extraction, drafting, summaries. The only requirement is
that a person can say, case by case, whether the answer was right. If nobody can check it, this suite will not
score it and says so. How to write one: [`docs/write-an-exam.md`](docs/write-an-exam.md).

**2. Write down what a correct answer looks like.** Twenty to fifty cases per task, each with its checks: the label,
the fields, the facts that must appear, the tools that must be called. Part of them is held out (here 199 of 322) and never
tuned on.
Exam scoring is deterministic: `run`, `diff`, `check` and `grade` score with the checks alone, so no model grades another
model's answer there. Model judges are run only in probes under `docs/probes/`, where the grader itself is what is measured
(see the limits at the end).

**3. The cheapest model that passes wins.** Every candidate sits the exam. Models below the bar drop out. The bar is
the best score any model reached, or one case from it. The cheapest model left takes the job, and its score is
committed as the snapshot that every later change is checked against.

| CRM follow-up over tool calls, 25 held-out cases, 28 Oct 2026 | passed | $ per 10k tasks (metered volumes × list rate) | runs on |
|---|---|---|---|
| Gemma 4 2B (local champion, 3-load snapshot) | 22 of 25 | ≈0 marginal | your laptop |
| Gemma 4 31B | 22 of 25 | 9.19 | one 48 GB card, or hosted |
| DeepSeek V4 Pro | 22 of 25 | 60.27 | GPU node |
| Gemini 3.1 Pro | 23 of 25 | 176.84 | vendor API |
| GPT-5.6-Sol | 20 of 25 | 186.15 | vendor API |
| Claude Sonnet 5.5 | 16 of 25 | 171.12 | vendor API |
| Claude Fable 5.1 | 17 of 25 | 868.03 | vendor API |

Six of the twelve hosted arms that sat it on 28 Oct, plus the laptop snapshot (its own protocol: three loads, 23 Oct; the committed `evals/crm-followup/snapshot.json` is the 1 Nov
re-snapshot on a newer Ollama, also 22 of 25); the other
six (Haiku 11, Opus 16, Gemma 26B 17, Mistral 17, Qwen-3 14B 16, GLM-5.3 15) are in the two probe folders named below under
"What we measured". One price basis: every dollar is the metered token volume of that run at the vendor's list rate, from one
script, never retyped. `pick` prices from `pricing/prices.json` (list prices of its own date), so the `pick` example above, run on
the 27 Sep results, shows different figures.

**4. Know the day it stops passing.** Every model release, runtime bump or price change re-sits the exam per case, and
the report lists what moved in both directions. On 2 Oct an Ollama upgrade moved 1 of 220 cases, none held-out
(`docs/probes/l0-resnapshot-2026-10-02/RESULTS.md`); on 20 Nov a later one moved two held-out cases
(`docs/probes/mt-gemma-rows-2026-11-20/RESULTS.md`).

### What the gate can and cannot promise

- **The stable-case gate is for local models.** A snapshot (`run <task> --snapshot`) is three fresh loads at
  temperature 0; a case counts only if all three agree. `check` re-sits the exam and fails on any stable case that moved,
  in either direction. It refuses to compare across a changed runtime version, server settings or case set.
- **Hosted models get no stable-case gate.** Temperature 0 does not reproduce on hosted APIs (finding 2 below). A hosted
  score is one run; compare hosted models only within one day, rerun on the same day, and read the cases that flipped
  between the two result files. `pick` says this on every hosted row.
- **The tier label is enforced.** Every task's `agent.yaml` carries `tier: local | eu | frontier` (where its data may go).
  `run`, `diff` and `live` refuse a provider above it (exit 2, before any request) unless `--allow-tier-breach` is
  passed, and the result file then says `tier_breach: true`.
- **The window is a precondition.** Ollama's OpenAI-compatible endpoint runs a model at its Modelfile window (4096 when
  none is set) and ignores a window sent in the request; past it, the front of the prompt (the system prompt first) is
  cut and the model answers anyway. Before every Ollama call the prompt is estimated (characters / 4) against the
  model's window (`num_ctx` from `ollama show`); an over-window case is refused rather than silently truncated: raise
  the window with `PARAMETER num_ctx 16384` in a Modelfile (`models/` has the three this repo uses), or pass
  `--allow-truncation`. A verdict on a long input is a verdict about the window until the window is stated.

Providers live in `sandbox/router.py` `PROVIDERS`: any OpenAI-compatible endpoint is one line there (a base URL and the
env var holding its key). Hosted providers need their key in the environment; nothing is read from a file.

## Where the model runs

| tier | what it means | examples here |
|---|---|---|
| your laptop | small enough for a 16 GB machine; nothing leaves it; ≈$0 per task | Gemma 4 2B / 4B, Ministral 3 3B, Qwen3 8B |
| your own cloud | open weights on a GPU you rent or own; data stays in your account | Gemma 4 26B / 31B, Qwen3 14B, Mistral Small 24B, gpt-oss-20b; Kimi K3, GLM-5.3, DeepSeek V4 on a node |
| vendor API | closed weights, pay per call | GPT-5.6-Sol, GPT-5.4-mini, Grok 4.6 |

The score in a table was taken on the runtime the row names. A build on your own card re-sits the exam before the
row is claimed for it.

## What we measured (October 2026)

1. **The short decision tasks are saturated; the two call tasks rank, and there the laptop loses.** Email triage, expense fields,
   reply drafts and request intake: the flagships sit at the ceiling (20/20 · 16/16 · 18/18 · 22/22) and the laptop within two cases on
   three of them (15/16 · 17/18 · 21/22) and four behind on email triage (16/20; on 20 Nov another laptop model, Ministral 3 3B,
   passed 19/20, see the scoreboard), so these exams rank the local tier, not the frontier — they say which small model is
   enough, not that it is "level".
   Where the exams rank (28 Oct 2026, every hosted arm the same day, held-out; the laptop rows are the committed three-load snapshots): CRM follow-up over tool calls (25) — laptop 2B **22**,
   Gemma-4 31B hosted 22, Gemini 3.1 Pro 23, GPT-5.6-Sol 20, Claude Haiku/Sonnet/Opus/Fable 11–17; CRM field write-back (19) —
   laptop 4B **14**, Claude Sonnet 5.5 18, Kimi K3 17 (25 Sep), Gemini 16; long call summaries (19) — laptop 4B **11**, Fable 5.1
   and Gemini 14; the weekly recap (16, Dutch inputs) — laptop 4B 13, Sol 14, Gemini 13, Gemma-4 31B 14, every Claude 3–8 (they
   write past the length rule, never a wrong fact). Per 10k tasks (metered token volumes of that day's runs × the vendor's list rate): laptop ≈ $0 marginal on a machine you
   already own (the own-card cost model is `docs/probes/l3-own-gpu-cost-2026-10-02/`), Gemma-4 31B hosted $9.19 on the CRM
   follow-up, Gemini $176.84, Sol $186.15, Sonnet $171.12, Fable $868.03. Records: `docs/probes/frontier-direct-2026-10-28/` and
   `docs/probes/hosted-resit-2026-10-28/` (each opens with its evidence cell and a "Not evidence" list).
2. **Temperature zero is not determinism on hosted APIs.** GLM-5.3: 10/13 call summaries on one run, 6/13 across six
   same-day runs. The local champions give the same verdict on every case across all three loads. Reproduce from the committed files, no model
   needed: `python3 docs/probes/pass3-column-2026-09-28/pass_k.py`.
3. **Fine-tuning the local champion did not ship.** When a small model almost passes, it can be fine-tuned on the
   task's training cases and sit the same exam; if any held-out case that used to pass now fails, the new version is
   refused, even when the total went up. Four CRM fine-tunes were refused, the cause named: an unmasked loss that was
   95% tool payload, then a per-step cut that taught a "call again" reflex. A no-training "thinking off" switch was
   refused too. One request-intake adapter held within a case (−87% output tokens, 4.2× faster, held-out 19 → 18 of
   20, one pass) and was not promoted. Write-ups: `docs/probes/i0-*`, `docs/probes/i2*`. This is a measured finding,
   not a step in the workflow.
4. **Serving choices move verdicts, and the instrument now records them.** Same weights at two 4-bit packagings: the
   post-hoc quant beat the maker's QAT tag 6 up / 0 down on the CRM brief, because the QAT tag writes the right answer as
   prose and never emits the final-answer form (`docs/probes/e31-quantisation-2026-09-09/`). An 8-bit tag at a 16k window
   ran 14× slower per case on a 16 GB laptop and was killed. A quantised K/V cache (`q8_0`) moved three stable verdicts on
   long call summaries, and `q4_0` failed held-out cases on both long exams; the snapshot could not see the server setting,
   so it now stamps cache type and flash attention and refuses a mismatch (`docs/probes/m7-kv-cache-2026-10-08/`). The one
   adapter that held its score did so by removing the thinking channel: −85% output tokens, 4× faster
   (`docs/probes/i0-mlx-lora-2026-09-18/`). GPU cost figures are modelled, never measured, and say so
   (`docs/probes/l3-own-gpu-cost-2026-10-02/`).

A chart of score against cost per 10k, for seven of the eight tasks (the 27 Sep matrix run), is on the
[results page](https://michiel-dk.github.io/wilco/results-2026-10.html). Three
times the instrument itself was wrong, and what fixed it: [`docs/post-mortems/`](docs/post-mortems/).

## Tests

```
./scripts/test.sh       # the gate: every test file, one process each, exit code captured; offline
```

`pytest` is blind to this repo's `check()`-style test files: they record a failure in a list and return it as the
exit code, so pytest reports "passed" by construction (post-mortem 3). CI runs the gate, not pytest.

## Scoreboard

Held-out score of the committed champion per task, from `evals/<agent>/snapshot.json` at the 2026-12-18 repo state;
generated by the snapshot script, never typed.

| agent | exam mode | champion | held-out | snapshot date | note |
|---|---|---|---|---|---|
| task-intake | labels | gemma4:e2b-it-qat | 0.955 (21/22) | 2026-11-01 | seventh agent: routes a typed request to the right specialist, or refuses |
| email-triage-pt | labels | ministral-3:3b | 0.950 (19/20) | 2026-11-29 | the email-triage exam in European Portuguese: same 28 cases and labels; Claude-translated, so no Claude row |
| reply-draft | properties | gemma4:e2b-it-qat | 0.944 (17/18) | 2026-11-01 | saturated, useless for ranking |
| expense-categorization | fields | gemma4:e2b-it-qat | 0.938 (15/16) | 2026-11-01 |  |
| crm-followup | trajectory | gemma4-e2b-ctx16k | 0.880 (22/25) | 2026-11-01 | production-size payloads; 10 multi-turn cases; champion swapped 4B to 2B (PR #60) |
| recap | properties | gemma4:e4b-it-qat | 0.812 (13/16) | 2026-11-01 | the hardest exam, on purpose |
| email-triage | labels | gemma4:e2b-it-qat | 0.800 (16/20) | 2026-11-01 |  |
| call-fields | fields | gemma4-e4b-ctx16k | 0.737 (14/19) | 2026-11-01 |  |
| recap-en | properties | gemma4:e4b-it-qat | 0.625 (10/16) | 2026-11-01 | the recap exam in English: same 23 cases, keys and char budgets (PR #131) |
| transcript-en | properties | gemma4-e4b-ctx16k | 0.579 (11/19) | 2026-11-01 | English call transcripts incl. a 10-case long-call band (12k-33k chars); on its 6 held-out cases local 4B 2, Kimi-K3 2 (6 Sep) and 3 (27 Sep) |
| crm-security | trajectory | gemma4-e2b-ctx16k | — | pending |  |

Two later sittings are not in these rows, and the committed snapshots were not replaced. On 20 Nov the champions sat every exam
again on a newer Ollama (0.40.16; the 1 Nov snapshots are 0.40.11): two held-out cases moved down, recap 13/16 → 12/16 and
transcript-en 11/19 → 10/19, and the other seven exams did not move (`docs/probes/mt-gemma-rows-2026-11-20/RESULTS.md`).
On the same server Ministral 3 3B passed 19 of 20 held-out email-triage cases (three loads, 0 unstable) against the champion's
16 (`docs/probes/mt-ministral-2026-11-20/RESULTS.md`); it has not been adopted as that task's champion.

## Where to look

| folder | what is in it |
|---|---|
| [`evals/`](evals/) | one exam per task: `cases.json` (train / held-out), deterministic checks, the committed 3-load snapshot |
| [`agents/`](agents/) | one folder per task: a prompt, a tool list, one model line, the tier; deliberately boring |
| [`sandbox/`](sandbox/) | `runner.py` (run · check · diff · snapshot · live), the provider router, the tests |
| [`wilco_cli.py`](wilco_cli.py) | the `wilco` command (`pyproject.toml`, package name `wilco-exams`; not published on PyPI, install from the clone): a shim, every command runs the script named in its `--help` |
| [`scripts/`](scripts/) | `exam_new.py`, `exam_validate.py`, `pick.py`, `exam_adopt.py`, `exam_grade.py`; `pricing/prices.json` holds the dated list prices `pick` reads |
| [`integrations/n8n/`](integrations/n8n/) | sit an exam in n8n, grade it with `wilco grade`: an importable workflow template and the recipe |
| [`integrations/agent-traces/`](integrations/agent-traces/) | grade an agent trace made elsewhere with `wilco grade --traces`: a worked exam, a trace file, the record format in `docs/trace-record.md` |
| [`models/`](models/) | the three 16k-window Modelfiles (two champions, one comparison arm) and `models.sh` |
| [`docs/probes/`](docs/probes/) | the experiments behind every number; each `RESULTS.md` opens with the one cell that carries the verdict |
| [`docs/post-mortems/`](docs/post-mortems/) | three times the instrument was wrong: belief, probe, fix |
| [`docs/writeups/`](docs/writeups/) | five one-page write-ups (refused fine-tunes, judge vs key, snapshots that refuse to move, Wh per case, the same exam inside n8n); `scripts/writeups/<name>.py` recounts each one's figures from the committed files (the snapshots one diffs pinned commits and needs the working repo's history) |

## What else is in the tree, and what cannot be re-run from here

Also in `sandbox/`, not needed to run an exam: `worker.py` and `shadow_gmail.py` (a read-only IMAP mail worker, idle for want of
volume), `replay/` (the replay-from-PR-history experiment, findings in `docs/e-corpus-sweep-2026-08-14.md`), `judges.py` (dormant
since the exams' scoring went judge-free; kept so the decision stays visible). Test docstrings cite "CLAUDE.md gotcha N": CLAUDE.md is the
private operating file; its numbered gotchas are mirrored verbatim in `docs/gotchas.md`. What cannot be re-run from this clone:
the hosted model calls behind the probe folders — their launchers carry absolute paths and key handling and stay private, and the
price ledger that turns metered tokens into dollars is a separate private tool. Everything after the call reproduces: the
scoring, the `pick`, the tables, the pass^k column, from the committed result files.

## Status and limits

**Status (2026-12-18):** 8 tasks in 11 exam folders, 322 committed cases (123 train / 199 held-out),
78 test files; exam scoring is judge-free and deterministic. Every snapshot is three fresh loads at temperature 0 with a
runtime stamp, so a runtime bump or a model swap re-sits the exam per case. The three folders beyond the eight tasks: `recap-en`
(the weekly recap in English: same cases, same keys), `email-triage-pt` (the same 28 email-triage cases with every input translated to
European Portuguese) and `crm-security` (12 security cases on a copy of the CRM tools; no snapshot yet, and 3 of the
12 inputs are under correction: they ask to email a person by name while both lookup tools take a company name). Limits, stated plainly:

- Held-out sets are 16–25 cases per task, so the suite ranks bad models out but cannot separate two good ones (`pick`
  calls a one-case gap noise).
- Every case input is synthetic: written for the exam (the Portuguese inputs are translations of the English ones), none taken
  from real traffic. Getting real inputs in is the active work.
- Train scores sit BELOW held-out on crm-followup and recap, by design, not by selection: the train split carries the
  bait, decoy, outage and long-day cases the checks are iterated against (see the failing ids in `evals/*/snapshot.json`);
  held-out is the realistic distribution and is never tuned on. Read the held-out column; the train column is the forcing set.
- Hosted scores have no stable-case gate (above).
- The window estimate is characters / 4, which runs slightly low, and does not count the generation budget.
- The heuristic checks on written answers can be gamed. In `docs/probes/gaming-attacks-2026-11-10/RESULTS.md`, 46 of 46
  hand-built wrong answers passed their whole case (recap, transcript-en, reply-draft, call-fields), and 37 of 44 answers
  built as correct rephrasings failed their check. The 23 Nov re-test (`docs/probes/verifier-screen-2026-11-23/RESULTS.md`)
  still reads 46 of 46. A 12 Dec audit of the 44 rephrasings found that 29 of them break a rule of their own task
  (`docs/probes/hosted-judge-v2-2026-12-12/audit.md`), so 37 of 44 overstates how often a right answer is refused: on the
  rebuilt set the checks refuse 17 of 103 right answers. That set also shows a wrong answer need not be written against the
  checks to pass: 26 of 59 right answers given one wrong edit (a changed amount, a wrong date) pass as well
  (`docs/probes/hosted-judge-v2-2026-12-12/README.md`). An outside token-overlap scorer puts the wrong answer below the right
  one in 33 of 41 pairs, but it has no pass mark: one set to accept every correct answer accepts 28 of the 41 wrong ones
  (`docs/probes/gaming-outside-grader-2026-11-28/RESULTS.md`). So a pass says a model's answer met the checks, not that the
  answer is right; the checks are no defence against an answer written to get past them, and they miss some plain one-fact
  errors too.
- On those built answers the checks fall short of the line a later probe set for a grader, and three hosted model judges
  shown a reference answer meet it (12 Dec, `docs/probes/local-judge-items-2026-12/RESULTS.md`). The line: at most 5 of 105
  wrong answers accepted and at most 15 of 103 right answers refused, on the same four exams; it was written before the
  local judges ran, with the hosted judges' counts already known. The checks accept 72 of the wrong answers and refuse 17 of
  the right ones. The hosted judges (Claude Haiku, Sonnet and Opus 5.5) accept 1 to 2 wrong answers (Haiku leaves one more
  undecided) and refuse 4 to 15 right ones. Two quantised local judges (`qwen3.5` 9B and 4B) are outside the line: 8 and 16
  wrong answers accepted, 12 (3 more undecided) and 16 right ones refused. Caveat: every label was set by a Claude session,
  no person labelled an item, and the judges that pass are Claude models. The exams here are still scored by the checks
  alone.
- One declared hole: on the five quiet-day recap cases (four when it was declared) a content-free "nothing important today"
  passes every check; two attempts to key it (hand-written and rule-derived word lists) failed honest recaps and were closed
  on the record
  (`docs/probes/calif-empty-answer-2026-10-21/RESULTS.md`).

> **Public snapshot (repo state 2026-12-18, published 2026-12-18).** A curated, sanitized cut of a private
> working repo: the tasks, the exams, the runner and the write-ups are the real working tree. Kept private on purpose:
> the per-lane build ledger, the build-harness submodule, the sprint queue, lane briefs, competitor notes, per-probe
> result archives, a task corpus mined from private production repos, and anything naming a client. Some links in the
> older write-up therefore point at files that are not in this snapshot. History: the August write-up that argued
> the case before the October matrix, [`docs/eval-suite-is-the-asset.md`](docs/eval-suite-is-the-asset.md), stays
> for the record; its numbers are from the 3 Sep repo state. A client's exam is never published; the
> exams here are demo exams on synthetic cases, and because their held-out cases are public, no routing decision is
> taken on them alone once a model could have seen them.
