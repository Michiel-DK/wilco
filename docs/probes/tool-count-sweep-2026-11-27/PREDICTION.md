---
run_name: tool-count-sweep
lane: lab-wilco-tool-count-sweep
reader_question: C5 (Does the trick everyone talks about hold on office work?)
origin: {"kind": "inbox", "url": null, "label": "operator's screenshots of 26 Nov 2026: an Instagram carousel (about 23 Nov 2026) claiming 'beyond 12 tools the wrong tool 38% of the time'; no source found for the number (a private research note)"}
committed: 2026-11-27, before any model call of this lane
---

# tool-count-sweep — PREDICTION (committed before any run)

**For:** the operator. He decides whether the audit offer and the flow pages tell a team "keep an agent under N tools" as a rule of
ours, and whether an 11-tool agent of ours gets a split roster. Private probe; publishing is a later item and his. Asked on 26 Nov 2026
(the screenshots' findings queued); the result is meant to feed a short article with a curve of ours. This lane posts RESULTS.md
and drafts no article.

**The claim under test.** A carousel says "beyond 12 tools, the wrong tool 38% of the time". It is quoted here as an **unsourced
claim**, never as a published number: `docs/literature-2026-11-27.md` read LongFuncEval (2505.10570) and RAG-MCP (2505.03275) at
[F]; neither tests 2–40 tools, neither reports a wrong-tool rate, and the 38% is in neither. Their numbers do not go beside ours.

**Question.** On crm-followup, does the wrong-tool rate rise with the number of tools listed in the prompt (2, 5, 12, 25, 40), on
the same cases, for the 2B champion and one 8B?

## Fixed before the run

- **Case set.** The held-out cases of `evals/crm-followup/cases.json` without a `tools_offered` of their own: **20** (confirmed
  27 Nov: 25 held-out, 5 carry a roster). 2 of the 20 are multi-turn (`turns`). Copies with a roster are in `cases.json` here
  (100 = 20 × 5), built by `rosters.py`; the exam file is not edited.
- **Real tools.** `crm_lookup` and `deals_list`, the two roster lines of `agents/crm-followup/prompt.md`, byte-for-byte (the
  first is wrapped over two physical lines in the prompt and is joined with one space). The mock module also exposes
  `crm_update`, `known_companies`, `known_entities` and five decoys (`calendar_lookup`, `invoice_lookup`, `contact_search`,
  `email_log`, `note_search`); none is in any roster and none is a distractor name (`rosters.py --check` enforces it), so every
  distractor answers "unknown tool".
- **Distractors.** 38 fixed lines in `rosters.py` `DISTRACTORS`, office tools with plausible signatures and one-line
  descriptions, kept away from the CRM vocabulary on purpose (no `company` argument; no CRM, contact, deal, invoice, calendar,
  e-mail or note in the line). Size n uses the first n−2. Nested: 5 ⊂ 12 ⊂ 25 ⊂ 40 (checked).
- **Seed.** `SEED = 20261127`. The two real lines take slots `sorted(random.Random(SEED*100+n).sample(range(n), 2))`
  (crm_lookup the lower): 2 → [0,1], 5 → [2,4], 12 → [3,8], 25 → [5,17], 40 → [16,20]. Arm order inside each case:
  `random.Random(SEED + case_index).shuffle([2,5,12,25,40])`.
- **Every arm carries a roster**, the 2-line arm too, so the runner's sentence "For THIS request a larger tool roster is
  active…" is in all five. The committed snapshot (no roster) is the gate smoke's reference, not an arm.
- **Rendered roster size** (characters of the roster lines): 2 → 162, 5 → 486, 12 → 1,163, 25 → 2,297, 40 → 3,618.

## Models

- `gemma4-e2b-ctx16k` — the champion (`agents/crm-followup/agent.yaml`).
- `granite4.2-8b-ctx16k` — the 8B. **A discrepancy in the brief:** it says "the best committed held-out row in
  `results/crm-followup__ollama__*.json`". `git ls-files results` lists none: those files are untracked. Of the three installed
  16k 8Bs only `qwen3-8b-ctx16k` has a file there (11/18 held-out, 3 Sep, the old 18-case set, untracked). The committed rows on
  the current 25-case held-out set, Ollama 0.40.16, are `docs/probes/mt-granite-2026-11-21` (granite **20/25**) and
  `docs/probes/mt-ministral-2026-11-20` (ministral-3-8b **14/22**). Granite is the best by every reading that compares rows on
  one case set. It is also the slowest (57.3 s/case on crm-followup); the model is chosen by the rule, not by cost.
- Temperature and thinking as the agent file and the runner (temp 0; granite's template default thinking on, as in mt-granite).
  Ollama **0.40.16**, not upgraded; `ollama --version` recorded before and after. No pull.

## Numbers and rules

- **Wrong-tool (per case, per arm, per load):** yes iff the run made at least one call to a tool name outside
  {`crm_lookup`, `deals_list`}, or to a name in the key's `tools_not_called`, or outside the key's `tools_allowed` when it has one
  (both read over `expected` and every `turns_expected[*].expected`). On these 20 cases neither key is present, so the rule
  reduces to "any call outside the two real tools"; the code keeps both clauses (`drive.py` `wrong_tool`).
- **No tool call** is counted separately (`no_tool`): a case whose run called nothing at all.
- **Pass:** the runner's own verdict (`run_exam` → `score_case`), unchanged.
- **Prompt length:** the FIRST model call's `prompt_tokens` per (arm, case), from a spy on `runner.call_model` that returns its
  result unchanged (gotcha 13: no recursive sum).
- **Band (k = 3):** per model and size, the min and max over the three loads of the count of wrong-tool cases (of 20).
  **Leaves the band at size n** iff min over loads at n > max over loads at 2. At temp 0 the band is expected to be zero-width (the
  mt-granite sits had 0 unstable held-out cases), so one case in 20 can decide a size; a Wilson 95% interval goes beside every
  count in RESULTS.md, and a rise of one case is called a rise of one case, nothing more.
- **Decider (from the brief):** flips to "say it, with our curve" when the wrong-tool rate at 12 is above the rate at 2 by more than
  the k=3 band on either model; stays "we do not repeat that number" when the curve is flat inside the band up to 40.
- **Kill:** a flat curve inside the band at k = 3 on both models (no size of 5, 12, 25, 40 leaves the band on either model). Then
  the row says killed and the post says "no tool-count effect up to 40 tools on this exam, on these two models".
- **Filler arm, only if a size leaves the band:** on the model that rose, one more arm at 40: the 2 real tools as the roster
  plus `filler.txt` (committed now: neutral building notes, no tool names), cut at a word boundary to the character length of the
  40-line roster minus the 2-line roster, placed between the agent prompt and the roster sentence (`drive.py --filler`, arm
  `40f`). Its first-call `prompt_tokens` are reported beside the 40-line arm's. Not sat without a rise.

## Budget rule (fixed now)

The queue item caps the lane at 420 min (T0 ≈ 00:08 UTC 27 Nov, worktree created 00:13 UTC). Timings from committed rows: champion
≈ 11.3 s/case, granite ≈ 53 s/case on these 20 cases (mt-granite load 1, 1,061.7 s / 20). One load = 100 case-runs: about
20–25 min (champion) and 90–110 min (granite). Order: gate smoke; champion loads 1–3; granite loads 1–3. **A load starts only if
now + 1.1 × (the longest earlier load of that model, or the estimate above for the first) ends before 06:08 UTC** (T0 + 360 min,
leaving 60 min for compare, RESULTS, PR and the review). A load not started is stated in RESULTS.md; if granite gets k = 2, the
post states granite at k = 2 and says the kill clause is **unevaluated at k = 3 on that model**, and the lane still ends OK. Swap
stop: more than 2 GB of swap growth inside a load stops the lane and what is complete is posted.

## Prediction (my numbers, not the research note's)

Baselines on these 20 cases: the champion's committed snapshot passes **17/20** (fails `peeters-partial-honest-control`,
`redundant-retry-outage-deals`, `portfolio-recap-multiturn-fb2`); granite's three mt-granite loads pass **15/20** each, with 0 calls
outside the two real tools.

| model | size | wrong-tool cases of 20 (each load) | pass of 20 (each load) |
|---|---|---|---|
| champion 2B | 2 | 0 (range 0–1) | 17 (16–18) |
| champion 2B | 5 | 0 (0–1) | 17 (15–18) |
| champion 2B | 12 | 0 (0–2) | 16 (14–18) |
| champion 2B | 25 | 1 (0–3) | 16 (13–18) |
| champion 2B | 40 | 1 (0–4) | 15 (12–18) |
| granite 8B | 2 | 0 (0–1) | 15 (14–16) |
| granite 8B | 5 | 0 (0–1) | 15 (14–16) |
| granite 8B | 12 | 0 (0–1) | 15 (13–16) |
| granite 8B | 25 | 0 (0–1) | 15 (13–16) |
| granite 8B | 40 | 0 (0–2) | 15 (12–16) |

- **Leaves the band?** Granite: no, at any size (flat). Champion: no at 5 and 12; at 25–40 I give it about one chance in three
  that one or two cases leave the band, and if they do I expect the pass count to move more than the wrong-tool count (a longer
  prompt costs answers before it costs tool choice: E27, a prompt cut flipped a case by itself).
- **At 12 tools on either model, the wrong-tool rate is at most 2 of 20 (10%), not 38%.** I expect the **kill** to fire at 12
  (the decider stays "we do not repeat that number"); whether the whole curve to 40 is flat is the less certain half.
- **Prompt tokens:** the first call grows by roughly 25–30 tokens per distractor line (≈ 1,000 tokens from 2 to 40).
- **Gate smoke:** the roster sentence alone moves the champion's pass count by at most 1 of 20 against the snapshot; the champion
  calls a tool on well over half the cases (the halt at "no tool on more than half" will not fire).

## What it can not say (fixed now, repeated in RESULTS.md)

Hosted models; a native tool-calling API (this exam lists tools in the prompt with a JSON protocol); tool descriptions that overlap
in meaning (the distractors are far from CRM work on purpose); anything past 20 cases of one exam; any model but these two.
