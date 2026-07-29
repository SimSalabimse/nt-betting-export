import json
from pathlib import Path

data = json.loads(Path("data/odds/latest.json").read_text(encoding="utf-8"))
for e in data:
    ev = e.get("event") or ""
    print("\n===", e.get("kickoff"), ev, "|", (e.get("competition") or "")[:40])
    for m in e.get("markets") or []:
        mk = m.get("market") or ""
        if any(
            x in mk
            for x in (
                "HUB",
                "Over/Under 2.5",
                "over/under 2.5",
                "Over/Under 1.5",
                "Begge",
                "Handikap 3-veis 0:1",
                "Handikap 3-veis 1:0",
                "Vinner",
            )
        ):
            outs = ", ".join(
                f"{o.get('outcome')}@{o.get('odds')}"
                for o in (m.get("outcomes") or [])[:6]
            )
            print(f"  {mk[:55]}: {outs}")
