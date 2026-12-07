# ollama-parallel-slots: four exam sittings in flight at once on the shipped Ollama, against a solo sitting (3 Dec 2026)

> **EVIDENCE CELL:** arm P (four copies of the same exam started within one second on a 4-slot Ollama 0.40.19 lane server) against
> arm G1 (the same exam sat alone on that server), per case, on the canonical parsed answer and the verdict, 60 cases.
> **Not evidence:** C (the control), the completion-token and reasoning-length counts, the slot-mate counts from `server.log`, wall
> times, the swap readings, the app's own slot count read from its log.

**For:** the operator, who holds the decision on the flow kit's line and the 1 Dec inference-lab card. Nobody asked for a new deliverable;
this file, the prediction, the driver, the check and one `docs/experiments.md` line are the whole lane.

## Headline

On Ollama 0.40.19 with **four slots** (`OLLAMA_NUM_PARALLEL=4`, the lane's own server; not two, the memory gate passed), four concurrent
sittings of the same exam **moved 0 of 60 verdicts and changed 0 of 60 parsed answers in every one of the four copies** (email-triage 0 of
28, call-fields 0 of 32, per copy and as the union). The prediction (answers differing 10 to 40 per copy, verdicts moved 1 to 6) is
**refuted**. By the integers committed in advance, **the decider reads flip reached** (0 verdicts moved and at most 2 answers differing, in
every copy). Scope of that reading: both exams grade a label or short field values; the four changed completions (below) changed only the
model's reasoning text, which an answer graded as free text (a reply draft) would expose.

Not byte-identity, though: on **4 of the 32 call-fields cases** at least one parallel copy produced a different completion (another
completion-token count and another reasoning length, `finish_reason` stop in both), and the parsed JSON answer still came out equal.
Concurrency did reach the model's output on Ollama; on these 60 cases every change stayed inside the model's thinking, before the answer.
The flip line counts parsed answers, so this does not change the reading; it is the fact the wording of any line should carry.

## Numbers (re-derived by `check.py` from `results.json` and `server.log`)

| exam | arm | answers differ | verdicts moved (pass→fail / fail→pass) | completion tokens differ |
|---|---|---|---|---|
| email-triage | G2 vs G1 (gate) | 0 of 28 | 0 (0 / 0) | 0 |
| email-triage | C vs G1 (control) | 0 of 28 | 0 (0 / 0) | 0 |
| email-triage | P c1 vs G1 | 0 of 28 | 0 (0 / 0) | 0 |
| email-triage | P c2 vs G1 | 0 of 28 | 0 (0 / 0) | 0 |
| email-triage | P c3 vs G1 | 0 of 28 | 0 (0 / 0) | 0 |
| email-triage | P c4 vs G1 | 0 of 28 | 0 (0 / 0) | 0 |
| email-triage | P union of 4 | 0 | 0 | |
| email-triage | P in all 4 | 0 | 0 | |
| call-fields | G2 vs G1 (gate) | 0 of 32 | 0 (0 / 0) | 0 |
| call-fields | C vs G1 (control) | 0 of 32 | 0 (0 / 0) | 0 |
| call-fields | P c1 vs G1 | 0 of 32 | 0 (0 / 0) | 2 |
| call-fields | P c2 vs G1 | 0 of 32 | 0 (0 / 0) | 1 |
| call-fields | P c3 vs G1 | 0 of 32 | 0 (0 / 0) | 1 |
| call-fields | P c4 vs G1 | 0 of 32 | 0 (0 / 0) | 3 |
| call-fields | P union of 4 | 0 | 0 | |
| call-fields | P in all 4 | 0 | 0 | |

G1 passed 47 of 60 (email-triage 23 of 28, call-fields 24 of 32); every parallel copy passed the same 47.

- **Gate G:** the two solo sittings agree on 60 of 60 (answer, verdict and completion tokens). The kill did not fire.
- **Control C:** a second copy alone on the 4-slot server equals G1 on 60 of 60. The slot setting and the copy mechanism change nothing
  by themselves (the parent's batch-of-1 control).
- **Main arm P:** 0 of 60 per copy on both counts; union 0; moved in all four 0.
- **Completions that changed without changing the answer (diagnostic):** email-triage per copy 0, 0, 0, 0 of 28; union 0 cases; call-fields per copy 2, 1, 1, 3 of 32; union 4 cases.

The four cases (each solo PASS, each parallel PASS; the verdict did not move, the completion did):

| | exam | case | solo | parallel (copy) | completion tokens, reasoning chars: solo → parallel |
|---|---|---|---|---|---|
| ex | call-fields | longcall-mixed-heldout-3 | PASS | PASS (c3) | 915, 3122 → 1052, 3652 |
| ex | call-fields | longcall-quiet-train-1 | PASS | PASS (c1) | 553, 1783 → 476, 1510 (the same in c4) |
| ex | call-fields | pricing-objection-heldout-short | PASS | PASS (c1) | 539, 1573 → 542, 1575 (the same in c2 and c4) |
| ex | call-fields | support-heldout-short | PASS | PASS (c4) | 527, 1531 → 526, 1505 |

The same changed completion recurs in two or three copies with the same counts, which is consistent with the parent's MLX finding ("for
a fixed batch the answer repeats"); whether those copies had the same mates at that moment was not checked. That concurrency reached the
output at all is supported: G1, G2 and C agree on every completion-token count. No case moved a verdict, so the brief's "three
example cases that moved" have no rows to show; these four are the nearest thing.

## Did four requests really run together? (the effect check, gotcha 1)

Yes. Counted in the lane server's own log (`server.log`, committed in the working repo) from each task's `launch_slot_ ... processing task` line to its
`release ... stop processing` line:

| arm | tasks | max in flight | launched with others in flight | had a mate that was another case | wall |
|---|---|---|---|---|---|
| G1 email-triage | 28 | 1 | 0 | 0 | 160 s |
| G1 call-fields | 32 | 1 | 0 | 0 | 577 s |
| G2 email-triage | 28 | 1 | 0 | 0 | 159 s |
| G2 call-fields | 32 | 1 | 0 | 0 | 596 s |
| C email-triage | 28 | 1 | 0 | 0 | 164 s |
| C call-fields | 32 | 1 | 0 | 0 | 598 s |
| P email-triage | 112 | 4 | 110 | 100 | 292 s |
| P call-fields | 128 | 4 | 127 | 126 | 1286 s |

So the copies did not stay in lockstep: almost every parallel request shared the server with a request for another case at some point
(mates told apart by prompt length; a lower bound). An excerpt from P call-fields, three slots busy while the fourth is chosen:

```
slot       select: id  1 | task 2 |  - skipping, is_processing = 1
slot       select: id  2 | task 1 |  - skipping, is_processing = 1
slot       select: id  3 | task 3 |  - skipping, is_processing = 1
slot       select: id  0 | task -1 | selected slot by LCP similarity, f_sim_best = 0.510 (> 0.100 thold), f_keep = 0.542
```

The distinct slot ids are NOT evidence: llama-server rotates slots, so the solo arms also used ids 0 to 3.

## The server, the slots and the window

- **Lane server:** `OLLAMA_NUM_PARALLEL=4 OLLAMA_MAX_LOADED_MODELS=1 OLLAMA_KEEP_ALIVE=10m /usr/local/bin/ollama serve` (the app's binary,
  0.40.19). Ollama 0.40.19 serves both models through `llama-server`. The runner lines it started:
  - `gemma4:e2b-it-qat`: `-c 16384 -np 4`, and llama-server's `n_ctx_seq = 4096`: **4,096 tokens per slot.**
  - `gemma4-e4b-ctx16k`: `-c 65536 -np 4`, `n_ctx_seq = 16384`: **16,384 per slot** (the Modelfile's `num_ctx` is multiplied by the
    slots; the server default is not).
- **What that means for the window (gotcha 16, a finding beside the question):** e2b's per-slot window fell from 16,384 (the app's own
  loads, `-c 16384 -np 1`) to 4,096 at four slots. Here it did not bind (largest email-triage prompt + completion 1,096 tokens; 0
  `truncated = 1` in the log). On a flow whose prompt on a default-window model exceeds about 4k tokens, raising the slot count would cut
  its window, whatever it does to determinism. call-fields kept its 16,384 (largest prompt 8,935 tokens).
- **The app's own slot count (diagnostic):** every one of the 79 `starting llama-server` lines in the kept app logs carries `-np 1`
  (`OLLAMA_NUM_PARALLEL:0` = auto). On this 16 GB Mac the app already serves one request at a time; the e4b-ctx16k blob was not in those logs.
- **Memory gate:** at 60 s into the first call-fields load (4 slots), `ollama ps` SIZE 3.6 GB, 100% GPU, swap 0 MB over lane start (0 MB):
  passed, four slots kept. Over the whole lane swap peaked at 1,264 MB (under the 2 GB kill; which arm was not recorded) and stood at
  559 MB after the restore.
- **Throughput (diagnostic):** four sittings in 292 s against one in 159 s on email-triage (about 2.2× the answers per second), 1,286 s
  against about 590 s on call-fields (about 1.8×).
- **Every arm alike:** the lane's interpreter (Python 3.10.6 venv from `requirements.txt`: the job shell's Homebrew 3.14 has no
  `requests`), `--split all`, no `--snapshot`, no `--model`, and `--timeout 1800` (so four long calls in flight could not fail on the
  120 s default; 0 retries, 0 terminations).

## Operations

- First attempt (21:55): `osascript -e 'quit app "Ollama"'` returned "cancelled by user" (-128) and the app stayed up; the driver
  restored and stopped before any model was loaded (`driver-attempt1.out`). Second attempt: after 20 s the driver sends SIGTERM to the app
  and its server; down at 21:58:19.
- Restored at 23:02:16: `pgrep -fil ollama` shows `/Applications/Ollama.app/Contents/MacOS/Ollama` and its `Resources/ollama serve`;
  `/api/version` 0.40.19; `ollama ps` empty. The four worktree copies were removed.

## By construction, not evidence

C equal to G (one request in flight is one request). G1 equal to G2 is the gate, not a result.

## What this cannot say

One server version (0.40.19, llama.cpp through `llama-server`), one slot count (4), two models, one pass of P, one Mac (M1 Pro, 16 GB,
Metal). Not the app's default (one slot): the studio already runs that. Not batch sizes above 4 or a mixed load of different flows. Raw
completion text: the runner stores the parsed object and token counts, so what changed inside the four completions is not visible here.
Whether a free-text answer field (none in these two exams' graded output beyond short values) would have changed where these did not.
Whether `OLLAMA_NUM_PARALLEL=1` slows the studio's flows (not timed in n8n).

## Files

`PREDICTION.md` (commit `fd637ff`, before any model was loaded) · `run.py` (driver) · `check.py` (re-derives every count; `python3 check.py`)
· `results.json` (420 rows: arm, copy, exam, case, verdict, failing checks, sha256 of the canonical answer, tokens, finish reason) · `raw/`
(each sitting's results file) · `logs/` (each sitting's console) · `server.log` (the lane server) · `runtime.json` (stamps) · `driver.out`.
Only this file and `PREDICTION.md` are in the public copy; the driver, the check, the logs and the raw files stay in the working repo.

<!-- summary:begin -->
```json
{
 "gate_G": {
  "email-triage": {
   "n": 28,
   "answers_differ": 0,
   "verdicts_moved": 0,
   "pass_to_fail": 0,
   "fail_to_pass": 0,
   "completion_tokens_differ": 0,
   "tokens_differ_cases": [],
   "moved_cases": [],
   "differ_cases": []
  },
  "call-fields": {
   "n": 32,
   "answers_differ": 0,
   "verdicts_moved": 0,
   "pass_to_fail": 0,
   "fail_to_pass": 0,
   "completion_tokens_differ": 0,
   "tokens_differ_cases": [],
   "moved_cases": [],
   "differ_cases": []
  }
 },
 "control_C": {
  "email-triage": {
   "n": 28,
   "answers_differ": 0,
   "verdicts_moved": 0,
   "pass_to_fail": 0,
   "fail_to_pass": 0,
   "completion_tokens_differ": 0,
   "tokens_differ_cases": [],
   "moved_cases": [],
   "differ_cases": []
  },
  "call-fields": {
   "n": 32,
   "answers_differ": 0,
   "verdicts_moved": 0,
   "pass_to_fail": 0,
   "fail_to_pass": 0,
   "completion_tokens_differ": 0,
   "tokens_differ_cases": [],
   "moved_cases": [],
   "differ_cases": []
  }
 },
 "P": {
  "email-triage": {
   "per_copy": {
    "c1": {
     "n": 28,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 0,
     "tokens_differ_cases": [],
     "moved_cases": [],
     "differ_cases": []
    },
    "c2": {
     "n": 28,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 0,
     "tokens_differ_cases": [],
     "moved_cases": [],
     "differ_cases": []
    },
    "c3": {
     "n": 28,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 0,
     "tokens_differ_cases": [],
     "moved_cases": [],
     "differ_cases": []
    },
    "c4": {
     "n": 28,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 0,
     "tokens_differ_cases": [],
     "moved_cases": [],
     "differ_cases": []
    }
   },
   "union_moved": 0,
   "moved_in_all": 0,
   "union_differ": 0,
   "differ_in_all": 0,
   "union_moved_cases": [],
   "union_tokens_differ_cases": []
  },
  "call-fields": {
   "per_copy": {
    "c1": {
     "n": 32,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 2,
     "tokens_differ_cases": [
      "longcall-quiet-train-1",
      "pricing-objection-heldout-short"
     ],
     "moved_cases": [],
     "differ_cases": []
    },
    "c2": {
     "n": 32,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 1,
     "tokens_differ_cases": [
      "pricing-objection-heldout-short"
     ],
     "moved_cases": [],
     "differ_cases": []
    },
    "c3": {
     "n": 32,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 1,
     "tokens_differ_cases": [
      "longcall-mixed-heldout-3"
     ],
     "moved_cases": [],
     "differ_cases": []
    },
    "c4": {
     "n": 32,
     "answers_differ": 0,
     "verdicts_moved": 0,
     "pass_to_fail": 0,
     "fail_to_pass": 0,
     "completion_tokens_differ": 3,
     "tokens_differ_cases": [
      "longcall-quiet-train-1",
      "pricing-objection-heldout-short",
      "support-heldout-short"
     ],
     "moved_cases": [],
     "differ_cases": []
    }
   },
   "union_moved": 0,
   "moved_in_all": 0,
   "union_differ": 0,
   "differ_in_all": 0,
   "union_moved_cases": [],
   "union_tokens_differ_cases": [
    "longcall-mixed-heldout-3",
    "longcall-quiet-train-1",
    "pricing-objection-heldout-short",
    "support-heldout-short"
   ]
  }
 },
 "P_total": {
  "per_copy": {
   "c1": {
    "answers_differ": 0,
    "verdicts_moved": 0,
    "n": 60
   },
   "c2": {
    "answers_differ": 0,
    "verdicts_moved": 0,
    "n": 60
   },
   "c3": {
    "answers_differ": 0,
    "verdicts_moved": 0,
    "n": 60
   },
   "c4": {
    "answers_differ": 0,
    "verdicts_moved": 0,
    "n": 60
   }
  },
  "union_moved": 0,
  "moved_in_all": 0,
  "union_differ": 0
 },
 "flip_reached": true,
 "passed": {
  "C c2 call-fields": 24,
  "C c2 email-triage": 23,
  "G1 c1 call-fields": 24,
  "G1 c1 email-triage": 23,
  "G2 c1 call-fields": 24,
  "G2 c1 email-triage": 23,
  "P c1 call-fields": 24,
  "P c1 email-triage": 23,
  "P c2 call-fields": 24,
  "P c2 email-triage": 23,
  "P c3 call-fields": 24,
  "P c3 email-triage": 23,
  "P c4 call-fields": 24,
  "P c4 email-triage": 23
 },
 "effect": {
  "G1 email-triage": {
   "tasks": 28,
   "max_in_flight": 1,
   "tasks_launched_with_others_in_flight": 0,
   "tasks_with_an_other_case_mate": 0,
   "tasks_with_a_same_case_mate": 0,
   "truncated": 0,
   "wall_s": 159.5
  },
  "G1 call-fields": {
   "tasks": 32,
   "max_in_flight": 1,
   "tasks_launched_with_others_in_flight": 0,
   "tasks_with_an_other_case_mate": 0,
   "tasks_with_a_same_case_mate": 0,
   "truncated": 0,
   "wall_s": 577.3
  },
  "G2 email-triage": {
   "tasks": 28,
   "max_in_flight": 1,
   "tasks_launched_with_others_in_flight": 0,
   "tasks_with_an_other_case_mate": 0,
   "tasks_with_a_same_case_mate": 0,
   "truncated": 0,
   "wall_s": 159.2
  },
  "G2 call-fields": {
   "tasks": 32,
   "max_in_flight": 1,
   "tasks_launched_with_others_in_flight": 0,
   "tasks_with_an_other_case_mate": 0,
   "tasks_with_a_same_case_mate": 0,
   "truncated": 0,
   "wall_s": 595.6
  },
  "C email-triage": {
   "tasks": 28,
   "max_in_flight": 1,
   "tasks_launched_with_others_in_flight": 0,
   "tasks_with_an_other_case_mate": 0,
   "tasks_with_a_same_case_mate": 0,
   "truncated": 0,
   "wall_s": 163.7
  },
  "C call-fields": {
   "tasks": 32,
   "max_in_flight": 1,
   "tasks_launched_with_others_in_flight": 0,
   "tasks_with_an_other_case_mate": 0,
   "tasks_with_a_same_case_mate": 0,
   "truncated": 0,
   "wall_s": 597.9
  },
  "P email-triage": {
   "tasks": 112,
   "max_in_flight": 4,
   "tasks_launched_with_others_in_flight": 110,
   "tasks_with_an_other_case_mate": 100,
   "tasks_with_a_same_case_mate": 112,
   "truncated": 0,
   "wall_s": 291.7
  },
  "P call-fields": {
   "tasks": 128,
   "max_in_flight": 4,
   "tasks_launched_with_others_in_flight": 127,
   "tasks_with_an_other_case_mate": 126,
   "tasks_with_a_same_case_mate": 128,
   "truncated": 0,
   "wall_s": 1286.3
  }
 }
}
```
<!-- summary:end -->
