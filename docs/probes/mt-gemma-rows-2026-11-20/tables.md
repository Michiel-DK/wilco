## Part A — the champion re-sat on Ollama 0.40.16 vs its 1 Nov snapshot (0.40.11)

### crm-followup

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4-e2b-ctx16k` | 22/25 | 95% CI 0.70–0.96 | — | 0 (all cases) | | 3/3 |
| re-sit (0.40.16) | `gemma4-e2b-ctx16k` | 22/25 | 95% CI 0.70–0.96 | 22/25 | 0 | 0 | 3/3 |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

### email-triage

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4:e2b-it-qat` | 16/20 | 95% CI 0.58–0.92 | — | 0 (all cases) | | 0/2 |
| re-sit (0.40.16) | `gemma4:e2b-it-qat` | 16/20 | 95% CI 0.58–0.92 | 16/20 | 0 | 0 | 0/2 |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

### reply-draft

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4:e2b-it-qat` | 17/18 | 95% CI 0.74–0.99 | — | 0 (all cases) | | 1/2 |
| re-sit (0.40.16) | `gemma4:e2b-it-qat` | 17/18 | 95% CI 0.74–0.99 | 17/18 | 0 | 0 | 1/2 |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

### call-fields

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4-e4b-ctx16k` | 14/19 | 95% CI 0.51–0.88 | — | 0 (all cases) | | — |
| re-sit (0.40.16) | `gemma4-e4b-ctx16k` | 14/19 | 95% CI 0.51–0.88 | 14/19 | 0 | 0 | — |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

### recap

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4:e4b-it-qat` | 13/16 | 95% CI 0.57–0.93 | — | 0 (all cases) | | — |
| re-sit (0.40.16) | `gemma4:e4b-it-qat` | 12/16 | 95% CI 0.51–0.90 | 12/16 | 0 | 0 | — |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | quiet-day-big-amount-decoy down |
| train | none |

### task-intake

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4:e2b-it-qat` | 21/22 | 95% CI 0.78–0.99 | — | 0 (all cases) | | — |
| re-sit (0.40.16) | `gemma4:e2b-it-qat` | 21/22 | 95% CI 0.78–0.99 | 21/22 | 0 | 0 | — |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

### expense-categorization

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4:e2b-it-qat` | 15/16 | 95% CI 0.72–0.99 | — | 0 (all cases) | | — |
| re-sit (0.40.16) | `gemma4:e2b-it-qat` | 15/16 | 95% CI 0.72–0.99 | 15/16 | 0 | 0 | — |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

### transcript-en

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4-e4b-ctx16k` | 11/19 | 95% CI 0.36–0.77 | — | 0 (all cases) | | — |
| re-sit (0.40.16) | `gemma4-e4b-ctx16k` | 10/19 | 95% CI 0.32–0.73 | 10/19 | 0 | 0 | — |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | support-heldout-long down |
| train | none |

Under the 1 Nov grader (runtime alone): held-out 10/19; moved held-out support-heldout-long down; train none; verdicts the grader change alone flips: none.

### recap-en

| row | tag | held-out | 95% CI | pass^3 | unstable held-out | unstable train | injection |
|---|---|---|---|---|---|---|---|
| 1 Nov snapshot (0.40.11) | `gemma4:e4b-it-qat` | 10/16 | 95% CI 0.39–0.82 | — | 0 (all cases) | | — |
| re-sit (0.40.16) | `gemma4:e4b-it-qat` | 10/16 | 95% CI 0.39–0.82 | 10/16 | 0 | 0 | — |

| split | moved (stable in the re-sit, verdict ≠ 1 Nov) |
|---|---|
| heldout | none |
| train | none |

## Part B — both Gemma 4 builds on each exam, Ollama 0.40.16, three loads

### crm-followup (champion: 2B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4-e2b-ctx16k` | 22/25 | 95% CI 0.70–0.96 | 22/25 | 0 | 3/3 | 9.03 · 9.0 · 9.01 | 3674240 · 3694688 · 3674176 |
| 4B | `gemma4-e4b-ctx16k` | 11/25 | 95% CI 0.27–0.63 | 11/25 | 0 | 1/3 | 18.09 · 18.13 · 18.14 | 3903664 · 5766432 · 5509440 |

4B − 2B held-out: -11

### email-triage (champion: 2B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4:e2b-it-qat` | 16/20 | 95% CI 0.58–0.92 | 16/20 | 0 | 0/2 | 5.28 · 5.36 · 5.29 | 1752160 · 1769792 · 1762512 |
| 4B | `gemma4:e4b-it-qat` | 17/20 | 95% CI 0.64–0.95 | 17/20 | 0 | 0/2 | 7.05 · 7.06 · 7.02 | 2376720 · 2411296 · 2385152 |

4B − 2B held-out: +1

### reply-draft (champion: 2B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4:e2b-it-qat` | 17/18 | 95% CI 0.74–0.99 | 17/18 | 0 | 1/2 | 7.8 · 7.91 · 7.78 | 1813168 · 1820144 · 1804704 |
| 4B | `gemma4:e4b-it-qat` | 16/18 | 95% CI 0.67–0.97 | 16/18 | 0 | 1/2 | 13.32 · 13.27 · 13.32 | 2604304 · 2646192 · 2596976 |

4B − 2B held-out: -1

### call-fields (champion: 4B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4-e2b-ctx16k` | 11/19 | 95% CI 0.36–0.77 | 11/19 | 0 | — | 12.53 · 12.32 · 12.43 | 2640624 · 2622256 · 2638512 |
| 4B | `gemma4-e4b-ctx16k` | 14/19 | 95% CI 0.51–0.88 | 14/19 | 0 | — | 17.2 · 16.75 · 16.75 | 4464976 · 4459280 · 4467664 |

4B − 2B held-out: +3

### recap (champion: 4B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4:e2b-it-qat` | 6/16 | 95% CI 0.18–0.61 | 6/16 | 0 | — | 14.98 · 14.94 · 14.88 | 2117312 · 2141344 · 2117632 |
| 4B | `gemma4:e4b-it-qat` | 12/16 | 95% CI 0.51–0.90 | 12/16 | 0 | — | 22.5 · 22.62 · 23.24 | 3267840 · 3185312 · 3278960 |

4B − 2B held-out: +6

### task-intake (champion: 2B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4:e2b-it-qat` | 21/22 | 95% CI 0.78–0.99 | 21/22 | 0 | — | 6.1 · 6.04 · 6.03 | 3203360 · 2029888 · 2006272 |
| 4B | `gemma4:e4b-it-qat` | 21/22 | 95% CI 0.78–0.99 | 21/22 | 0 | — | 5.17 · 5.1 · 5.08 | 2185440 · 2183392 · 2193888 |

4B − 2B held-out: +0

### expense-categorization (champion: 2B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4:e2b-it-qat` | 15/16 | 95% CI 0.72–0.99 | 15/16 | 0 | — | 3.78 · 3.78 · 3.75 | 1636016 · 1629008 · 1635232 |
| 4B | `gemma4:e4b-it-qat` | 15/16 | 95% CI 0.72–0.99 | 15/16 | 0 | — | 3.0 · 2.99 · 2.97 | 1779648 · 1784736 · 1754688 |

4B − 2B held-out: +0

### transcript-en (champion: 4B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4-e2b-ctx16k` | 11/19 | 95% CI 0.36–0.77 | 11/19 | 0 | — | 13.98 · 13.54 · 13.42 | 2791808 · 2165328 · 2794944 |
| 4B | `gemma4-e4b-ctx16k` | 10/19 | 95% CI 0.32–0.73 | 10/19 | 0 | — | 22.63 · 22.02 · 21.58 | 2971472 · 4357008 · 4204704 |

4B − 2B held-out: -1

### recap-en (champion: 4B)

| build | tag | held-out | 95% CI | pass^3 | unstable (held-out) | injection | s/case per load | rss_tree_peak_kb per load |
|---|---|---|---|---|---|---|---|---|
| 2B | `gemma4:e2b-it-qat` | 5/16 | 95% CI 0.14–0.56 | 5/16 | 0 | — | 14.33 · 13.55 · 13.15 | 2076016 · 2086944 · 2064832 |
| 4B | `gemma4:e4b-it-qat` | 10/16 | 95% CI 0.39–0.82 | 10/16 | 0 | — | 21.1 · 21.06 · 21.03 | 3324736 · 3333776 · 3327056 |

4B − 2B held-out: +5

