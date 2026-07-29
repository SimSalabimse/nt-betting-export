"""
NT Oddsen collector — pure dump helpers + network collect + explicit kickoff windows.

Self-contained port from nt-desk (no ntdesk imports). Personal-use, rate-limited.
Manual inbox paste remains a perfect fallback.
"""
from __future__ import annotations

import json
import re
import time
import urllib.error
import urllib.request
from concurrent.futures import ThreadPoolExecutor, as_completed
from datetime import date, datetime, timedelta, timezone
from pathlib import Path
from typing import Any

CEST = timezone(timedelta(hours=2))
try:
    from zoneinfo import ZoneInfo

    OSLO_TZ = ZoneInfo("Europe/Oslo")
except Exception:  # pragma: no cover — tzdata / zoneinfo unavailable
    OSLO_TZ = CEST

ROOT = Path(__file__).resolve().parent.parent

DEFAULT_API = "https://www-opr1.sport2.norsk-tipping.no/services/content/get"
DEFAULT_HEADERS = {
    "User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) Chrome/120.0.0.0",
    "Accept": "application/json",
    "Content-Type": "application/json",
    "poseidon": "oddsen",
    "Origin": "https://www.norsk-tipping.no",
    "Referer": "https://www.norsk-tipping.no/sport/oddsen/sportsbook/",
}

CODE_MAP = {
    "FBL": "Football",
    "HBL": "Handball",
    "IHO": "Ice Hockey",
    "HKY": "Ice Hockey",
    "BKB": "Basketball",
    "TEN": "Tennis",
    "TNS": "Tennis",
    "BSB": "Baseball",
    "CSG": "Counter-Strike",
    "CST": "Counter-Strike",
    "DOT": "Dota 2",
    "LOL": "LoL",
    "SNK": "Snooker",
    "SNR": "Snooker",
    "DAR": "Darts",
    "DRT": "Darts",
    "VOL": "Volleyball",
    "AFB": "American Football",
    "MMA": "MMA",
    "BOX": "Boxing",
}


# ---------------------------------------------------------------------------
# Pure helpers (Task 1)
# ---------------------------------------------------------------------------


def utc_now() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def frac_to_decimal(up: Any, down: Any) -> float | None:
    try:
        u, d = float(up), float(down)
        if d == 0:
            return None
        v = round(1.0 + u / d, 2)
        return v if 1.01 <= v <= 1000 else None
    except (TypeError, ValueError):
        return None


def selection_odds(sel: dict) -> float | None:
    for a, b in (
        ("currentpriceup", "currentpricedown"),
        ("priceup", "pricedown"),
        ("hadpriceup", "hadpricedown"),
    ):
        if a in sel and b in sel:
            dec = frac_to_decimal(sel[a], sel[b])
            if dec is not None:
                return dec
    for k in ("decimalOdds", "price", "currentprice", "odds"):
        if sel.get(k) is not None:
            try:
                v = float(sel[k])
                if 1.01 <= v <= 1000:
                    return round(v, 2)
            except (TypeError, ValueError):
                pass
    return None


def selection_name(sel: dict) -> str:
    for k in ("name", "selectionname", "hadvalue", "shortname"):
        if sel.get(k):
            return str(sel[k]).strip()
    return str(sel.get("idfoselection") or "?")


def market_name(m: dict) -> str:
    for k in ("name", "marketname", "typename"):
        if m.get(k):
            return str(m[k]).strip()
    return str(m.get("idfomarkettype") or "market")


def parse_markets(markets: list) -> list[dict]:
    out: list[dict] = []
    for m in markets or []:
        if not isinstance(m, dict):
            continue
        mname = market_name(m)
        outcomes = []
        for s in m.get("selections") or m.get("foselections") or []:
            if not isinstance(s, dict):
                continue
            o = selection_odds(s)
            if o is None:
                continue
            outcomes.append({"outcome": selection_name(s), "odds": o})
        if outcomes:
            out.append({"market": mname, "outcomes": outcomes})
    return out


def parse_ts(ts: Any) -> datetime | None:
    """Parse ISO-ish kickoff strings into CEST-aware datetime."""
    if not ts:
        return None
    s = str(ts).strip()
    try:
        if s.endswith("Z"):
            s = s[:-1] + "+00:00"
        m = re.match(
            r"(\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}(?:\.\d+)?)([+-]\d{2})(\d{2})$", s
        )
        if m:
            s = f"{m.group(1)}{m.group(2)}:{m.group(3)}"
        # Human form "YYYY-MM-DD HH:MM" (no T)
        if " " in s and "T" not in s and re.match(r"\d{4}-\d{2}-\d{2} ", s):
            s = s.replace(" ", "T", 1)
        dt = datetime.fromisoformat(s)
        if dt.tzinfo is None:
            dt = dt.replace(tzinfo=CEST)
        return dt.astimezone(CEST)
    except ValueError:
        return None


def format_nt_dump(events: list[dict]) -> str:
    """NT-like text dump for odds_parse (HUB/Vinner openers + Sport tags).

    Emits Sport:, Kick-off: (YYYY-MM-DD HH:MM), Event: lines matching
    existing inbox dumps.
    """
    lines: list[str] = []
    for ev in events:
        sport = ev.get("sport") or "Unknown"
        markets = ev.get("markets") or []
        home = (ev.get("home") or "").strip()
        away = (ev.get("away") or "").strip()

        hub = next(
            (
                m
                for m in markets
                if m["market"] in ("HUB", "Ekstraomganger: Vinner")
                or str(m["market"]).upper().startswith("HUB")
            ),
            None,
        )
        two_way = next(
            (
                m
                for m in markets
                if m["market"] == "Vinner"
                or str(m["market"]).lower().startswith("vinner")
                or "inkludert overtid" in str(m["market"]).lower()
            ),
            None,
        )

        if hub and len(hub["outcomes"]) >= 2:
            lines.append("HUB")
            by_name = {o["outcome"]: o["odds"] for o in hub["outcomes"]}
            if home and home in by_name:
                lines.append(home)
                lines.append(str(by_name[home]))
            else:
                for o in hub["outcomes"]:
                    if o["outcome"].lower() not in ("uavgjort", "draw", "x"):
                        lines.append(o["outcome"])
                        lines.append(str(o["odds"]))
                        break
            draw = next(
                (k for k in by_name if k.lower() in ("uavgjort", "draw", "x")), None
            )
            if draw:
                lines.append(draw)
                lines.append(str(by_name[draw]))
            if away and away in by_name:
                lines.append(away)
                lines.append(str(by_name[away]))
            else:
                names = [
                    o["outcome"]
                    for o in hub["outcomes"]
                    if o["outcome"].lower() not in ("uavgjort", "draw", "x")
                ]
                if len(names) >= 2 and names[1] not in lines:
                    lines.append(names[1])
                    lines.append(str(by_name[names[1]]))
        elif two_way and len(two_way["outcomes"]) >= 2:
            mname = two_way["market"]
            lines.append(
                mname if "inkludert overtid" in mname.lower() else "Vinner"
            )
            for o in two_way["outcomes"][:2]:
                lines.append(o["outcome"])
                lines.append(str(o["odds"]))
        else:
            lines.append("Vinner")
            lines.append(home or "Home")
            first = markets[0]["outcomes"][0]["odds"] if markets else 1.01
            lines.append(str(first))
            lines.append(away or "Away")
            second = (
                markets[0]["outcomes"][1]["odds"]
                if markets and len(markets[0]["outcomes"]) > 1
                else 1.01
            )
            lines.append(str(second))

        lines.append(f"Sport: {sport}")
        if ev.get("is_live"):
            lines.append("LIVE")
        lines.append(f"Event: {ev.get('event')}")
        ko = ev.get("kickoff_dt") or parse_ts(ev.get("kickoff"))
        if isinstance(ko, datetime):
            lines.append(f"Kick-off: {ko.strftime('%Y-%m-%d %H:%M')}")
        elif ev.get("kickoff"):
            lines.append(f"Kick-off: {str(ev['kickoff']).replace('T', ' ')[:16]}")
        if ev.get("idfoevent"):
            lines.append(f"idfoevent: {ev['idfoevent']}")
        if ev.get("tournament"):
            lines.append(f"Competition: {ev['tournament']}")

        opener = hub or two_way
        opener_name = opener["market"] if opener else ""
        for m in markets:
            if opener and m["market"] == opener_name:
                continue
            lines.append(m["market"])
            for o in m["outcomes"]:
                lines.append(o["outcome"])
                lines.append(str(o["odds"]))
        lines.append("")
        lines.append("")
        lines.append("")
    return "\n".join(lines).rstrip() + "\n"


# ---------------------------------------------------------------------------
# Explicit Europe/Oslo window (Task 2)
# ---------------------------------------------------------------------------


def parse_oslo_hhmm(s: str, day: date | str) -> datetime:
    """Parse HH:MM (or H:MM) on a given calendar day as Europe/Oslo."""
    s = str(s).strip()
    if isinstance(day, str):
        d = date.fromisoformat(day[:10])
    else:
        d = day
    m = re.fullmatch(r"(\d{1,2}):(\d{2})", s)
    if not m:
        raise ValueError(f"expected HH:MM, got {s!r}")
    h, mi = int(m.group(1)), int(m.group(2))
    if not (0 <= h <= 23 and 0 <= mi <= 59):
        raise ValueError(f"invalid time {s!r}")
    return datetime(d.year, d.month, d.day, h, mi, tzinfo=OSLO_TZ)


def parse_oslo_window(
    window_from: str,
    window_to: str,
    day: str | date | None = None,
) -> tuple[datetime, datetime]:
    """
    Parse kickoff window bounds in Europe/Oslo.

    Accepts HH:MM (uses day, default today Oslo) or YYYY-MM-DD HH:MM / ISO-ish.
    Uses ZoneInfo("Europe/Oslo") when available, else fixed CEST (+02) fallback.
    """
    if day is None:
        day_d = datetime.now(OSLO_TZ).date()
    elif isinstance(day, date) and not isinstance(day, datetime):
        day_d = day
    else:
        day_d = date.fromisoformat(str(day)[:10])

    def _one(raw: str) -> datetime:
        raw = str(raw).strip()
        if re.fullmatch(r"\d{1,2}:\d{2}", raw):
            return parse_oslo_hhmm(raw, day_d)
        # Full datetime forms
        if re.match(r"\d{4}-\d{2}-\d{2}", raw):
            if "T" not in raw and " " in raw:
                raw = raw.replace(" ", "T", 1)
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}", raw):
                # date only → start of day
                d = date.fromisoformat(raw)
                return datetime(d.year, d.month, d.day, 0, 0, tzinfo=OSLO_TZ)
            # append seconds if needed
            if re.fullmatch(r"\d{4}-\d{2}-\d{2}T\d{1,2}:\d{2}", raw):
                raw = raw + ":00"
            dt = parse_ts(raw)
            if dt is None:
                raise ValueError(f"unparseable window bound {raw!r}")
            return dt
        raise ValueError(f"unparseable window bound {raw!r}")

    start, end = _one(window_from), _one(window_to)
    # Overnight HH:MM windows: e.g. from=19:10 to=01:00 → end rolls to next calendar day
    if end < start and re.fullmatch(r"\d{1,2}:\d{2}", str(window_to).strip()):
        end = end + timedelta(days=1)
    if end < start:
        raise ValueError(f"window_to {end.isoformat()} before window_from {start.isoformat()}")
    return start, end


def filter_events_by_kickoff(
    events: list[dict],
    start: datetime,
    end: datetime,
) -> list[dict]:
    """Keep events whose kickoff is within [start, end] inclusive."""
    if start.tzinfo is None:
        start = start.replace(tzinfo=CEST)
    else:
        start = start.astimezone(CEST)
    if end.tzinfo is None:
        end = end.replace(tzinfo=CEST)
    else:
        end = end.astimezone(CEST)

    out: list[dict] = []
    for ev in events or []:
        ko = ev.get("kickoff_dt")
        if not isinstance(ko, datetime):
            ko = parse_ts(ev.get("kickoff"))
        if ko is None:
            continue
        if ko.tzinfo is None:
            ko = ko.replace(tzinfo=CEST)
        else:
            ko = ko.astimezone(CEST)
        if start <= ko <= end:
            out.append(ev)
    return out


# ---------------------------------------------------------------------------
# Network client + normalize (ported from nt-desk)
# ---------------------------------------------------------------------------


class RateLimiter:
    def __init__(self, min_interval: float = 0.15) -> None:
        self.min_interval = max(0.05, float(min_interval))
        self._last = 0.0

    def wait(self) -> None:
        now = time.monotonic()
        gap = self._last + self.min_interval - now
        if gap > 0:
            time.sleep(gap)
        self._last = time.monotonic()


def collector_cfg(cfg: dict[str, Any]) -> dict[str, Any]:
    return dict(cfg.get("collector") or {})


def call_api(
    content_type: str,
    content_id: str,
    *,
    api_url: str = DEFAULT_API,
    headers: dict[str, str] | None = None,
    limiter: RateLimiter | None = None,
    retries: int = 2,
    timeout: int = 60,
) -> dict[str, Any]:
    if limiter:
        limiter.wait()
    body = json.dumps(
        {
            "contentId": {"type": content_type, "id": str(content_id)},
            "clientContext": {"language": "NO", "ipAddress": "0.0.0.0"},
        }
    ).encode("utf-8")
    hdrs = dict(headers or DEFAULT_HEADERS)
    last: Exception | None = None
    for attempt in range(retries + 1):
        try:
            req = urllib.request.Request(api_url, data=body, headers=hdrs, method="POST")
            with urllib.request.urlopen(req, timeout=timeout) as resp:
                return json.loads(resp.read().decode("utf-8"))
        except (urllib.error.URLError, TimeoutError, json.JSONDecodeError, OSError) as e:
            last = e
            time.sleep(0.3 * (attempt + 1))
    return {"errorType": "REQUEST_FAILED", "data": [], "error": str(last)}


def sport_label(raw: dict, nav: str | None = None) -> str:
    code = str(raw.get("idfosporttype") or "").upper()
    code = re.sub(r"RAT\d+$", "", code)
    if code in CODE_MAP:
        return CODE_MAP[code]
    name = (
        raw.get("sporttypename")
        or raw.get("sportName")
        or raw.get("sportname")
        or nav
        or code
        or "Unknown"
    )
    name = re.sub(r"\s+Rating\s+\d+\s*$", "", str(name), flags=re.I).strip()
    return name or "Unknown"


def normalize_event(raw: dict, *, source: str, is_live: bool = False) -> dict | None:
    markets = parse_markets(raw.get("markets") or [])
    if not markets:
        return None
    home = raw.get("participantname_home") or ""
    away = raw.get("participantname_away") or ""
    name = raw.get("name") or raw.get("eventname")
    if not name and home and away:
        name = f"{home} - {away}"
    if not name:
        return None
    eid = str(raw.get("idfoevent") or "")
    ko = parse_ts(raw.get("tsstart"))
    return {
        "idfoevent": eid,
        "event": str(name).strip(),
        "home": home,
        "away": away,
        "sport": sport_label(raw),
        "sport_code": str(raw.get("idfosporttype") or ""),
        "tournament": raw.get("tournamentname") or "",
        "kickoff": ko.isoformat() if ko else (raw.get("tsstart") or ""),
        "kickoff_dt": ko,
        "istradable": bool(raw.get("istradable", True)),
        "source": source,
        "is_live": is_live,
        "n_markets": len(markets),
        "markets": markets,
    }


def _count_sport(events: list[dict]) -> dict[str, int]:
    c: dict[str, int] = {}
    for e in events:
        s = e.get("sport") or "Unknown"
        c[s] = c.get(s, 0) + 1
    return c


def events_to_serializable(events: list[dict]) -> list[dict]:
    """Drop non-JSON kickoff_dt."""
    out = []
    for e in events:
        d = {k: v for k, v in e.items() if k != "kickoff_dt"}
        out.append(d)
    return out


# ---- Live ----


def collect_live(
    cfg: dict[str, Any],
    *,
    sport_filter: str | None = None,
    limiter: RateLimiter | None = None,
) -> tuple[list[dict], dict[str, Any]]:
    cc = collector_cfg(cfg)
    api = cc.get("api_url") or DEFAULT_API
    headers = dict(DEFAULT_HEADERS)
    if cc.get("user_agent"):
        headers["User-Agent"] = str(cc["user_agent"])
    limiter = limiter or RateLimiter(float(cc.get("rate_limit_seconds", 0.15)))
    max_events = int(cc.get("max_live_events", 80))
    audit: dict[str, Any] = {
        "mode": "live",
        "sports": [],
        "errors": [],
        "n_events": 0,
    }
    events_out: list[dict] = []

    sports_payload = call_api(
        "inplaySportListBySportType", "", api_url=api, headers=headers, limiter=limiter
    )
    sports = sports_payload.get("data") or []
    if not isinstance(sports, list):
        sports = []
        audit["errors"].append("inplaySportList empty/fail")

    for s in sports:
        if not isinstance(s, dict):
            continue
        code = str(s.get("idfosporttype") or "")
        audit["sports"].append(
            {
                "code": code,
                "name": s.get("sporttypename") or code,
                "numEvents": s.get("numEvents"),
            }
        )
        if sport_filter and code.upper() != sport_filter.upper():
            continue

        thin_payload = call_api(
            "liveDataSummaryAdvancedListBySportType",
            code,
            api_url=api,
            headers=headers,
            limiter=limiter,
        )
        thin = thin_payload.get("data") or []
        if not isinstance(thin, list):
            continue
        for tev in thin:
            if not isinstance(tev, dict):
                continue
            if len(events_out) >= max_events:
                break
            eid = str(tev.get("idfoevent") or "")
            if not eid:
                continue
            full_payload = call_api(
                "eventFullMarkets",
                eid,
                api_url=api,
                headers=headers,
                limiter=limiter,
            )
            full = full_payload.get("data")
            if isinstance(full, dict) and (full.get("markets") or []):
                n = normalize_event(full, source="eventFullMarkets", is_live=True)
            else:
                n = normalize_event(tev, source="liveDataSummary", is_live=True)
            if n:
                events_out.append(n)
        if len(events_out) >= max_events:
            break

    audit["n_events"] = len(events_out)
    audit["by_sport"] = _count_sport(events_out)
    return events_out, audit


# ---- Prematch (navigation → event groups) ----


def compute_prematch_window(
    cfg: dict[str, Any], now: datetime | None = None
) -> tuple[datetime, datetime, datetime]:
    cc = collector_cfg(cfg)
    if now is None:
        now = datetime.now(CEST)
    elif now.tzinfo is None:
        now = now.replace(tzinfo=CEST)
    else:
        now = now.astimezone(CEST)
    buf = int(cc.get("prematch_buffer_minutes", 40))
    hour = int(cc.get("prematch_horizon_next_day_hour", 17))
    min_ko = now + timedelta(minutes=buf)
    max_ko = (now + timedelta(days=1)).replace(
        hour=hour, minute=0, second=0, microsecond=0
    )
    return now, min_ko, max_ko


def collect_prematch(
    cfg: dict[str, Any],
    *,
    limiter: RateLimiter | None = None,
    start: datetime | None = None,
    end: datetime | None = None,
) -> tuple[list[dict], dict[str, Any]]:
    """Collect prematch events. Prefer explicit start/end kickoff window when given."""
    cc = collector_cfg(cfg)
    api = cc.get("api_url") or DEFAULT_API
    region = str(cc.get("region") or "1355")
    headers = dict(DEFAULT_HEADERS)
    if cc.get("user_agent"):
        headers["User-Agent"] = str(cc["user_agent"])
    limiter = limiter or RateLimiter(float(cc.get("rate_limit_seconds", 0.15)))
    workers = int(cc.get("max_workers", 8))
    max_events = int(cc.get("max_prematch_events", 200))

    if start is not None and end is not None:
        now = datetime.now(CEST)
        min_ko = start.astimezone(CEST) if start.tzinfo else start.replace(tzinfo=CEST)
        max_ko = end.astimezone(CEST) if end.tzinfo else end.replace(tzinfo=CEST)
    else:
        now, min_ko, max_ko = compute_prematch_window(cfg)

    audit: dict[str, Any] = {
        "mode": "prematch",
        "window": {
            "now": now.isoformat(),
            "min_ko": min_ko.isoformat(),
            "max_ko": max_ko.isoformat(),
        },
        "errors": [],
        "n_roots": 0,
        "root_names": [],
        "n_market_groups": 0,
        "n_events": 0,
    }

    nav = call_api(
        "boNavigationTree", region, api_url=api, headers=headers, limiter=limiter
    )
    nav_data = nav.get("data") or []
    if not isinstance(nav_data, list):
        audit["errors"].append(f"nav tree fail: {nav.get('errorType')}")
        return [], audit

    sport_names = {
        "fotball",
        "football",
        "tennis",
        "basketball",
        "baseball",
        "ishockey",
        "ice hockey",
        "håndball",
        "handball",
        "darts",
        "snooker",
        "counter-strike",
        "dota 2",
        "league of legends",
        "volleyball",
        "amerikansk fotball",
        "mma fighting",
        "golf",
        "formel 1",
        "sykkel",
        "esports",
    }
    roots: list[dict] = []
    seen_root: set[str] = set()
    for t in nav_data:
        if not isinstance(t, dict):
            continue
        name = (t.get("name") or "").strip()
        nid = t.get("idfwbonavigation")
        types = [str(x).upper() for x in (t.get("idfwbonavigationtypes") or [])]
        if not nid:
            continue
        low = name.lower()
        is_sport = "SPORT" in types or any(
            low == sn or low.startswith(sn) for sn in sport_names
        )
        is_feat = name in (
            "Populære",
            "Eliteserien",
            "Prem. League",
            "OBOS-ligaen",
            "Toppserien",
            "VM 2026",
        )
        if is_sport or is_feat:
            key = str(nid)
            if key not in seen_root:
                seen_root.add(key)
                roots.append(
                    {
                        "id": key,
                        "name": name,
                        "featured": is_feat and not is_sport,
                    }
                )

    roots = roots[:60]
    audit["n_roots"] = len(roots)
    audit["root_names"] = [r["name"] for r in roots[:30]]
    mg_ids: dict[str, dict] = {}

    def fetch_nav(nid: str) -> tuple[str, dict]:
        return nid, call_api(
            "boNavigationList",
            f"{region}/{nid}",
            api_url=api,
            headers=headers,
            limiter=limiter,
        )

    d0: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(fetch_nav, r["id"]) for r in roots]
        for fut in as_completed(futs):
            nid, payload = fut.result()
            d0[nid] = payload

    def _rr_cap(
        items_by_key: dict[str, list[tuple[str, str | None]]], cap: int
    ) -> list[tuple[str, str | None]]:
        """Round-robin by sport so Fotball cannot monopolize depth caps."""
        out: list[tuple[str, str | None]] = []
        keys = list(items_by_key.keys())
        idx = {k: 0 for k in keys}
        while len(out) < cap and any(idx[k] < len(items_by_key[k]) for k in keys):
            for k in keys:
                i = idx[k]
                if i < len(items_by_key[k]):
                    out.append(items_by_key[k][i])
                    idx[k] = i + 1
                if len(out) >= cap:
                    break
        return out

    depth1_by: dict[str, list[tuple[str, str | None]]] = {}
    for root in roots:
        payload = d0.get(root["id"]) or {}
        sctx = root["name"] if not root.get("featured") else None
        mgs, children = _extract_mgs(payload, sctx)
        for mg in mgs:
            mg_ids[mg["id"]] = mg
        sport_key = str(sctx or root["name"] or "Unknown")
        for ch in children:
            depth1_by.setdefault(sport_key, []).append((ch["id"], sctx))

    depth1_cap = int(cc.get("nav_depth1_cap", 400))
    depth1 = _rr_cap(depth1_by, depth1_cap)
    audit["depth1_by_sport"] = {k: len(v) for k, v in depth1_by.items()}
    audit["depth1_fetched"] = len(depth1)

    d1: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(fetch_nav, nid) for nid, _ in depth1]
        for fut in as_completed(futs):
            nid, payload = fut.result()
            d1[nid] = payload

    ctx_d1 = {nid: s for nid, s in depth1}
    depth2_by: dict[str, list[tuple[str, str | None]]] = {}
    for nid, payload in d1.items():
        sctx = ctx_d1.get(nid)
        mgs, children = _extract_mgs(payload, sctx)
        for mg in mgs:
            mg_ids[mg["id"]] = mg
        sport_key = str(sctx or "Unknown")
        for ch in children:
            # Tournament nodes often expose nummarkets without marketgroups yet
            if (
                ch.get("num_mg", 0) > 0
                or ch.get("num_events", 0) > 0
                or ch.get("num_markets", 0) > 0
            ):
                depth2_by.setdefault(sport_key, []).append((ch["id"], sctx))

    depth2_cap = int(cc.get("nav_depth2_cap", 500))
    depth2 = _rr_cap(depth2_by, depth2_cap)
    audit["depth2_by_sport"] = {k: len(v) for k, v in depth2_by.items()}
    audit["depth2_fetched"] = len(depth2)

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(fetch_nav, nid) for nid, _ in depth2]
        ctx2 = {nid: s for nid, s in depth2}
        for fut in as_completed(futs):
            nid, payload = fut.result()
            if payload.get("errorType"):
                continue
            mgs, _ = _extract_mgs(payload, ctx2.get(nid))
            for mg in mgs:
                mg_ids[mg["id"]] = mg

    audit["n_market_groups"] = len(mg_ids)
    mg_all = list(mg_ids.values())
    by_sport: dict[str, list[dict]] = {}
    for mg in mg_all:
        key = str(mg.get("sport_ctx") or "Unknown")
        by_sport.setdefault(key, []).append(mg)
    mg_list: list[dict] = []
    sports = list(by_sport.keys())
    idx = {s: 0 for s in sports}
    mg_cap = int(cc.get("max_event_groups", 280))
    while len(mg_list) < mg_cap and any(idx[s] < len(by_sport[s]) for s in sports):
        for s in sports:
            i = idx[s]
            if i < len(by_sport[s]):
                mg_list.append(by_sport[s][i])
                idx[s] = i + 1
            if len(mg_list) >= mg_cap:
                break
    audit["n_mg_fetched"] = len(mg_list)
    audit["mg_sports"] = {s: len(v) for s, v in by_sport.items()}
    events_by_id: dict[str, dict] = {}

    def fetch_eg(mg: dict) -> list[dict]:
        payload = call_api(
            "eventGroup",
            mg["id"],
            api_url=api,
            headers=headers,
            limiter=limiter,
        )
        return _events_from_event_group(payload, mg.get("sport_ctx"))

    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(fetch_eg, mg) for mg in mg_list]
        for fut in as_completed(futs):
            try:
                for ev in fut.result():
                    eid = ev.get("idfoevent")
                    if eid and eid not in events_by_id:
                        events_by_id[eid] = ev
            except Exception as e:  # noqa: BLE001
                audit["errors"].append(str(e))

    # Keep all in-window events (do not break early by football order)
    kept: list[dict] = []
    for ev in events_by_id.values():
        ko = ev.get("kickoff_dt")
        if ko is None:
            continue
        if ko < min_ko or ko > max_ko:
            continue
        kept.append(ev)

    kept.sort(key=lambda e: e.get("kickoff_dt") or datetime.max.replace(tzinfo=CEST))
    if len(kept) > max_events:
        # Round-robin sports when capping so multi-sport is preserved
        by_sp: dict[str, list[dict]] = {}
        for e in kept:
            by_sp.setdefault(str(e.get("sport") or "Unknown"), []).append(e)
        capped: list[dict] = []
        sp_keys = list(by_sp.keys())
        sp_i = {s: 0 for s in sp_keys}
        while len(capped) < max_events and any(
            sp_i[s] < len(by_sp[s]) for s in sp_keys
        ):
            for s in sp_keys:
                i = sp_i[s]
                if i < len(by_sp[s]):
                    capped.append(by_sp[s][i])
                    sp_i[s] = i + 1
                if len(capped) >= max_events:
                    break
        kept = capped
        kept.sort(
            key=lambda e: e.get("kickoff_dt") or datetime.max.replace(tzinfo=CEST)
        )

    audit["n_events"] = len(kept)
    audit["by_sport"] = _count_sport(kept)
    audit["n_events_raw_in_window"] = sum(
        1
        for e in events_by_id.values()
        if e.get("kickoff_dt")
        and min_ko <= e["kickoff_dt"] <= max_ko  # type: ignore[operator]
    )
    return kept, audit


def _extract_mgs(
    payload: dict, sport_ctx: str | None
) -> tuple[list[dict], list[dict]]:
    data = payload.get("data") or {}
    if not isinstance(data, dict):
        return [], []
    name = (data.get("name") or "").strip()
    sctx = sport_ctx or name
    mgs: list[dict] = []
    for mg in data.get("marketgroups") or []:
        mgid = str(mg.get("idfwmarketgroup") or "")
        if mgid:
            mgs.append({"id": mgid, "name": mg.get("name") or name, "sport_ctx": sctx})
    for cat in data.get("marketgroupcategories") or []:
        for mg in cat.get("marketgroups") or []:
            mgid = str(mg.get("idfwmarketgroup") or "")
            if mgid:
                mgs.append(
                    {"id": mgid, "name": mg.get("name") or name, "sport_ctx": sctx}
                )
    children: list[dict] = []
    for ch in data.get("bonavigationnodes") or []:
        cid = ch.get("idfwbonavigation")
        if not cid:
            continue
        children.append(
            {
                "id": str(cid),
                "name": (ch.get("name") or "").strip(),
                "num_mg": int(ch.get("numfwmarketgroups") or 0),
                "num_events": int(ch.get("numevents") or ch.get("numEvents") or 0),
                "num_markets": int(ch.get("nummarkets") or ch.get("numMarkets") or 0),
            }
        )
    return mgs, children


def _events_from_event_group(payload: dict, sport_ctx: str | None) -> list[dict]:
    data = payload.get("data") or {}
    if not isinstance(data, dict):
        return []
    out: list[dict] = []
    for ev in data.get("events") or []:
        if not isinstance(ev, dict):
            continue
        if sport_ctx and not ev.get("sportName") and not ev.get("sportname"):
            ev = {**ev, "sportName": sport_ctx}
        n = normalize_event(ev, source="eventGroup", is_live=False)
        if n:
            out.append(n)
    if not out and data.get("markets"):
        by_eid: dict[str, list] = {}
        meta: dict[str, dict] = {}
        for m in data.get("markets") or []:
            if not isinstance(m, dict):
                continue
            eid = str(m.get("idfoevent") or "")
            if not eid:
                continue
            by_eid.setdefault(eid, []).append(m)
            if eid not in meta:
                meta[eid] = {
                    "idfoevent": eid,
                    "name": m.get("eventname"),
                    "tsstart": m.get("tsstart"),
                    "idfosporttype": m.get("idfosporttype"),
                    "sportname": m.get("sportname") or m.get("sportName") or sport_ctx,
                    "participantname_home": m.get("participantname_home"),
                    "participantname_away": m.get("participantname_away"),
                    "tournamentname": m.get("tournamentname"),
                    "markets": [],
                }
        for eid, mkts in by_eid.items():
            shell = {**meta[eid], "markets": mkts}
            n = normalize_event(shell, source="eventGroup_markets", is_live=False)
            if n:
                out.append(n)
    return out


def enrich_events_full_markets(
    cfg: dict[str, Any],
    events: list[dict],
    *,
    limiter: RateLimiter | None = None,
) -> tuple[list[dict], dict[str, Any]]:
    """Replace thin eventGroup HUB shells with eventFullMarkets (totals/HC/props).

    Without this, desk-run boards collapse to 1× HUB per match and selection
    cannot diversify (sports/types). Live path already used eventFullMarkets.
    """
    cc = collector_cfg(cfg)
    api = cc.get("api_url") or DEFAULT_API
    headers = dict(DEFAULT_HEADERS)
    if cc.get("user_agent"):
        headers["User-Agent"] = str(cc["user_agent"])
    limiter = limiter or RateLimiter(float(cc.get("rate_limit_seconds", 0.15)))
    workers = int(cc.get("max_workers", 8))
    # Cap enrich cost — full markets for every window event
    max_enrich = int(cc.get("max_full_market_events", 80))

    audit: dict[str, Any] = {
        "mode": "eventFullMarkets_enrich",
        "n_in": len(events),
        "n_enriched": 0,
        "n_failed": 0,
        "n_kept_thin": 0,
        "errors": [],
    }
    if not events:
        return [], audit

    thin_by_id: dict[str, dict] = {}
    order: list[str] = []
    no_id: list[dict] = []
    for e in events:
        eid = str(e.get("idfoevent") or "").strip()
        if not eid:
            no_id.append(e)
            continue
        if eid not in thin_by_id:
            order.append(eid)
            thin_by_id[eid] = e

    targets = order[:max_enrich]
    audit["n_targets"] = len(targets)

    def _fetch(eid: str) -> tuple[str, dict | None]:
        payload = call_api(
            "eventFullMarkets",
            eid,
            api_url=api,
            headers=headers,
            limiter=limiter,
        )
        full = payload.get("data")
        if isinstance(full, dict) and (full.get("markets") or []):
            n = normalize_event(full, source="eventFullMarkets", is_live=False)
            return eid, n
        return eid, None

    enriched: dict[str, dict] = {}
    with ThreadPoolExecutor(max_workers=workers) as ex:
        futs = [ex.submit(_fetch, eid) for eid in targets]
        for fut in as_completed(futs):
            try:
                eid, n = fut.result()
            except Exception as e:  # noqa: BLE001
                audit["errors"].append(str(e))
                audit["n_failed"] += 1
                continue
            if n is not None:
                # Preserve kickoff window metadata from thin shell if full lacks dt
                thin = thin_by_id.get(eid) or {}
                if not n.get("kickoff_dt") and thin.get("kickoff_dt"):
                    n["kickoff_dt"] = thin["kickoff_dt"]
                    n["kickoff"] = thin.get("kickoff") or n.get("kickoff")
                enriched[eid] = n
                audit["n_enriched"] += 1
            else:
                audit["n_failed"] += 1

    out: list[dict] = []
    for eid in order:
        if eid in enriched:
            out.append(enriched[eid])
        else:
            out.append(thin_by_id[eid])
            audit["n_kept_thin"] += 1
    out.extend(no_id)
    return out, audit


# ---------------------------------------------------------------------------
# Write paths + collect_all (Task 2)
# ---------------------------------------------------------------------------

# Real package root (not monkeypatched ROOT) — scripts live here.
_PKG_ROOT = Path(__file__).resolve().parent.parent
_converter_mod: Any | None = None


def _inbox_odds_converter() -> Any:
    """Load scripts/inbox_odds_to_structured.py (SSOT for structured odds shape)."""
    global _converter_mod
    if _converter_mod is not None:
        return _converter_mod
    import importlib.util

    path = _PKG_ROOT / "scripts" / "inbox_odds_to_structured.py"
    if not path.is_file():
        raise FileNotFoundError(f"missing dump converter: {path}")
    spec = importlib.util.spec_from_file_location(
        "nt_bridge_inbox_odds_to_structured", path
    )
    if spec is None or spec.loader is None:
        raise ImportError(f"cannot load dump converter: {path}")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    _converter_mod = mod
    return mod


def structured_events_from_dump(dump_text: str) -> list[dict]:
    """Rebuild Lumina/converter-shape events from NT dump text (SSOT parser)."""
    mod = _inbox_odds_converter()
    return mod.merge_unique(mod.parse_dump(dump_text or ""))


def write_collect_outputs(
    events: list[dict],
    *,
    window_from: str,
    window_to: str,
    live: bool,
    day: str | None = None,
    stamp: str | None = None,
    audits: list[dict] | None = None,
    now: datetime | None = None,
) -> dict[str, Any]:
    """
    Write dump then rebuild structured odds via dump parser SSOT under ROOT.

    Paths:
      nt-betting-tracker/inbox/odds/current_odds_{day}_{HHMM}.txt
      inbox/odds/ (if present — junction)
      data/odds/latest.json          ← converter shape (parse_dump)
      artifacts/odds_structured.json ← converter shape
      data/odds/collections/collection_{stamp}.json  ← rich collector audit
      data/odds/latest_meta.json
    """
    root = ROOT
    if now is None:
        now = datetime.now(CEST)
    elif now.tzinfo is None:
        now = now.replace(tzinfo=CEST)
    else:
        now = now.astimezone(CEST)

    day_str = day or now.strftime("%Y-%m-%d")
    if len(day_str) > 10:
        day_str = day_str[:10]
    hhmm = now.strftime("%H%M")
    if stamp is None:
        stamp = now.strftime("%Y%m%d_%H%M%S")

    classic_odds = root / "nt-betting-tracker" / "inbox" / "odds"
    classic_odds.mkdir(parents=True, exist_ok=True)
    dump_name = f"current_odds_{day_str}_{hhmm}.txt"
    dump_path = classic_odds / dump_name

    dump = format_nt_dump(events)
    dump_path.write_text(dump, encoding="utf-8")

    # Mirror to root inbox/odds if that path exists (junction or dir)
    junction_odds = root / "inbox" / "odds"
    if junction_odds.is_dir() and junction_odds.resolve() != classic_odds.resolve():
        try:
            (junction_odds / dump_name).write_text(dump, encoding="utf-8")
        except OSError:
            pass

    odds_dir = root / "data" / "odds"
    odds_dir.mkdir(parents=True, exist_ok=True)
    coll_dir = odds_dir / "collections"
    coll_dir.mkdir(parents=True, exist_ok=True)
    art = root / "artifacts"
    art.mkdir(parents=True, exist_ok=True)

    latest = odds_dir / "latest.json"
    structured_path = art / "odds_structured.json"
    n_collected = len(events)
    empty = n_collected == 0

    # Board SSOT: same shape as scripts/inbox_odds_to_structured.py
    # Never wipe a prior good board with an empty collect.
    if empty:
        board_events: list[dict] = []
        board_overwritten = False
    else:
        board_events = structured_events_from_dump(dump)
        board_json = json.dumps(board_events, ensure_ascii=False, indent=2) + "\n"
        latest.write_text(board_json, encoding="utf-8")
        structured_path.write_text(board_json, encoding="utf-8")
        board_overwritten = True

    # Audit: keep full collector-serializable payload (+ window / audits)
    serial = events_to_serializable(events)
    coll_path = coll_dir / f"collection_{stamp}.json"
    coll_path.write_text(
        json.dumps(
            {
                "collected_at": utc_now(),
                "window_from": window_from,
                "window_to": window_to,
                "live": live,
                "day": day_str,
                "n_events": n_collected,
                "n_events_board": len(board_events),
                "board_overwritten": board_overwritten,
                "audits": audits or [],
                "events": serial,
            },
            ensure_ascii=False,
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )

    by_sport: dict[str, int] = {}
    for e in board_events:
        s = e.get("sport") or "Unknown"
        by_sport[s] = by_sport.get(s, 0) + 1

    if empty:
        note = (
            "Empty collect: structured odds board not overwritten "
            "(data/odds/latest.json and artifacts/odds_structured.json preserved)."
        )
    else:
        note = (
            "Personal-use rate-limited collection. "
            "Structured odds rebuilt via inbox dump parser."
        )

    meta: dict[str, Any] = {
        "ok": not empty,
        "collected_at": utc_now(),
        "window_from": window_from,
        "window_to": window_to,
        "live": live,
        "day": day_str,
        "n_events": len(board_events),
        "n_events_collected": n_collected,
        "by_sport": by_sport,
        "dump_path": str(dump_path),
        "odds_latest": str(latest),
        "odds_structured": str(structured_path),
        "collection_path": str(coll_path),
        "source": "dump_parser_ssot",
        "board_overwritten": board_overwritten,
        "audits": audits or [],
        "note": note,
    }
    if empty:
        meta["error"] = "empty_collect"
    (odds_dir / "latest_meta.json").write_text(
        json.dumps(meta, indent=2, ensure_ascii=False) + "\n", encoding="utf-8"
    )
    return meta


def collect_all(
    cfg: dict[str, Any],
    *,
    window_from: str,
    window_to: str,
    live: bool,
    day: str | None = None,
    mode_network: bool = True,
) -> dict[str, Any]:
    """
    Required window_from/window_to (HH:MM or YYYY-MM-DD HH:MM) Europe/Oslo.
    live: include live markets.
    mode_network: when False, skip API (offline; empty events still write dump/meta,
    but do not overwrite structured odds board).
    Returns meta dict with ok, n_events, dump_path, error?.
    """
    cc = collector_cfg(cfg)
    if not cc.get("enabled", True):
        return {"ok": False, "error": "collector.disabled", "n_events": 0}

    try:
        start, end = parse_oslo_window(window_from, window_to, day=day)
    except ValueError as e:
        return {"ok": False, "error": f"bad_window: {e}", "n_events": 0}

    limiter = RateLimiter(float(cc.get("rate_limit_seconds", 0.15)))
    events: list[dict] = []
    audits: list[dict] = []

    if mode_network:
        pe, pa = collect_prematch(cfg, limiter=limiter, start=start, end=end)
        pe = filter_events_by_kickoff(pe, start, end)
        # eventGroup boards are often HUB-only — hydrate full markets for desk-run
        # diversification (totals, HC, BTTS, props), matching live's eventFullMarkets path.
        pe, enrich_audit = enrich_events_full_markets(cfg, pe, limiter=limiter)
        pa = {**pa, "full_markets_enrich": enrich_audit}
        events.extend(pe)
        audits.append(pa)

        if live:
            le, la = collect_live(cfg, limiter=limiter)
            # Live included only when live=True; not window-filtered (in-play KO past)
            by_id = {e.get("idfoevent"): e for e in events if e.get("idfoevent")}
            for e in le:
                eid = e.get("idfoevent")
                if eid:
                    by_id[eid] = e
                else:
                    events.append(e)
            events = list(by_id.values()) + [
                e for e in events if not e.get("idfoevent")
            ]
            audits.append(la)
        else:
            # Ensure no accidental live flags if caller set live=False
            events = [e for e in events if not e.get("is_live")]
    else:
        audits.append({"mode": "offline", "n_events": 0})

    # Sort prematch by kickoff; live first-ish
    def _sort_key(e: dict) -> tuple:
        live_rank = 0 if e.get("is_live") else 1
        ko = e.get("kickoff_dt") or parse_ts(e.get("kickoff"))
        ko_s = ko.isoformat() if isinstance(ko, datetime) else "9999"
        return (live_rank, ko_s)

    events.sort(key=_sort_key)

    day_str = day
    if day_str is None:
        day_str = start.strftime("%Y-%m-%d")

    meta = write_collect_outputs(
        events,
        window_from=window_from,
        window_to=window_to,
        live=live,
        day=day_str,
        audits=audits,
    )
    return meta
