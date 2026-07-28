#!/usr/bin/env python3
"""Parse NT odds inbox dumps into structured event/market lines."""
from __future__ import annotations

import hashlib
import re
from pathlib import Path

INBOX = Path(__file__).resolve().parent.parent / "inbox"


def parse_full(path: Path) -> list[dict]:
    lines = [
        ln.strip()
        for ln in path.read_text(encoding="utf-8", errors="replace").splitlines()
    ]
    event_idxs = [i for i, l in enumerate(lines) if l.startswith("Event:")]
    events: list[dict] = []
    for ei, idx in enumerate(event_idxs):
        end = event_idxs[ei + 1] if ei + 1 < len(event_idxs) else len(lines)
        lookback_start = max(0, idx - 60)
        if ei > 0:
            lookback_start = max(lookback_start, event_idxs[ei - 1] + 5)
        window = lines[lookback_start:end]
        meta: dict = {
            "event": "",
            "sport": "",
            "comp": "",
            "ko": "",
            "sels": [],
            "source": path.name,
        }
        for ln in window:
            if ln.startswith("Event:"):
                meta["event"] = ln[6:].strip()
            elif ln.startswith("Sport:") and not ln.startswith("Sport-Source"):
                meta["sport"] = ln[6:].strip()
            elif ln.startswith("Competition:"):
                meta["comp"] = ln[12:].strip()
            elif ln.startswith("Kick-off:"):
                meta["ko"] = ln[9:].strip()
        content = [
            ln
            for ln in window
            if not (
                ln.startswith("Event:")
                or ln.startswith("Sport:")
                or ln.startswith("Competition:")
                or ln.startswith("Kick-off:")
                or ln.startswith("Sport-Source")
            )
        ]
        market = "MAIN"
        j = 0
        while j < len(content):
            ln = content[j]
            if j + 1 < len(content):
                try:
                    odds = float(content[j + 1].replace(",", "."))
                    if 1.01 <= odds <= 150:
                        meta["sels"].append((market, ln, odds))
                        j += 2
                        continue
                except ValueError:
                    pass
            if ln and not re.match(r"^\d", ln):
                market = ln
            j += 1
        events.append(meta)
    return events


def main() -> None:
    files = sorted(INBOX.glob("current_odds*.txt"))
    for f in files:
        h = hashlib.md5(f.read_bytes()).hexdigest()
        print(f.name, h, f.stat().st_size)

    all_events: dict[tuple, dict] = {}
    for f in files:
        evs = parse_full(f)
        print(f"\n=== {f.name}: {len(evs)} events ===")
        for e in evs:
            key = (e["event"], e["sport"], e["ko"])
            if key not in all_events or len(e["sels"]) > len(all_events[key]["sels"]):
                all_events[key] = e
            print(
                f"  {e['ko'][:16]:16} | {e['sport'][:12]:12} | "
                f"{e['event'][:55]:55} | n={len(e['sels']):3} | {e['comp'][:40]}"
            )

    print(f"\nUNIQUE EVENTS: {len(all_events)}")
    for e in all_events.values():
        print(f"\n## {e['event']} ({e['sport']}) KO {e['ko']}")
        print(f"   Comp: {e['comp']} | source={e['source']}")
        for mkt, sel, odds in e["sels"][:40]:
            print(f"   [{mkt[:42]}] {sel[:52]} @ {odds}")
        if len(e["sels"]) > 40:
            print(f"   ... +{len(e['sels']) - 40} more")


if __name__ == "__main__":
    main()
