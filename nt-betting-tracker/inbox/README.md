# Inbox layout

```
inbox/
  results.txt          ← settlements FIRST (fill this when games finish)
  odds/                ← raw NT odds dumps (current_odds_*.txt)
    README.md
  README.md
```

## Order of operations (mandatory)

1. **Results** — update `results.txt`, then process settlements  
2. **Odds** — only after results are applied, run Stage 1+2 on `odds/*.txt`

Root `C:\Users\Sander\Documents\GitHub\nt-betting-export\inbox` is a junction to this folder (LuminaNT + Grok both use it).
