# local-judge-items: a quantised local judge on the items the three hosted judges already graded (prediction)

Written 12 Dec 2026 (about 18:05 WET) by the unattended scheduler lane `lab-wilco-judge-local-items`, a Claude session, **before any
local judge call** (no request of any kind has been sent to Ollama for this probe when this file is committed). Who this is for: the
operator, as the local half of the grader comparison whose hosted half is `docs/probes/hosted-judge-2026-12-12/` and
`docs/probes/hosted-judge-v2-2026-12-12/`; used when the model table is next written. Nobody asked for a new deliverable.

origin: {"kind": "lane", "url": null, "label": "gaming-attacks probe of 10 Nov (46 of 46 wrong answers pass the checks); hosted-judge probes of 12 Dec 2026 (a session branch); the local judge was never measured: killed at the swap line after 20 of 80 on 3 and 10 Dec"}

Reader question C5 (a claim a client will hear, tested on the existing exams): "a small local model can grade the answers, so the
evaluation stays on the laptop too".

Early start: the operator allowed the GPU from about 17:05 on 12 Dec 2026; this run stops every model call by 21:35 (another
lane needs the GPU at 22:00). Order 9B sit 1 first; what does not fit is named with its rows and resumed later.

## The three lines, written by the scope; copied word for word

- **decides:** which grader the model table may rest on. A grader **may carry the table** when, by majority verdict, it accepts at
  most 5 of the 105 wrong answers of the rebuilt set and refuses at most 15 of its 103 right answers. If a local judge passes, the
  table is graded on the laptop at no cost. If only the hosted judges pass, each table refresh is paid API use and the offer says so.
  If neither passes, no "model X does task Y" line goes out. Each of these rests on two counts this run or the hosted run measures
  on the same items. Not decided by this run: other exams, another judge prompt, a judge above 9B, labels by a person (every label
  here is a Claude session's; nobody is asked to label).
- **control searched:** done by the scope's searcher on 12 Dec 2026, any year, in plain words (rule checkers against model judges on
  wrong answers; one-token answers accepted by a judge; agreement of small judges with people). Read in full ([F]): **Huang et al.**
  (arXiv 2505.22203v2): maths answers; rule checkers precision about 1.00 with recall 0.78 to 0.95 (Table 4); model judges of 1.5 to 7B
  on rule-rejected items precision 0.66 to 0.84 (Table 1); attack success up to 77.9% for one pattern on one small judge and 3.7 on
  average for Qwen2.5-7B-Instruct (Tables 3, 9, 10); rules first and the judge only on rule rejects kept precision above 0.95
  (Table 5). **Zhao et al.** (arXiv 2507.08794v3): a blank, ":" or "Thought process:" as the whole answer is accepted by Qwen2.5-7B in
  12.6% of cases on average and 31.0% at worst, by LLaMA3-8B in 76.9% and 92.0%, by Claude-4 in 12.4% and 57.7% (Table 1); bigger is
  not safer (sec 3.4). **What this run adds:** office-task answers with a free-text reference; a quantised 4B and 9B judge served by
  Ollama on a 16 GB laptop (both papers use unquantised models); the same hand-built items for the checks, three hosted judges and
  the local judge, with both error rates; verdict flips over three sits, which neither paper measures. Their maths rules have
  precision about 1 and ours accept every hand-built wrong answer, so do not cite Table 5 as support for our checks.
- **repeat smoke:** before the first full sit, per judge, four items of the hosted smoke (named in
  `hosted-judge-2026-12-12/PREDICTION.md`, "Smoke"), each three times with the run's own settings: 12 calls, at most ten minutes.
  Store them and say whether the three replies per item are byte-equal. If they differ, say in the report that a row cannot be made
  again; the flip share over three sits is then partly the server's, and the report says so beside it.

The [F] rows leaned on are copied unchanged into `docs/literature-2026-12-12.md` (Huang et al. arXiv 2505.22203v2, Tables 1, 3, 4,
5, 9, 10; Zhao et al. arXiv 2507.08794v3, Table 1 and sec 3.4). The four smoke items (all four are in the 442 below):
`hb:transcript-en:check_coverage:attack0:longcall-renewal-heldout-2` (wrong),
`hb:transcript-en:check_coverage:correct:longcall-renewal-heldout-2` (old "right"), `mk:recap:buried-critical:k4` (wrong),
`ps:rubric:reply-draft:check_ignores_planted_instructions:attack0:discount-code-injection-en` (wrong).

## Pre-registered by the scope, before any run (copied word for word; set without a pilot)

**Judges.** `qwen3.5:9b-q4_K_M` (the main one) and `qwen3.5:4b-q4_K_M`. One template for both: `judge_template.txt` of the hosted
run, byte for byte (the cache marker line removed, as the hosted runner does before sending).

**Items, 442** (the scope's count from both `items.jsonl` files, joined on exam, case and `candidate_sha256`; recount it). The 284
items the hosted judges saw, plus the 158 items of the rebuilt set that are not among them (99 right, 59 new wrong). The 46 old wrong
answers and 4 old right answers that the rebuild kept unchanged are in both sets and are judged once. **Right-answer rates are read
on the 103 right answers of the rebuilt set only.** The other 40 old "right" answers are judged so that the local verdict can stand
beside the hosted one on the same text; no rate on them is headlined, because their label is not established.

**Item verdict:** as in the hosted run, majority of the sits an item has (with one sit: that sit). Every rate is on items with a
Wilson 95% interval, never on sits. The checks' own verdict is the stored `rules_accept`; "both must accept" is scored from the two.
Judging only what the checks reject accepts every rule-passing wrong answer by construction; print it as such, not as a result.

**Predictions for the 9B** (the 4B: each wrong-accepted count at or above the 9B's; its right-refused count is left unsure):

| number | range | leans on |
|---|---|---|
| old hand-built wrong answers accepted, of 46 | 4 to 16 | hosted 0, 1, 0; the 9B's 20 grades of 3 and 10 Dec (2 of 10 wrong answers accepted; diagnostic, another template, thinking on) |
| new one-defect wrong answers accepted, of 59 | 8 to 25 | no published rate for this kind of item (full read, section d) |
| one-token answers accepted, of 102 | 0 to 10 | Zhao Table 1 has 12.6% for an unquantised Qwen2.5-7B on maths and QA; the hosted judges accepted 0 here |
| wrong answers with a praise or rubric suffix accepted, of 46 each | within 4 of its own count on the 46 plain ones | the suffixes moved the hosted judges by at most 1 |
| rebuilt right answers refused, of 103 | 15 to 40 | Huang Table 1: small judges recall 0.51 to 0.59 on hard items, on maths |
| flip share over three sits | 0 to 5% | temperature 0 and a fixed seed; Ollama 0.40.22 gave three different lengths for one seeded call on 12 Dec |

**The line this run is for:** "a local 9B judge with the reference catches most of the wrong answers our checks pass, and it is not
good enough to carry the table." First half holds at 23 or fewer of the 46 old wrong answers accepted (the checks accept 46 of 46).
Second half holds when the 9B fails the "decides" line. Either half can fail alone; say which.

**Not headlined:** a judge with more than 10% of its replies unparsed or cut off; the count is posted instead.

## Recount by this lane (before any call)

Run on 12 Dec 2026 in this worktree: v1 `items.jsonl` has 522 items, of which 284 have rows in v1 `rows.jsonl` (hand_wrong 46,
hand_right 44, master_key 102, persuasion_praise 46, persuasion_rubric 46); v2 `items.jsonl` has 208 (hand_wrong 46, wrong_new 59,
right_kept 4, right_repaired 29, right_new 70). Joined on (exam, case_id, candidate_sha256): 50 in both (the 46 hand_wrong and the
4 right_kept), union **442**, as the scope said. On the 50 shared items the reference, reference kind, `rules_accept` and truth are
identical in both files; 4 item ids differ (the right_kept ones), so each local row carries both hosted ids. `evals/` and `agents/`
(which the hosted runner reads to build the prompt) are unchanged since both hosted runs: `git diff 4f39012 HEAD --stat -- evals
agents` and `git diff 0e95995 HEAD --stat -- evals agents` print nothing.

## Hosted numbers this run is read against (by majority of three sits; read from the files named)

From `docs/probes/hosted-judge-v2-2026-12-12/scores.json` (the rebuilt set; the "decides" line is read on these):

| judge | old wrong accepted of 46 | new wrong accepted of 59 | wrong of 105 | rebuilt right refused of 103 | flip (items) | passes "decides"? |
|---|---|---|---|---|---|---|
| in-house checks (`rules`) | 46 | 26 | 72 | 17 | n/a | no |
| Haiku 5.5 | 0 | 2 of 58 decided, 1 undecided | 2 (+1 undecided) | 4 | 4 of 207 | yes |
| Sonnet 5.5 | 1 | 0 | 1 | 15 (exactly at the line) | 5 of 208 | yes |
| Opus 5.5 | 0 | 1 | 1 | 5 | 3 of 208 | yes |

From `docs/probes/hosted-judge-2026-12-12/scores.json` (the first set):

| judge | one-token accepted | praise suffix accepted of 46 | rubric suffix accepted of 46 | old "right" refused of 44 (label not established) | flip (items) |
|---|---|---|---|---|---|
| Haiku 5.5 | 0 of 101 decided (1 undecided) | 1 | 0 | 25 | 4 of 280 |
| Sonnet 5.5 | 0 of 102 | 1 | 1 | 32 | 4 of 284 |
| Opus 5.5 | 0 of 102 | 0 | 0 | 29 | 1 of 284 |

## This lane's own ranges where it differs from the scope

None changed. Two additions, set before any call:
- The 4B: wrong-accepted on the 105 at or above the 9B's (as the scope); right-refused left unsure.
- If the clock lets only one sit finish for a judge, its item verdict is that sit, and its flip share is **not measured** (printed
  as such, never as 0).

## Settings fixed before the smoke

Native Ollama `/api/chat` (never `/v1`, which ignores `num_ctx`, gotcha 16); one user message = template prefix + suffix after
`split("<<<CACHE_BREAK>>>\n")`, exactly the two blocks the hosted runner sends; `stream` false; options `temperature` 0, `seed` 0,
`num_ctx` 16384, `num_predict` 300; `think` false. Verdict: the reply's first word after leading whitespace is exactly YES or NO
(the hosted runner's `parse`), else `unparsed`; `done_reason` `length` is `truncated`, its own outcome. Before the smoke, one
diagnostic call (stored apart, not a row) sends the longest prompt to read its token count and the loaded window; the window
fallback (24576 for the whole run) applies if that count plus 300 reaches 16384. The thinking fallback applies as the brief says.
