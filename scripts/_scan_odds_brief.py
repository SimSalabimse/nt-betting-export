"""Quick Stage 1 event extract from newest odds dumps."""
from __future__ import annotations

import re
from collections import Counter
from pathlib import Path

ODDS = Path(__file__).resolve().parent.parent / "nt-betting-tracker" / "inbox" / "odds"
FILES = sorted(ODDS.glob("current_odds_2026-07-29*.txt")) + sorted(
    ODDS.glob("current_odds_2026-07-28_2251*.txt")
)


def blocks(path: Path):
    text = path.read_text(encoding="utf-8", errors="replace")
    for b in re.split(r"\n\s*\n", text):
        b = b.strip()
        if not b:
            continue
        m = re.search(r"Event:\s*(.+)", b)
        s = re.search(r"Sport:\s*(.+)", b)
        k = re.search(r"Kick-off:\s*(.+)", b)
        c = re.search(r"Competition:\s*(.+)", b)
        if not m:
            continue
        yield {
            "event": m.group(1).strip(),
            "sport": (s.group(1).strip() if s else "?"),
            "ko": (k.group(1).strip() if k else ""),
            "comp": (c.group(1).strip() if c else ""),
            "file": path.name,
            "head": "\n".join(b.splitlines()[:12]),
        }


def main() -> None:
    seen = {}
    for f in FILES:
        if not f.exists():
            continue
        for e in blocks(f):
            key = e["event"]
            if key not in seen or f.name > seen[key]["file"]:
                seen[key] = e
    print("files", [f.name for f in FILES if f.exists()])
    print("unique", len(seen), Counter(e["sport"] for e in seen.values()))
    for e in sorted(seen.values(), key=lambda x: (x["sport"], x["ko"], x["event"])):
        print(f"{e['sport'][:10]:10} | {e['ko'][:16]:16} | {e['event'][:58]:58} | {e['comp'][:36]}")


if __name__ == "__main__":
    main()
