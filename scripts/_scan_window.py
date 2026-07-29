"""Clean board dump: one event at a time, no market bleed."""
import json
from collections import Counter
from pathlib import Path

col = sorted(Path("data/odds/collections").glob("collection_*.json"))[-1]
d = json.loads(col.read_text(encoding="utf-8"))
events = d.get("events") or []
print("file", col.name, "n", d.get("n_events") or len(events))
print("by_sport", Counter((e.get("sport") or "?") for e in events))
print()

for e in events:
    live = "LIVE" if e.get("is_live") else "pre "
    sport = e.get("sport") or "?"
    ko = str(e.get("kickoff") or "")[:16]
    name = e.get("event") or e.get("name") or "?"
    comp = (e.get("tournament") or e.get("competition") or "")[:55]
    markets = e.get("markets") or []
    print(f"=== [{live}] {sport:10} {ko} | {name}")
    print(f"    {comp} | n_markets={len(markets)}")
    for m in markets:
        mk = m.get("market") or m.get("name") or "?"
        outs = m.get("outcomes") or m.get("selections") or []
        parts = []
        for o in outs[:10]:
            if isinstance(o, dict):
                lab = o.get("outcome") or o.get("name") or o.get("label") or "?"
                odds = o.get("odds") or o.get("price") or o.get("decimal")
                parts.append(f"{lab}@{odds}")
            else:
                parts.append(str(o))
        print(f"    {mk[:70]}: {', '.join(parts)}")
    print()
