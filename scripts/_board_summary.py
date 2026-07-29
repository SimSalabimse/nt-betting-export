import json
from collections import Counter
from pathlib import Path

col = sorted(Path("data/odds/collections").glob("collection_*.json"))[-1]
d = json.loads(col.read_text(encoding="utf-8"))
print("file", col.name, "n", d.get("n_events"))
print("by_sport board", Counter((e.get("sport") or "?") for e in d.get("events") or []))
for a in d.get("audits") or []:
    if a.get("mode") == "prematch":
        print("mg_sports", a.get("mg_sports"))
        print("by_sport prematch", a.get("by_sport"))
        print("depth1", a.get("depth1_by_sport"))
        print("depth2", a.get("depth2_by_sport"))
    if a.get("mode") == "live" or "live" in str(a.get("mode")):
        print("live audit", {k: a.get(k) for k in ("mode", "by_sport", "n_events", "sports") if k in a or True})

print("\n=== EVENTS ===")
for e in d.get("events") or []:
    nmk = len(e.get("markets") or [])
    live = "LIVE" if e.get("is_live") else "pre"
    print(
        f"{live:4} {e.get('sport','?'):10} {str(e.get('kickoff'))[:19]}  "
        f"{(e.get('event') or '')[:48]:48}  mk={nmk}"
    )
    # show key lines
    for m in e.get("markets") or []:
        mk = m.get("market") or ""
        if mk in ("HUB", "Vinner") or "Over/Under 2.5" in mk or mk.startswith("Vinner") or "Handikap 2-veis" in mk:
            outs = ", ".join(f"{o['outcome']}@{o['odds']}" for o in (m.get("outcomes") or [])[:4])
            print(f"       {mk[:40]}: {outs}")
