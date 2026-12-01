---
origin: {"kind": "paper", "url": "https://arxiv.org/abs/2606.03829", "label": "BigFinanceBench (Wang et al., 2 Jun 2026) and its public release RogoAI/big-finance-benchmark; found in a private research note (data only)"}
reader_question: B2 (When it is wrong, do the checks catch it before a person sees it?)
decider: operator. The audit-offer line on number answers ("a rule check comes before a judge" or "a rule check beside the judges catches wrong references; judges alone are enough on correctness") and the overturn figure it cites (today 5.33%).
flips_when: v2 overturns under 1% of the 4,500 judge calls (judges alone are enough; "comes before" goes), or 2% or more with most of the first 30 the judges' fault (the line stands with the corrected figure)
parent: docs/probes/finance-third-judge-2026-11-27/ (PR #272), read-only here
queued_by: lab-followup-scope-2026-11-27
level: private
---

# finance-sign-check: prediction (committed before any answer was counted under the new rule)

Written 28 Nov 2026 by the scope job from the parent's RESULTS.md, and filled in by the lane before any file was counted under the new
rule. Reader question B2. **For:** the operator, who asked for the parent on 27 Nov 2026 so an article can carry a number of ours from a
public benchmark. Nobody asked for a new deliverable: this lane corrects a figure the parent posted. The lane writes RESULTS.md, never the article.

**What was seen before this commit:** the parent's folder in full (PREDICTION, frozen `numcheck.py`, `analyze.py`, `labels.json`,
`results.json`, `check.py`, RESULTS.md with its eight short answer excerpts) and the parent's report; the 50 reference answers of
`big_finance_subset.jsonl` (to write the reference parser); the parent's `fetch.py` (31 of 31 hashes match) and `check.py` (exit 0) on
the fetched files. **No grade file was read by v2**, and no model answer beyond the parent's quoted excerpts was read by this session.
The self-test in `numcheck2.py` uses hand-built strings only.

## The check, v2

`numcheck2.py`, committed with this file and frozen from this commit; v1 untouched. The rule in words is in the file's docstring; in short:

- **Reference.** Every number of the reference, line by line, each with its own sign, unit and scale. Years and Q/FY/H tags are
  skipped as in v1. **New beyond v1:** on a line holding `:` or `=`, the text up to the first `:` or `=` is a label and is skipped
  (`737: 19.2% CAGR`, `US FY2024 = 46.9%`, `Fully Electric Vehicles Delivered (YTD Q3-25): 49,090`). A reference is **parsed** only
  when every digit run in it is inside a parsed value or a skipped label, year or tag (no leftover digits).
- **Match.** The answer matches only when EACH reference number appears in the model's final answer with the same sign, in the
  reference number's units and scale, within half a unit of the reference's last printed decimal. Answers with no number: no match.
- **Sign.** `-`, U+2212, accounting parentheses, `+`; without a glyph, a word from a fixed list (decline, decreased, fell, down,
  lower, discount, below, ...) within the 30 characters before (no digit or sentence end between), or as the first word after.
  "rounded down" is not a decline.
- **Scale (widens matching on purpose).** When exactly one side carries a scale word, both readings are tried: scale applied and
  scale ignored. This is what fixes `bf-c40881c993` (`$12,300,900,429.41` against `$12,300.9 million`). It is a presence check, so
  widening it can wave through a wrong figure; stated here so the reader can weigh it.
- **Units.** An explicit `%` or bps answer figure matches only a `%` reference; an `x` never matches a `%`; a scale word never matches
  a `%` or `x`. `cents` / `¢` is a scale of 0.01.
- **"Not in passing" clause, as code.** A candidate figure does not count when (a) the text after it, up to the next digit, line or
  sentence end and at most 40 characters, holds one of: before, prior, previous, previously, pre-, original, originally, initial,
  starting, beginning, input, inputs, baseline; or (b) it is preceded by "from" and followed by "to" and another number. This could
  be written as code without reading answers, so it is kept. It does NOT catch a prior value named only by the words before it
  ("the price before the spin was $157.36"): that case still counts as a candidate.

**Observed before this commit, not a guess:** v2 parses **50 of 50** references in full (17 of them hold more than one number;
zero leftover digit runs). The kill line below reads against this.

## Counts, the same 4,500 calls

Revision `139d5a18fe3a`, the parent's `fetch.py`, the parent's join (`analyze.load()` imported from the parent folder, unchanged). Per
judge and pooled: calls v2 overturns, split **C≠** (judge correct, a reference number absent) and **I=** (judge incorrect, every
reference number present). v1 is re-run through the same join first and must reproduce the parent's Table 3 exactly (26/55, 27/57,
18/57; 71 C≠ and 169 I=, 240 of 4,500); if it does not, nothing under v2 is posted.

**Guess (unsure):** v2 overturns 1.0% to 2.5% of calls (point 1.4%: the 52 lenient calls stay, the 107 check misses go, the Roku 81
become agreement because v2 keeps the sign, a few new C≠ appear where a multi-number reference is now strict). Direction: mostly C≠ now
(the parent's was mostly I=).

## Roku

Under v2 the 81 `bf-0e2b33b21b` calls are agreement (judges incorrect, v2 no match): a sign-aware check cannot see a sign-wrong key.
RESULTS will say so: the parent's disagreement was the finding, and v2 gives it up. Counted as the pre-registered cost of the fix.
Sub-prediction: all 81 become agreement. If fewer do, this part is refuted, and RESULTS names the count and the sign rule that left them
as matches.

## Who is right

The first 30 overturns under v2 by run id (model file, `question_id`, `trial_idx`, judge gemini → opus → gpt55; fixed order, no
picking), each labelled after the count: **the check is wrong**, **the judge is wrong**, or **the reference is ambiguous or wrong**.
Where the run is in the parent's first 30, the parent's label is quoted beside ours, matched by key (model, question, trial, judge), not
by position; else the parent's per-question label, where it has one. The labels are a Claude session's (Opus 5.5), not a finance
expert's, said so. **Guess:** the judge wrong in 15 or more of 30, the check in 5 or fewer.

## Intervals

Bootstrap over the 50 questions, 2,000 resamples, seed 20261128, 95% percentile.

## Decider

- Under 1% overturned (pooled): judges alone are enough on this kind of answer; the "comes before" wording goes.
- 2% or more, with most (16 or more) of the first 30 the judges' fault: the line stands, with the corrected figure.
- Anything else: in between, said so.

## Kill

- v2 parses fewer than 40 of 50 references (a multi-number reference it cannot read in full counts as unparsed): post the parse table
  only. (Observed before commit: 50 of 50, so this does not fire.)
- The parent's `check.py` does not exit 0 on the fetched files: nothing is posted but the miss (HOLD, the fetch). (Observed before
  commit: exit 0.)

## What this cannot say

50 questions of 928; v2 was written after the parent's read of the overturns, so its six fixes are fit to those 13 questions; no
human grade; a numeric match is not a correct analysis; nothing about our own flows.
