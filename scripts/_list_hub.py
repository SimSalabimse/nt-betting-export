import json
from pathlib import Path

data = json.loads(Path("data/odds/latest.json").read_text(encoding="utf-8"))
print("n", len(data))
for e in data:
    hub = None
    for m in e.get("markets") or []:
        mk = str(m.get("market", ""))
        if mk == "HUB" or mk.upper().startswith("HUB"):
            hub = m
            break
    outs = ""
    if hub:
        outs = " | ".join(
            f"{o.get('outcome')}@{o.get('odds')}" for o in hub.get("outcomes", [])[:5]
        )
    print(
        e.get("kickoff"),
        "|",
        (e.get("event") or "")[:52],
        "|",
        outs[:110],
        "|",
        (e.get("competition") or "")[:40],
    )
