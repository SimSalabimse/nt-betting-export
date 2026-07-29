#!/usr/bin/env python3
"""
Convert raw NT odds dumps in inbox/*.txt → LuminaNT structured odds JSON.

Writes:
  data/odds/latest.json
  artifacts/odds_structured.json

LuminaNT Odds board reads these files (not raw .txt).
"""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
# Prefer classic inbox/odds/ (also via root inbox junction)
INBOX_ODDS_CANDIDATES = [
    ROOT / "nt-betting-tracker" / "inbox" / "odds",
    ROOT / "inbox" / "odds",
    ROOT / "inbox",  # legacy fallback
]
OUT_LATEST = ROOT / "data" / "odds" / "latest.json"
OUT_ART = ROOT / "artifacts" / "odds_structured.json"


def _clear_sport_index_cache() -> None:
    try:
        import sys

        if str(ROOT) not in sys.path:
            sys.path.insert(0, str(ROOT))
        from nt_bridge.sport_label import clear_odds_sport_index_cache

        clear_odds_sport_index_cache()
    except Exception:
        pass


def resolve_odds_dir() -> Path:
    for d in INBOX_ODDS_CANDIDATES:
        if d.is_dir() and list(d.glob("current_odds*.txt")):
            return d
    for d in INBOX_ODDS_CANDIDATES:
        if d.is_dir():
            return d
    return INBOX_ODDS_CANDIDATES[0]



def parse_dump(text: str) -> list[dict]:
    lines = [ln.rstrip() for ln in text.splitlines()]
    # Find Event: indices; markets often appear before Event metadata
    event_idxs = [i for i, l in enumerate(lines) if l.strip().startswith("Event:")]
    events: list[dict] = []

    for ei, idx in enumerate(event_idxs):
        end = event_idxs[ei + 1] if ei + 1 < len(event_idxs) else len(lines)
        # Markets for this event sit AFTER the previous Event block and BEFORE this
        # Event: line. Never use a fixed 80-line lookback — that bleeds prior events
        # (e.g. Fortaleza Serie B HUB + tennis Vinner markets → sport Tennis).
        if ei > 0:
            lookback = event_idxs[ei - 1] + 1
        else:
            lookback = 0
        window = [ln.strip() for ln in lines[lookback:end] if ln.strip()]

        meta = {
            "event": "",
            "sport": "",
            "competition": "",
            "kickoff": "",
            "sport_source": "inbox_txt",
            "sport_confidence": "medium",
        }
        for ln in window:
            if ln.startswith("Event:"):
                meta["event"] = ln[6:].strip()
            elif ln.startswith("Sport:") and "Source" not in ln:
                meta["sport"] = ln[6:].strip()
            elif ln.startswith("Competition:"):
                meta["competition"] = ln[12:].strip()
            elif ln.startswith("Kick-off:"):
                meta["kickoff"] = ln[9:].strip()
            elif ln.startswith("Sport-Source:"):
                meta["sport_source"] = ln.split(":", 1)[-1].strip()

        content = [
            ln
            for ln in window
            if not ln.startswith(
                ("Event:", "Sport:", "Competition:", "Kick-off:", "Sport-Source:")
            )
        ]

        markets: list[dict] = []
        market = "MAIN"
        outcomes: list[dict] = []
        j = 0

        def flush():
            nonlocal outcomes, market
            if outcomes:
                markets.append({"market": market, "outcomes": outcomes})
                outcomes = []

        while j < len(content):
            ln = content[j]
            if j + 1 < len(content):
                try:
                    odds = float(content[j + 1].replace(",", "."))
                    if 1.01 <= odds <= 150:
                        # selection line
                        if ln in ("HUB", "Vinner") or (
                            not re.match(r"^\d", ln)
                            and j + 2 < len(content)
                            and not _is_float(content[j + 1])
                        ):
                            pass
                        outcomes.append({"outcome": ln, "odds": odds})
                        j += 2
                        continue
                except ValueError:
                    pass
            # market header
            if ln and not _is_float(ln):
                # if looks like a bare market title (not a team mid-list)
                if ln in ("HUB", "Vinner") or "Over/Under" in ln or "Totalt" in ln or "Handikap" in ln or "Begge" in ln or "sett" in ln.lower() or "game" in ln.lower() or "Korrekt" in ln or "Dobbel" in ln or "Ender" in ln or "omgang" in ln.lower():
                    flush()
                    market = ln
                elif not outcomes and ln not in ("MAIN",):
                    # start of HUB block often: HUB then teams
                    if ln == "HUB":
                        flush()
                        market = "HUB"
            j += 1
        flush()

        # Split home/away from event "A - B"
        home, away = "", ""
        if " - " in meta["event"]:
            parts = meta["event"].split(" - ", 1)
            home, away = parts[0].strip(), parts[1].strip()

        kick = meta["kickoff"]
        kick_iso = ""
        if kick:
            # "2026-07-28 17:00" → iso +02:00 assumption CEST
            try:
                kick_iso = datetime.strptime(kick, "%Y-%m-%d %H:%M").strftime(
                    "%Y-%m-%dT%H:%M:00+02:00"
                )
            except ValueError:
                kick_iso = ""

        eid = f"inbox_{abs(hash(meta['event'] + kick)) % 10_000_000}"
        events.append(
            {
                "idfoevent": eid,
                "event": meta["event"],
                "sport": meta["sport"] or "Unknown",
                "sport_source": meta["sport_source"],
                "sport_confidence": meta["sport_confidence"],
                "competition": meta["competition"],
                "kickoff": kick,
                "kickoff_iso": kick_iso,
                "home": home,
                "away": away,
                "markets": markets,
            }
        )
    return events


def _is_float(s: str) -> bool:
    try:
        float(s.replace(",", "."))
        return True
    except ValueError:
        return False


def merge_unique(events: list[dict]) -> list[dict]:
    by_key: dict[tuple, dict] = {}
    for e in events:
        key = (e.get("event", ""), e.get("kickoff", ""), e.get("sport", ""))
        prev = by_key.get(key)
        if not prev or len(e.get("markets") or []) > len(prev.get("markets") or []):
            by_key[key] = e
    return list(by_key.values())


def main() -> None:
    inbox = resolve_odds_dir()
    files = sorted(inbox.glob("current_odds*.txt"))
    if not files:
        print(f"No current_odds*.txt in {inbox}")
        return
    all_ev: list[dict] = []
    for f in files:
        text = f.read_text(encoding="utf-8", errors="replace")
        evs = parse_dump(text)
        print(f"{f.name}: {len(evs)} events")
        all_ev.extend(evs)
    merged = merge_unique(all_ev)
    OUT_LATEST.parent.mkdir(parents=True, exist_ok=True)
    OUT_ART.parent.mkdir(parents=True, exist_ok=True)
    payload = merged
    raw = json.dumps(payload, ensure_ascii=False, indent=2)
    OUT_LATEST.write_text(raw + "\n", encoding="utf-8")
    OUT_ART.write_text(raw + "\n", encoding="utf-8")
    newest = max(files, key=lambda p: p.stat().st_mtime)
    meta = {
        "collected_at": datetime.now(timezone.utc).isoformat(),
        "n_events": len(merged),
        "by_sport": {},
        "source": "inbox_txt_converter",
        "odds_dir": str(inbox),
        "files": [f.name for f in files],
        "newest_raw_file": newest.name,
        "newest_raw_mtime": newest.stat().st_mtime,
        "newest_raw_mtime_iso": datetime.fromtimestamp(
            newest.stat().st_mtime, tz=timezone.utc
        ).isoformat(),
    }
    for e in merged:
        s = e.get("sport") or "Unknown"
        meta["by_sport"][s] = meta["by_sport"].get(s, 0) + 1
    (OUT_LATEST.parent / "latest_meta.json").write_text(
        json.dumps(meta, indent=2) + "\n", encoding="utf-8"
    )
    print(f"Wrote {len(merged)} events → {OUT_LATEST} and {OUT_ART}")
    _clear_sport_index_cache()


if __name__ == "__main__":
    main()
