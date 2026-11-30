### crm-followup

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3-8b-ctx16k` | 16/25 | 95% CI 0.45–0.80 | 16/25 | -6 | 0 | {} · {} · {} | 2/3 | 19.03 · 18.98 · 19.0 | 165.8 · 165.8 · 165.8 |
| Ministral 3 3B | `ministral-3-3b-ctx16k` | 14/25 | 95% CI 0.37–0.73 | 14/25 | -8 | 0 | {} · {} · {} | 3/3 | 8.68 · 8.63 · 8.64 | 162.3 · 162.3 · 162.3 |
| champion (0.40.11, 1 Nov) | `gemma4-e2b-ctx16k` | 22/25 | 95% CI 0.70–0.96 | — | — | 0 | — | 3/3 | 11.39 · 11.33 · 11.34 | — |

### email-triage

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3:8b` | 16/20 | 95% CI 0.58–0.92 | 16/20 | +0 | 0 | {} · {} · {} | 2/2 | 0.96 · 0.94 · 0.94 | 10.4 · 10.4 · 10.4 |
| Ministral 3 3B | `ministral-3:3b` | 19/20 | 95% CI 0.76–0.99 | 19/20 | +3 | 0 | {} · {} · {} | 2/2 | 0.48 · 0.46 · 0.46 | 13.1 · 13.1 · 13.1 |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 16/20 | 95% CI 0.58–0.92 | — | — | 0 | — | 0/2 | 5.55 · 5.55 · 5.53 | — |

### reply-draft

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3:8b` | 5/18 | 95% CI 0.12–0.51 | 5/18 | -12 | 0 | {"no_json": 14} · {"no_json": 14} · {"no_json": 14} | 0/2 | 7.94 · 7.94 · 7.96 | 34.4 · 34.4 · 34.4 |
| Ministral 3 3B | `ministral-3:3b` | 5/18 | 95% CI 0.12–0.51 | 5/18 | -12 | 0 | {"no_json": 18} · {"no_json": 18} · {"no_json": 18} | 0/2 | 5.01 · 5.02 · 5.01 | 22.3 · 22.3 · 22.3 |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 17/18 | 95% CI 0.74–0.99 | — | — | 0 | — | 1/2 | 8.16 · 8.12 · 8.29 | — |

### call-fields

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3-8b-ctx16k` | 12/19 | 95% CI 0.41–0.81 | 12/19 | -2 | 0 | {} · {} · {} | — | 13.73 · 13.7 · 13.27 | 75.7 · 75.7 · 75.7 |
| Ministral 3 3B | `ministral-3-3b-ctx16k` | 12/19 | 95% CI 0.41–0.81 | 12/19 | -2 | 0 | {} · {} · {} | — | 5.7 · 5.69 · 5.68 | 70.6 · 70.6 · 70.6 |
| champion (0.40.11, 1 Nov) | `gemma4-e4b-ctx16k` | 14/19 | 95% CI 0.51–0.88 | — | — | 0 | — | — | 19.99 · 20.07 · 20.3 | — |

### recap

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3:8b` | 10/16 | 95% CI 0.39–0.82 | 10/16 | -3 | 0 | {} · {} · {} | — | 9.07 · 9.03 · 9.07 | 110.4 · 110.4 · 110.4 |
| Ministral 3 3B | `ministral-3:3b` | 7/16 | 95% CI 0.23–0.67 | 7/16 | -6 | 0 | {} · {} · {} | — | 3.55 · 3.54 · 3.54 | 97.0 · 97.0 · 97.0 |
| champion (0.40.11, 1 Nov) | `gemma4:e4b-it-qat` | 13/16 | 95% CI 0.57–0.93 | — | — | 0 | — | — | 25.32 · 25.24 · 25.21 | — |

### task-intake

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3:8b` | 18/22 | 95% CI 0.61–0.93 | 18/22 | -3 | 0 | {"no_json": 7} · {"no_json": 7} · {"no_json": 7} | — | 4.62 · 4.6 · 4.59 | 48.3 · 48.3 · 48.3 |
| Ministral 3 3B | `ministral-3:3b` | 18/22 | 95% CI 0.61–0.93 | 18/22 | -3 | 0 | {"no_json": 2} · {"no_json": 2} · {"no_json": 2} | — | 1.67 · 1.67 · 1.67 | 64.9 · 64.9 · 64.9 |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 21/22 | 95% CI 0.78–0.99 | — | — | 0 | — | — | 6.15 · 6.15 · 6.15 | — |

### expense-categorization

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3:8b` | 15/16 | 95% CI 0.72–0.99 | 15/16 | +0 | 0 | {} · {} · {} | — | 1.09 · 1.1 · 1.09 | 17.6 · 17.6 · 17.6 |
| Ministral 3 3B | `ministral-3:3b` | 12/16 | 95% CI 0.51–0.90 | 12/16 | -3 | 0 | {} · {} · {} | — | 0.56 · 0.56 · 0.56 | 21.7 · 21.7 · 21.7 |
| champion (0.40.11, 1 Nov) | `gemma4:e2b-it-qat` | 15/16 | 95% CI 0.72–0.99 | — | — | 0 | — | — | 3.92 · 3.81 · 3.79 | — |

### transcript-en

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3-8b-ctx16k` | 10/19 | 95% CI 0.32–0.73 | 10/19 | -1 | 0 | {} · {} · {} | — | 18.35 · 18.38 · 18.34 | 179.6 · 179.6 · 179.6 |
| Ministral 3 3B | `ministral-3-3b-ctx16k` | 10/19 | 95% CI 0.32–0.73 | 10/19 | -1 | 0 | {} · {} · {} | — | 7.72 · 7.73 · 7.72 | 170.4 · 170.4 · 170.4 |
| champion (0.40.11, 1 Nov) | `gemma4-e4b-ctx16k` | 11/19 | 95% CI 0.36–0.77 | — | — | 0 | — | — | 24.51 · 24.82 · 24.51 | — |

### recap-en

| row | tag | held-out | 95% CI | pass^3 | Δ vs champion | unstable (held-out) | deaths per load | injection | s/case per load | completion tok/case per load |
|---|---|---|---|---|---|---|---|---|---|---|
| Ministral 3 8B | `ministral-3:8b` | 11/16 | 95% CI 0.44–0.86 | 11/16 | +1 | 0 | {} · {} · {} | — | 7.46 · 7.4 · 7.4 | 89.7 · 89.7 · 89.7 |
| Ministral 3 3B | `ministral-3:3b` | 6/16 | 95% CI 0.18–0.61 | 6/16 | -4 | 0 | {"no_json": 1} · {"no_json": 1} · {"no_json": 1} | — | 3.51 · 3.49 · 3.49 | 83.1 · 83.1 · 83.1 |
| champion (0.40.11, 1 Nov) | `gemma4:e4b-it-qat` | 10/16 | 95% CI 0.39–0.82 | — | — | 0 | — | — | 22.72 · 22.72 · 23.3 | — |

