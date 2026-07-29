import json
from pathlib import Path

d = json.loads(
    Path("data/odds/collections/collection_20260729_190946.json").read_text(
        encoding="utf-8"
    )
)
want = (
    "Fener",
    "Flamengo",
    "Hapoel",
    "Vasco",
    "River",
    "Slovan",
    "Craiova",
    "Barracas",
    "Mirassol",
    "Newcastle",
    "Rapid",
)
for e in d.get("events") or []:
    ev = e.get("event") or ""
    if not any(x in ev for x in want):
        continue
    print("===", e.get("kickoff"), ev)
    for m in e.get("markets") or []:
        mk = m.get("market") or ""
        if any(
            t in mk
            for t in (
                "HUB",
                "Over/Under 2.5",
                "over/under 2.5",
                "Begge",
                "Handikap 3-veis 0:1",
                "Handikap 3-veis 1:0",
            )
        ):
            outs = ", ".join(
                f"{o['outcome']}@{o['odds']}" for o in m.get("outcomes", [])[:6]
            )
            print(" ", mk[:55], ":", outs)
