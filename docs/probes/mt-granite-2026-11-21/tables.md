### crm-followup

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | `granite4.2-8b-ctx16k` | 20/25 | 95% CI 0.61–0.91 | 20/25 | -2 | 0 | {} · {} · {} | 3/3 | 57.31 · 57.28 · 57.33 | 901.6 · 901.6 · 901.6 |
| champion (0.40.11, 1 Nov) | `gemma4-e2b-ctx16k` | 22/25 | 95% CI 0.70–0.96 | — | — | 0 | — | 3/3 | 11.39 · 11.33 · 11.34 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4-e2b-ctx16k` | 22/25 | | | | | | | | |

### email-triage

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | `granite4.2:8b` | 14/20 | 95% CI 0.48–0.85 | 14/20 | -2 | 0 | {} · {} · {} | 0/2 | 25.0 · 24.87 · 24.97 | 483.5 · 483.5 · 483.5 |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 16/20 | 95% CI 0.58–0.92 | — | — | 0 | — | 0/2 | 5.55 · 5.55 · 5.53 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4:e2b-it-qat` | 16/20 | | | | | | | | |

### reply-draft

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 17/18 | 95% CI 0.74–0.99 | — | — | 0 | — | 1/2 | 8.16 · 8.12 · 8.29 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4:e2b-it-qat` | 17/18 | | | | | | | | |

### call-fields

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4-e4b-ctx16k` | 14/19 | 95% CI 0.51–0.88 | — | — | 0 | — | — | 19.99 · 20.07 · 20.3 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4-e4b-ctx16k` | 14/19 | | | | | | | | |

### recap

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4:e4b-it-qat` | 13/16 | 95% CI 0.57–0.93 | — | — | 0 | — | — | 25.32 · 25.24 · 25.21 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4:e4b-it-qat` | 12/16 | | | | | | | | |

### task-intake

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 21/22 | 95% CI 0.78–0.99 | — | — | 0 | — | — | 6.15 · 6.15 · 6.15 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4:e2b-it-qat` | 21/22 | | | | | | | | |

### expense-categorization

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 15/16 | 95% CI 0.72–0.99 | — | — | 0 | — | — | 3.92 · 3.81 · 3.79 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4:e2b-it-qat` | 15/16 | | | | | | | | |

### transcript-en

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4-e4b-ctx16k` | 11/19 | 95% CI 0.36–0.77 | — | — | 0 | — | — | 24.51 · 24.82 · 24.51 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4-e4b-ctx16k` | 10/19 | | | | | | | | |

### recap-en

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Granite 4.2 8B | — | not sat | | | | | | | | |
| champion (0.40.11, 1 Nov) | `gemma4:e4b-it-qat` | 10/16 | 95% CI 0.39–0.82 | — | — | 0 | — | — | 22.72 · 22.72 · 23.3 | — |
| champion (0.40.16, 20 Nov (mt-gemma-rows)) | `gemma4:e4b-it-qat` | 10/16 | | | | | | | | |

