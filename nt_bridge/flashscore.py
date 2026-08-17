"""Flashscore machine collect — same idea as Oddsen: signed /x/feed/, not HTML.

Reliability:
1. Probe cached sign / FLASH_SCORE_SIGN / Playwright capture / last-known fallback.
2. A sign is accepted only if a day-feed returns a real body (not stub ``0`` / 401).
3. On 401 mid-run, invalidate cache and recapture once.

Feed host (2026): ``https://global.flashscore.ninja/2/x/feed/``
Day list: ``f_{sport}_{day}_2_en_1``  (1 FB, 2 tennis, 3 basketball, 5 AF, 6 baseball, 14 darts, 15 snooker, 25 sand VB, 32 F1, 36 esports).
H2H/form: ``df_hh_1_{eventId}``.
"""

from __future__ import annotations

import json
import os
import re
import time
import urllib.error
import urllib.request
from datetime import datetime, timezone
from pathlib import Path
from typing import Any, Callable

from nt_bridge.ledger import ROOT

FEED_HOST = "https://global.flashscore.ninja/2/x/feed"
WWW_HOST = "https://www.flashscore.com/x/feed"
SIGN_CACHE = ROOT / "data" / "state" / "flashscore_sign.json"
SIGN_TTL_SEC = 4 * 3600
# Last-known working sign (still probed before use). Rotates rarely.
FALLBACK_SIGN = "SW9D1eZo"
USER_AGENT = (
    "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
    "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/120.0.0.0 Safari/537.36"
)
RATE_LIMIT_SEC = 0.15

# Livesport sport ids (probed 2026-08-14 via f_{id}_0_2_en_1 ZA leagues)
SPORT_IDS = {
    "football": 1,
    "fotball": 1,
    "soccer": 1,
    "tennis": 2,
    "basketball": 3,
    "ice hockey": 4,
    "hockey": 4,
    "ishockey": 4,
    "american football": 5,
    "amerikansk fotball": 5,
    "nfl": 5,
    "baseball": 6,
    "handball": 7,
    "haandball": 7,
    "formel 1": 32,
    "formel1": 32,
    "rugby": 8,
    "volleyball": 12,
    "cricket": 13,
    "darts": 14,
    "snooker": 15,
    "golf": 23,
    "sandvolleyball": 25,
    "sand volleyball": 25,
    "beach volleyball": 25,
    "beachvolleyball": 25,
    "motorsport": 32,
    "formula 1": 32,
    "formula one": 32,
    "f1": 32,
    "counter-strike": 36,
    "counter strike": 36,
    "cs": 36,
    "cs2": 36,
    "dota 2": 36,
    "dota2": 36,
    "lol": 36,
    "league of legends": 36,
    "esports": 36,
}

FLASH_SCORE_BLOCKED = False
FLASH_SCORE_REASON = ""


class FlashscoreError(RuntimeError):
    pass


_last_fetch = 0.0


def _throttle() -> None:
    global _last_fetch
    gap = _last_fetch + RATE_LIMIT_SEC - time.monotonic()
    if gap > 0:
        time.sleep(gap)
    _last_fetch = time.monotonic()


def parse_feed(raw: str) -> list[dict[str, str]]:
    """Split Livesport ``~`` records / ``¬`` fields / ``÷`` pairs."""
    rows: list[dict[str, str]] = []
    if not raw or raw.strip() in {"0", ""}:
        return rows
    for rec in raw.split("~"):
        if not rec.strip():
            continue
        d: dict[str, str] = {}
        for part in rec.split("¬"):
            if "÷" not in part:
                continue
            k, v = part.split("÷", 1)
            d[k] = v
        if d:
            rows.append(d)
    return rows


def _load_cache() -> str | None:
    if not SIGN_CACHE.is_file():
        return None
    try:
        data = json.loads(SIGN_CACHE.read_text(encoding="utf-8"))
    except (OSError, json.JSONDecodeError):
        return None
    sign = str(data.get("sign") or "").strip()
    ts = str(data.get("captured_at") or "")
    if not sign:
        return None
    try:
        cap = datetime.fromisoformat(ts.replace("Z", "+00:00"))
        age = (datetime.now(timezone.utc) - cap).total_seconds()
        if age > SIGN_TTL_SEC:
            return None
    except ValueError:
        return None
    return sign


def _save_cache(sign: str, *, source: str) -> None:
    SIGN_CACHE.parent.mkdir(parents=True, exist_ok=True)
    SIGN_CACHE.write_text(
        json.dumps(
            {
                "sign": sign,
                "source": source,
                "captured_at": datetime.now(timezone.utc).isoformat(),
            },
            indent=2,
        )
        + "\n",
        encoding="utf-8",
    )


def invalidate_sign_cache() -> None:
    try:
        if SIGN_CACHE.is_file():
            SIGN_CACHE.unlink()
    except OSError:
        pass


def feed_ok(sign: str, *, timeout: float = 12.0) -> bool:
    """True if day-feed is a real Livesport body (not stub 0 / 401)."""
    if not sign:
        return False
    body = fetch_feed_raw(
        "f_1_0_2_en_1", sign=sign, timeout=timeout, retry_on_401=False
    )
    if body is None:
        return False
    text = body.decode("utf-8", errors="replace")
    return len(text) > 20 and "÷" in text


def fetch_feed_raw(
    path: str,
    *,
    sign: str,
    timeout: float = 20.0,
    retry_on_401: bool = True,
) -> bytes | None:
    _throttle()
    url = f"{FEED_HOST}/{path.lstrip('/')}"
    headers = {
        "User-Agent": USER_AGENT,
        "X-Fsign": sign,
        "Referer": "https://www.flashscore.com/",
        "Origin": "https://www.flashscore.com",
        "Accept": "*/*",
    }
    req = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            return resp.read()
    except urllib.error.HTTPError as e:
        if e.code == 401 and retry_on_401:
            return None
        return None
    except (urllib.error.URLError, TimeoutError, OSError):
        return None


def capture_feed_sign_playwright(*, timeout_ms: int = 45000) -> str | None:
    """Open flashscore.com, intercept x-fsign / read cjs.Api.config."""
    try:
        from playwright.sync_api import sync_playwright
    except ImportError:
        return None
    signs: list[str] = []

    def on_request(req: Any) -> None:
        headers = {str(k).lower(): v for k, v in (req.headers or {}).items()}
        sign = headers.get("x-fsign")
        if sign:
            signs.append(str(sign))

    try:
        with sync_playwright() as p:
            browser = p.chromium.launch(headless=True)
            ctx = browser.new_context(user_agent=USER_AGENT)
            page = ctx.new_page()
            page.on("request", on_request)
            page.goto(
                "https://www.flashscore.com/",
                wait_until="domcontentloaded",
                timeout=timeout_ms,
            )
            page.wait_for_timeout(6000)
            cfg = page.evaluate(
                """() => {
                  try {
                    return (window.cjs && window.cjs.Api && window.cjs.Api.config)
                      ? (window.cjs.Api.config.get('app', 'feed_sign') || null)
                      : null;
                  } catch (e) { return null; }
                }"""
            )
            browser.close()
    except Exception:  # noqa: BLE001 — capture is best-effort
        return None
    if cfg:
        return str(cfg)
    return signs[0] if signs else None


def resolve_sign(*, force: bool = False) -> str:
    """Return a probed-good x-fsign or raise FlashscoreError."""
    candidates: list[tuple[str, str]] = []
    if not force:
        cached = _load_cache()
        if cached:
            candidates.append((cached, "cache"))
    env = (os.environ.get("FLASH_SCORE_SIGN") or "").strip()
    if env:
        candidates.append((env, "env"))
    pw = capture_feed_sign_playwright()
    if pw:
        candidates.append((pw, "playwright"))
    candidates.append((FALLBACK_SIGN, "fallback"))

    seen: set[str] = set()
    for sign, source in candidates:
        if sign in seen:
            continue
        seen.add(sign)
        if feed_ok(sign):
            _save_cache(sign, source=source)
            return sign
    raise FlashscoreError(
        "no working Flashscore x-fsign (cache/env/playwright/fallback all failed probe)"
    )


def fetch_feed(path: str, *, sign: str | None = None) -> str:
    s = sign or resolve_sign()
    raw = fetch_feed_raw(path, sign=s, retry_on_401=True)
    if raw is None:
        invalidate_sign_cache()
        s = resolve_sign(force=True)
        raw = fetch_feed_raw(path, sign=s, retry_on_401=False)
    if raw is None:
        raise FlashscoreError(f"feed fetch failed: {path}")
    return raw.decode("utf-8", errors="replace")


def day_events(
    sport_id: int, *, day: int = 0, sign: str | None = None
) -> list[dict[str, Any]]:
    """Parse fixture list. ``AA``=id, ``AE``=home, ``AF``=away, ``AD``=unix kickoff."""
    path = f"f_{int(sport_id)}_{int(day)}_2_en_1"
    rows = parse_feed(fetch_feed(path, sign=sign))
    out: list[dict[str, Any]] = []
    for r in rows:
        eid = r.get("AA")
        home, away = r.get("AE"), r.get("AF")
        if not eid or not home or not away:
            continue
        try:
            unix = int(r.get("AD") or 0)
        except ValueError:
            unix = 0
        out.append(
            {
                "fs_id": eid,
                "home": home,
                "away": away,
                "unix": unix,
                "sport_id": sport_id,
            }
        )
    return out


def _winner_and_score(kj: str, kk: str, kl: str) -> tuple[str, str, str] | None:
    """Return (home, away, score) with names stripped of * winner mark."""
    if not kj or not kk or not kl:
        return None
    return kj.lstrip("*").strip(), kk.lstrip("*").strip(), kl.strip()


def parse_hh_facts(raw: str, *, home: str, away: str) -> dict[str, Any]:
    """Last-5 form + H2H from ``df_hh_1_{id}``."""
    rows = parse_feed(raw)
    section = ""
    form: dict[str, list[str]] = {home: [], away: []}
    gf: dict[str, list[int]] = {home: [], away: []}
    ga: dict[str, list[int]] = {home: [], away: []}
    h2h: list[dict[str, str]] = []
    for r in rows:
        kb = r.get("KB") or ""
        if kb:
            section = kb.lower()
            continue
        parsed = _winner_and_score(
            r.get("KJ") or "", r.get("KK") or "", r.get("KL") or ""
        )
        if not parsed:
            continue
        hname, aname, score = parsed
        star_home = (r.get("KJ") or "").startswith("*")
        our_home_win = star_home
        if "head" in section:
            rec: dict[str, str] = {
                "home": hname,
                "away": aname,
                "score": score,
                "home_won": "1" if our_home_win else "0",
            }
            for k in ("AD", "KU", "KA", "KC"):
                if r.get(k) not in (None, ""):
                    rec[k] = r[k]
            kc = r.get("KC")
            if kc not in (None, "") and str(kc).isdigit() and int(kc) >= 1_000_000_000:
                rec["unix"] = kc
            h2h.append(rec)
            continue
        if "last matches" in section:
            scored = _split_score(score)
            for side in (home, away):
                sl = side.lower()
                if sl not in hname.lower() and sl not in aname.lower():
                    continue
                we_home = sl in hname.lower()
                we_won = (we_home and star_home) or ((not we_home) and not star_home)
                form.setdefault(side, []).append("W" if we_won else "L")
                if scored:
                    hs, aws = scored
                    gf.setdefault(side, []).append(hs if we_home else aws)
                    ga.setdefault(side, []).append(aws if we_home else hs)
    # H2H fortress from last 6 listed H2H
    wins = 0
    played = 0
    home_gf: list[int] = []
    away_gf: list[int] = []
    for row in h2h[:8]:
        played += 1
        hn = home.lower()
        an = away.lower()
        listed_home = row["home"].lower()
        listed_away = row["away"].lower()
        listed_home_won = row["home_won"] == "1"
        if hn in listed_home:
            if listed_home_won:
                wins += 1
        elif hn in listed_away:
            if not listed_home_won:
                wins += 1
        scored = _split_score(row.get("score") or "")
        if scored:
            hs, aws = scored
            if hn and hn in listed_home:
                home_gf.append(hs)
            elif hn and hn in listed_away:
                home_gf.append(aws)
            if an and an in listed_home:
                away_gf.append(hs)
            elif an and an in listed_away:
                away_gf.append(aws)
    return {
        "form_home": "".join(form.get(home) or [])[:5],
        "form_away": "".join(form.get(away) or [])[:5],
        "gf_pg_home": _mean(gf.get(home) or []),
        "ga_pg_home": _mean(ga.get(home) or []),
        "gf_pg_away": _mean(gf.get(away) or []),
        "ga_pg_away": _mean(ga.get(away) or []),
        "h2h_n": played,
        "h2h_home_wins": wins,
        "h2h": h2h[:8],
        "h2h_home_gf": home_gf,
        "h2h_away_gf": away_gf,
    }


def _split_score(raw: str) -> tuple[int, int] | None:
    parts = re.split(r"[:\-]", (raw or "").strip())
    if len(parts) != 2:
        return None
    try:
        return int(parts[0]), int(parts[1])
    except ValueError:
        return None


def _mean(vals: list[int]) -> float | None:
    if not vals:
        return None
    return round(sum(vals) / len(vals), 3)


def event_hh(
    fs_id: str, *, home: str, away: str, sign: str | None = None
) -> dict[str, Any]:
    raw = fetch_feed(f"df_hh_1_{fs_id}", sign=sign)
    return parse_hh_facts(raw, home=home, away=away)


def _norm_sport(sport: str) -> str:
    t = (sport or "").strip().lower()
    t = t.replace("ø", "o").replace("å", "a").replace("æ", "ae")
    t = t.replace("-", " ")
    return " ".join(t.split())


def sport_id_for(sport: str) -> int | None:
    return SPORT_IDS.get(_norm_sport(sport))


def match_fs_row(
    nt_home: str,
    nt_away: str,
    rows: list[dict[str, Any]],
    *,
    min_score: float = 0.45,
    scorer: Callable[[str, str, str, str], float] | None = None,
) -> tuple[dict[str, Any] | None, float]:
    from nt_bridge.rates_prefetch import pair_score

    fn = scorer or pair_score
    best = None
    best_s = 0.0
    for row in rows:
        s = fn(nt_home, nt_away, str(row.get("home") or ""), str(row.get("away") or ""))
        # tennis: "Shang, Juncheng" vs "Shang J." — last-name boost
        if s < 0.7:
            s = max(
                s,
                _surname_pair(
                    nt_home, nt_away, row.get("home") or "", row.get("away") or ""
                ),
            )
        if s > best_s:
            best_s = s
            best = row
    if best is None or best_s < min_score:
        return None, best_s
    return best, best_s


def _surname(name: str) -> str:
    n = (name or "").replace(".", " ").strip()
    if "," in n:
        return n.split(",", 1)[0].strip().lower()
    parts = n.split()
    return (parts[0] if parts else "").lower()


def _surname_pair(nh: str, na: str, fh: str, fa: str) -> float:
    a, b = _surname(nh), _surname(na)
    c, d = _surname(fh), _surname(fa)
    if not a or not b or not c or not d:
        return 0.0
    if a == c and b == d:
        return 0.85
    if a == d and b == c:
        return 0.85
    return 0.0
