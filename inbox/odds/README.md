# Odds inbox

Drop raw Norsk Tipping odds dumps here as `current_odds_*.txt`.

**Do not put results here** — use `../results.txt` at the inbox root.

## Daily order (agent / desk)

1. Process `../results.txt` (settle pending)  
2. Then scan odds in this folder (Stage 1 + Stage 2)

## LuminaNT board

After new dumps:

```powershell
cd C:\Users\Sander\Documents\GitHub\nt-betting-export
python scripts\inbox_odds_to_structured.py
```

Then Refresh Data in LuminaNT.
