import json
from pathlib import Path

data = json.loads(Path("data/odds/latest.json").read_text(encoding="utf-8"))
want = ("Fenerbahce", "Flamengo", "Hapoel", "Vasco", "River", "Slovan", "Craiova")
for e in data:
    ev = e.get("event") or ""
    if not any(k.lower() in ev.lower() for k in want):
        continue
    print("===", e.get("kickoff"), ev)
    for m in e.get("markets") or []:
        mk = m.get("market") or ""
        outs = ", ".join(
            f"{o.get('outcome')}@{o.get('odds')}" for o in (m.get("outcomes") or [])[:8]
        )
        print(" ", mk[:60], ":", outs)
