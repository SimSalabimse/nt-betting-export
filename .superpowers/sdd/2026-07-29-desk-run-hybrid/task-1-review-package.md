# Review package Task 1
BASE: b6abc635922eb362ea9fbd44dba7cb84933c88c1
HEAD: fc5e59dc0f3879be2ae8f2e4ca7870eab351aadf

## log
fc5e59d feat(collector): pure NT dump helpers ported from nt-desk


## stat
 nt_bridge/collector.py       | 216 +++++++++++++++++++++++++++++++++++++++++++
 tests/test_collector_unit.py |  51 ++++++++++
 2 files changed, 267 insertions(+)


## diff
diff --git a/nt_bridge/collector.py b/nt_bridge/collector.py
new file mode 100644
index 0000000..17bb0a3
--- /dev/null
+++ b/nt_bridge/collector.py
@@ -0,0 +1,216 @@
+"""
+Pure NT dump helpers ported from nt-desk (no network, no ntdesk imports).
+
+Fractional odds conversion, market/selection parsing, and NT-like text dump
+formatting for inbox odds files (Sport:, Kick-off:, Event: lines).
+"""
+from __future__ import annotations
+
+import re
+from datetime import datetime, timedelta, timezone
+from typing import Any
+
+CEST = timezone(timedelta(hours=2))
+
+
+def utc_now() -> str:
+    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")
+
+
+def frac_to_decimal(up: Any, down: Any) -> float | None:
+    try:
+        u, d = float(up), float(down)
+        if d == 0:
+            return None
+        v = round(1.0 + u / d, 2)
+        return v if 1.01 <= v <= 1000 else None
+    except (TypeError, ValueError):
+        return None
+
+
+def selection_odds(sel: dict) -> float | None:
+    for a, b in (
+        ("currentpriceup", "currentpricedown"),
+        ("priceup", "pricedown"),
+        ("hadpriceup", "hadpricedown"),
+    ):
+        if a in sel and b in sel:
+            dec = frac_to_decimal(sel[a], sel[b])
+            if dec is not None:
+                return dec
+    for k in ("decimalOdds", "price", "currentprice", "odds"):
+        if sel.get(k) is not None:
+            try:
+                v = float(sel[k])
+                if 1.01 <= v <= 1000:
+                    return round(v, 2)
+            except (TypeError, ValueError):
+                pass
+    return None
+
+
+def selection_name(sel: dict) -> str:
+    for k in ("name", "selectionname", "hadvalue", "shortname"):
+        if sel.get(k):
+            return str(sel[k]).strip()
+    return str(sel.get("idfoselection") or "?")
+
+
+def market_name(m: dict) -> str:
+    for k in ("name", "marketname", "typename"):
+        if m.get(k):
+            return str(m[k]).strip()
+    return str(m.get("idfomarkettype") or "market")
+
+
+def parse_markets(markets: list) -> list[dict]:
+    out: list[dict] = []
+    for m in markets or []:
+        if not isinstance(m, dict):
+            continue
+        mname = market_name(m)
+        outcomes = []
+        for s in m.get("selections") or m.get("foselections") or []:
+            if not isinstance(s, dict):
+                continue
+            o = selection_odds(s)
+            if o is None:
+                continue
+            outcomes.append({"outcome": selection_name(s), "odds": o})
+        if outcomes:
+            out.append({"market": mname, "outcomes": outcomes})
+    return out
+
+
+def parse_ts(ts: Any) -> datetime | None:
+    """Parse ISO-ish kickoff strings into CEST-aware datetime."""
+    if not ts:
+        return None
+    s = str(ts).strip()
+    try:
+        if s.endswith("Z"):
+            s = s[:-1] + "+00:00"
+        m = re.match(
+            r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?)([+-]\d{2})(\d{2})$", s
+        )
+        if m:
+            s = f"{m.group(1)}{m.group(2)}:{m.group(3)}"
+        dt = datetime.fromisoformat(s)
+        if dt.tzinfo is None:
+            dt = dt.replace(tzinfo=CEST)
+        return dt.astimezone(CEST)
+    except ValueError:
+        return None
+
+
+def format_nt_dump(events: list[dict]) -> str:
+    """NT-like text dump for odds_parse (HUB/Vinner openers + Sport tags).
+
+    Emits Sport:, Kick-off: (YYYY-MM-DD HH:MM), Event: lines matching
+    existing inbox dumps.
+    """
+    lines: list[str] = []
+    for ev in events:
+        sport = ev.get("sport") or "Unknown"
+        markets = ev.get("markets") or []
+        home = (ev.get("home") or "").strip()
+        away = (ev.get("away") or "").strip()
+
+        hub = next(
+            (
+                m
+                for m in markets
+                if m["market"] in ("HUB", "Ekstraomganger: Vinner")
+                or str(m["market"]).upper().startswith("HUB")
+            ),
+            None,
+        )
+        two_way = next(
+            (
+                m
+                for m in markets
+                if m["market"] == "Vinner"
+                or str(m["market"]).lower().startswith("vinner")
+                or "inkludert overtid" in str(m["market"]).lower()
+            ),
+            None,
+        )
+
+        if hub and len(hub["outcomes"]) >= 2:
+            lines.append("HUB")
+            by_name = {o["outcome"]: o["odds"] for o in hub["outcomes"]}
+            if home and home in by_name:
+                lines.append(home)
+                lines.append(str(by_name[home]))
+            else:
+                for o in hub["outcomes"]:
+                    if o["outcome"].lower() not in ("uavgjort", "draw", "x"):
+                        lines.append(o["outcome"])
+                        lines.append(str(o["odds"]))
+                        break
+            draw = next(
+                (k for k in by_name if k.lower() in ("uavgjort", "draw", "x")), None
+            )
+            if draw:
+                lines.append(draw)
+                lines.append(str(by_name[draw]))
+            if away and away in by_name:
+                lines.append(away)
+                lines.append(str(by_name[away]))
+            else:
+                names = [
+                    o["outcome"]
+                    for o in hub["outcomes"]
+                    if o["outcome"].lower() not in ("uavgjort", "draw", "x")
+                ]
+                if len(names) >= 2 and names[1] not in lines:
+                    lines.append(names[1])
+                    lines.append(str(by_name[names[1]]))
+        elif two_way and len(two_way["outcomes"]) >= 2:
+            mname = two_way["market"]
+            lines.append(
+                mname if "inkludert overtid" in mname.lower() else "Vinner"
+            )
+            for o in two_way["outcomes"][:2]:
+                lines.append(o["outcome"])
+                lines.append(str(o["odds"]))
+        else:
+            lines.append("Vinner")
+            lines.append(home or "Home")
+            first = markets[0]["outcomes"][0]["odds"] if markets else 1.01
+            lines.append(str(first))
+            lines.append(away or "Away")
+            second = (
+                markets[0]["outcomes"][1]["odds"]
+                if markets and len(markets[0]["outcomes"]) > 1
+                else 1.01
+            )
+            lines.append(str(second))
+
+        lines.append(f"Sport: {sport}")
+        if ev.get("is_live"):
+            lines.append("LIVE")
+        lines.append(f"Event: {ev.get('event')}")
+        ko = ev.get("kickoff_dt") or parse_ts(ev.get("kickoff"))
+        if isinstance(ko, datetime):
+            lines.append(f"Kick-off: {ko.strftime('%Y-%m-%d %H:%M')}")
+        elif ev.get("kickoff"):
+            lines.append(f"Kick-off: {str(ev['kickoff']).replace('T', ' ')[:16]}")
+        if ev.get("idfoevent"):
+            lines.append(f"idfoevent: {ev['idfoevent']}")
+        if ev.get("tournament"):
+            lines.append(f"Competition: {ev['tournament']}")
+
+        opener = hub or two_way
+        opener_name = opener["market"] if opener else ""
+        for m in markets:
+            if opener and m["market"] == opener_name:
+                continue
+            lines.append(m["market"])
+            for o in m["outcomes"]:
+                lines.append(o["outcome"])
+                lines.append(str(o["odds"]))
+        lines.append("")
+        lines.append("")
+        lines.append("")
+    return "\n".join(lines).rstrip() + "\n"
diff --git a/tests/test_collector_unit.py b/tests/test_collector_unit.py
new file mode 100644
index 0000000..073c871
--- /dev/null
+++ b/tests/test_collector_unit.py
@@ -0,0 +1,51 @@
+"""Unit tests for pure NT dump collector helpers (no network)."""
+from nt_bridge.collector import frac_to_decimal, selection_odds, parse_markets, format_nt_dump
+
+
+def test_frac_to_decimal():
+    assert frac_to_decimal(1, 1) == 2.0
+    assert frac_to_decimal(4, 5) == 1.8
+
+
+def test_selection_odds_fields():
+    assert selection_odds({"priceup": 4, "pricedown": 5}) == 1.8
+    assert selection_odds({"currentpriceup": 1, "currentpricedown": 1}) == 2.0
+
+
+def test_parse_markets():
+    mk = parse_markets([{
+        "name": "HUB",
+        "selections": [
+            {"name": "Home", "priceup": 4, "pricedown": 5},
+            {"name": "Uavgjort", "priceup": 5, "pricedown": 2},
+            {"name": "Away", "priceup": 3, "pricedown": 1},
+        ],
+    }])
+    assert len(mk) == 1 and len(mk[0]["outcomes"]) == 3
+
+
+def test_format_dump_has_sport_kickoff_event():
+    events = [{
+        "idfoevent": "1",
+        "event": "Home - Away",
+        "home": "Home",
+        "away": "Away",
+        "sport": "Football",
+        "kickoff": "2026-07-28T18:00:00+02:00",
+        "is_live": False,
+        "markets": [{
+            "market": "HUB",
+            "outcomes": [
+                {"outcome": "Home", "odds": 1.8},
+                {"outcome": "Uavgjort", "odds": 3.5},
+                {"outcome": "Away", "odds": 4.2},
+            ],
+        }],
+    }]
+    dump = format_nt_dump(events)
+    assert "Sport: Football" in dump
+    assert "Event: Home - Away" in dump
+    assert "Kick-off:" in dump
+    assert "HUB" in dump
+    # Human form YYYY-MM-DD HH:MM when parsing ISO kickoff
+    assert "Kick-off: 2026-07-28 18:00" in dump

