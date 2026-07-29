import csv
import json
from pathlib import Path

print("=== OPEN / RECENT BETS ===")
with Path("data/bets.csv").open(encoding="utf-8") as f:
    for b in csv.DictReader(f):
        r = b.get("result") or b.get("Result") or ""
        match = b.get("match") or b.get("Match") or ""
        if r in ("Pending", "ConfirmedPlaced", "Abandoned") or any(
            x in match for x in ("Fener", "Flamengo", "Hapoel", "Minaur", "Padres")
        ):
            print(dict(b))

print("\n=== TARGET EVENTS ===")
data = json.loads(Path("data/odds/latest.json").read_text(encoding="utf-8"))
keys = ("Tsitsipas", "Padres", "Rockies", "Hapoel", "Fritz", "Navarro", "Ccg", "Karmine")
for e in data:
    ev = e.get("event") or ""
    if not any(k in ev for k in keys):
        continue
    print(f"\nEVENT sport={e.get('sport')} ko={e.get('kickoff')} live={e.get('is_live')}")
    print(f"  name={ev}")
    for m in e.get("markets") or []:
        mk = m.get("market") or ""
        outs = ", ".join(
            f"{o.get('outcome')}@{o.get('odds')}" for o in (m.get("outcomes") or [])[:8]
        )
        print(f"  {mk}: {outs}")
