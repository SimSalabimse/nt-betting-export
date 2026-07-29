"""Print non-HUB diversifying candidates from latest odds board."""
import json
from pathlib import Path

data = json.loads(Path("data/odds/latest.json").read_text(encoding="utf-8"))

SKIP_LIVE_HEAVY = True  # skip 1.01-1.05 locks

print("=== DIVERSIFY CANDIDATES (non-HUB preferred) ===\n")
for e in data:
    sport = e.get("sport") or "?"
    event = e.get("event") or ""
    ko = str(e.get("kickoff") or "")[:16]
    live = "LIVE" if e.get("is_live") else "pre"
    comp = (e.get("competition") or e.get("tournament") or "")[:50]
    nmk = len(e.get("markets") or [])
    print(f"\n[{live}] {sport:10} {ko}  {event}")
    print(f"  comp={comp}  markets={nmk}")
    for m in e.get("markets") or []:
        mk = m.get("market") or ""
        outs = m.get("outcomes") or []
        # interesting families
        keep = any(
            x in mk
            for x in (
                "HUB",
                "Vinner",
                "Over/Under",
                "Begge",
                "Handikap",
                "Totalt",
                "games",
                "Games",
                "sett",
                "Sett",
                "maps",
                "Maps",
                "Kart",
            )
        )
        if not keep:
            continue
        line = ", ".join(f"{o.get('outcome')}@{o.get('odds')}" for o in outs[:8])
        print(f"  {mk[:55]}: {line}")
