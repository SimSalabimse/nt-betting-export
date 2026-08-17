"""FotMob JSON client — same idea as Oddsen content/get (site XHR, not HTML).

Personal-use, rate-limited. Endpoints the fotmob.com web app already calls.
"""

from __future__ import annotations

import json
import urllib.error
import urllib.parse
import urllib.request
from datetime import date, datetime
from typing import Any

FOTMOB_MATCHES = "https://www.fotmob.com/api/data/matches"
FOTMOB_DETAIL = "https://www.fotmob.com/api/data/matchDetails"
FOTMOB_PLAYER = "https://www.fotmob.com/api/data/playerData"
USER_AGENT = "Mozilla/5.0 (compatible; nt-desk-rates/1.0)"
DEFAULT_TIMEOUT = 12.0

EUROPA_TOKENS = (
    "europa",
    "champions",
    "conference",
    "uefa",
    "ucl",
    "uel",
    "uecl",
)


def http_get_json(url: str, *, timeout: float = DEFAULT_TIMEOUT) -> Any | None:
    req = urllib.request.Request(
        url,
        headers={
            "User-Agent": USER_AGENT,
            "Accept": "application/json",
        },
    )
    try:
        with urllib.request.urlopen(req, timeout=timeout) as resp:
            raw = resp.read().decode("utf-8", errors="replace")
            if not raw.strip():
                return None
            return json.loads(raw)
    except (
        urllib.error.URLError,
        urllib.error.HTTPError,
        TimeoutError,
        json.JSONDecodeError,
        OSError,
        ValueError,
    ):
        return None


def fetch_day_matches(
    day: date | str, *, timeout: float = DEFAULT_TIMEOUT
) -> dict[str, Any] | None:
    if isinstance(day, date):
        ds = day.strftime("%Y%m%d")
    else:
        ds = str(day).replace("-", "")[:8]
    return http_get_json(f"{FOTMOB_MATCHES}?date={ds}", timeout=timeout)


def fetch_match_details(
    match_id: str | int, *, timeout: float = DEFAULT_TIMEOUT
) -> dict[str, Any] | None:
    mid = urllib.parse.quote(str(match_id), safe="")
    return http_get_json(f"{FOTMOB_DETAIL}?matchId={mid}", timeout=timeout)


def flatten_day_matches(payload: dict[str, Any] | None) -> list[dict[str, Any]]:
    """One row per match from /api/data/matches."""
    out: list[dict[str, Any]] = []
    if not isinstance(payload, dict):
        return out
    for league in payload.get("leagues") or []:
        if not isinstance(league, dict):
            continue
        lname = str(league.get("name") or "")
        ccode = str(league.get("ccode") or "")
        for m in league.get("matches") or []:
            if not isinstance(m, dict):
                continue
            home = m.get("home") if isinstance(m.get("home"), dict) else {}
            away = m.get("away") if isinstance(m.get("away"), dict) else {}
            status = m.get("status") if isinstance(m.get("status"), dict) else {}
            out.append(
                {
                    "fotmob_id": m.get("id"),
                    "home": str(home.get("name") or ""),
                    "away": str(away.get("name") or ""),
                    "home_id": home.get("id"),
                    "away_id": away.get("id"),
                    "league": lname,
                    "ccode": ccode,
                    "utc": status.get("utcTime") or m.get("utcTime") or "",
                    "time_local": m.get("time") or "",
                }
            )
    return out


def _form_rows(team_form: Any, idx: int) -> list[dict[str, Any]]:
    if not isinstance(team_form, list) or idx >= len(team_form):
        return []
    block = team_form[idx]
    if isinstance(block, list):
        return [x for x in block if isinstance(x, dict)]
    if isinstance(block, dict):
        inner = block.get("form") or block.get("matches") or []
        if isinstance(inner, list):
            return [x for x in inner if isinstance(x, dict)]
    return []


def _form_summary(rows: list[dict[str, Any]], *, our_id: Any) -> dict[str, Any]:
    letters: list[str] = []
    gf = ga = 0
    n = 0
    europa_dates: list[str] = []
    for row in rows[:8]:
        tip = row.get("tooltipText") if isinstance(row.get("tooltipText"), dict) else {}
        try:
            hs = int(
                tip.get("homeScore")
                if tip.get("homeScore") is not None
                else (row.get("home") or {}).get("score") or 0
            )
            aws = int(
                tip.get("awayScore")
                if tip.get("awayScore") is not None
                else (row.get("away") or {}).get("score") or 0
            )
        except (TypeError, ValueError):
            hs = aws = 0
        hid = tip.get("homeTeamId")
        if hid is None:
            hid = (
                (row.get("home") or {}).get("id")
                if isinstance(row.get("home"), dict)
                else None
            )
        our_home = str(hid) == str(our_id)
        if our_home:
            gf += hs
            ga += aws
        else:
            gf += aws
            ga += hs
        rs = str(row.get("resultString") or "").upper()[:1]
        if rs in {"W", "D", "L"}:
            letters.append(rs)
        n += 1
        link = str(row.get("linkToMatch") or "").lower()
        league = ""
        if isinstance(row.get("league"), dict):
            league = str(row["league"].get("name") or "").lower()
        blob = f"{link} {league}"
        if any(tok in blob for tok in EUROPA_TOKENS):
            utc = ""
            if isinstance(row.get("date"), dict):
                utc = str(row["date"].get("utcTime") or "")
            europa_dates.append(utc)
    return {
        "last": "".join(letters),
        "n": n,
        "gf": gf,
        "ga": ga,
        "gf_pg": round(gf / n, 3) if n else None,
        "ga_pg": round(ga / n, 3) if n else None,
        "europa_dates": [d for d in europa_dates if d],
    }


def _h2h_home_wins(
    matches: list[dict[str, Any]], home_id: Any, n: int = 6
) -> dict[str, Any]:
    wins = draws = losses = 0
    scored: list[str] = []
    home_gf: list[int] = []
    away_gf: list[int] = []
    rows: list[dict[str, Any]] = []
    for row in matches[:n]:
        if not isinstance(row, dict):
            continue
        st = row.get("status") if isinstance(row.get("status"), dict) else {}
        score = str(st.get("scoreStr") or "")
        parts = [p.strip() for p in score.replace("–", "-").split("-")]
        try:
            hs, aws = int(parts[0]), int(parts[1])
        except (ValueError, IndexError):
            continue
        hid = (
            (row.get("home") or {}).get("id")
            if isinstance(row.get("home"), dict)
            else None
        )
        home_was_our = str(hid) == str(home_id)
        our, opp = (hs, aws) if home_was_our else (aws, hs)
        home_gf.append(our)
        away_gf.append(opp)
        hname = ""
        aname = ""
        if isinstance(row.get("home"), dict):
            hname = str(row["home"].get("name") or "")
        if isinstance(row.get("away"), dict):
            aname = str(row["away"].get("name") or "")
        entry: dict[str, Any] = {
            "home": hname,
            "away": aname,
            "score": f"{hs}-{aws}",
            "our": our,
            "opp": opp,
            "home_was_our": home_was_our,
        }
        utc = st.get("utcTime")
        if utc not in (None, ""):
            entry["date"] = utc
        rows.append(entry)
        if our > opp:
            wins += 1
            scored.append("W")
        elif our == opp:
            draws += 1
            scored.append("D")
        else:
            losses += 1
            scored.append("L")
    played = wins + draws + losses
    return {
        "played": played,
        "wins": wins,
        "draws": draws,
        "losses": losses,
        "seq": "".join(scored),
        "win_share": round(wins / played, 3) if played else None,
        "home_gf": home_gf,
        "away_gf": away_gf,
        "matches": rows,
    }


def parse_detail_facts(detail: dict[str, Any] | None) -> dict[str, Any]:
    """Structured facts from matchDetails (H2H, form, table, xG coverage)."""
    empty = {
        "ok": False,
        "home": "",
        "away": "",
        "league": "",
        "coverage": "",
        "form_home": {},
        "form_away": {},
        "h2h": {},
        "sources": [],
    }
    if not isinstance(detail, dict):
        return empty
    gen = detail.get("general") if isinstance(detail.get("general"), dict) else {}
    content = detail.get("content") if isinstance(detail.get("content"), dict) else {}
    home = gen.get("homeTeam") if isinstance(gen.get("homeTeam"), dict) else {}
    away = gen.get("awayTeam") if isinstance(gen.get("awayTeam"), dict) else {}
    hid, aid = home.get("id"), away.get("id")
    facts = (
        content.get("matchFacts") if isinstance(content.get("matchFacts"), dict) else {}
    )
    team_form = facts.get("teamForm")
    h2h_raw = content.get("h2h") if isinstance(content.get("h2h"), dict) else {}
    h2h_matches = [m for m in (h2h_raw.get("matches") or []) if isinstance(m, dict)]
    mid = gen.get("matchId")
    src = f"{FOTMOB_DETAIL}?matchId={mid}" if mid else FOTMOB_DETAIL
    insights = facts.get("insights") if isinstance(facts.get("insights"), list) else []
    insight_blob = " ".join(
        str(i.get("defaultText") or "") + " " + str(i.get("localizedTextId") or "")
        for i in insights
        if isinstance(i, dict)
    ).lower()
    extra_europa = any(tok in insight_blob for tok in EUROPA_TOKENS)
    parsed_home = _form_summary(_form_rows(team_form, 0), our_id=hid)
    parsed_away = _form_summary(_form_rows(team_form, 1), our_id=aid)
    if extra_europa:
        parsed_away.setdefault("europa_dates", [])
        if not parsed_away["europa_dates"]:
            parsed_away["europa_dates"] = [
                str(gen.get("matchTimeUTCDate") or "insight")
            ]
    return {
        "ok": True,
        "fotmob_id": mid,
        "home": str(home.get("name") or ""),
        "away": str(away.get("name") or ""),
        "home_id": hid,
        "away_id": aid,
        "league": str(gen.get("leagueName") or ""),
        "coverage": str(gen.get("coverageLevel") or ""),
        "utc": str(gen.get("matchTimeUTCDate") or ""),
        "form_home": parsed_home,
        "form_away": parsed_away,
        "h2h": _h2h_home_wins(h2h_matches, hid, n=6),
        "h2h_summary": h2h_raw.get("summary"),
        "roster": parse_roster(content),
        "sources": [{"rank": 1, "url": src, "what": "fotmob matchDetails JSON"}],
    }


def fetch_player_data(
    player_id: str | int, *, timeout: float = DEFAULT_TIMEOUT
) -> dict[str, Any] | None:
    pid = urllib.parse.quote(str(player_id), safe="")
    return http_get_json(f"{FOTMOB_PLAYER}?id={pid}", timeout=timeout)


def parse_roster(content: dict[str, Any]) -> list[dict[str, Any]]:
    """Lineup + top scorers → compact roster for name matching."""
    out: list[dict[str, Any]] = []
    seen: set[str] = set()
    lu = content.get("lineup") if isinstance(content.get("lineup"), dict) else {}
    for side_key, side_label in (("homeTeam", "home"), ("awayTeam", "away")):
        team = lu.get(side_key) if isinstance(lu.get(side_key), dict) else {}
        team_name = str(team.get("name") or "")
        for bucket, role in (
            ("starters", "starter"),
            ("subs", "sub"),
            ("unavailable", "out"),
        ):
            for p in team.get(bucket) or []:
                if not isinstance(p, dict):
                    continue
                pid = str(p.get("id") or "")
                if not pid or pid in seen:
                    continue
                seen.add(pid)
                perf = (
                    p.get("performance")
                    if isinstance(p.get("performance"), dict)
                    else {}
                )
                unav = (
                    p.get("unavailability")
                    if isinstance(p.get("unavailability"), dict)
                    else {}
                )
                out.append(
                    {
                        "id": pid,
                        "name": str(p.get("name") or ""),
                        "first": str(p.get("firstName") or ""),
                        "last": str(p.get("lastName") or ""),
                        "team": team_name,
                        "side": side_label,
                        "role": role,
                        "season_goals": perf.get("seasonGoals"),
                        "season_assists": perf.get("seasonAssists"),
                        "season_rating": perf.get("seasonRating") or perf.get("rating"),
                        "injury": unav.get("type"),
                        "injury_return": unav.get("expectedReturn"),
                    }
                )
    facts = (
        content.get("matchFacts") if isinstance(content.get("matchFacts"), dict) else {}
    )
    ts = facts.get("topScorers") if isinstance(facts.get("topScorers"), dict) else {}
    for key, side in (("homePlayer", "home"), ("awayPlayer", "away")):
        p = ts.get(key) if isinstance(ts.get(key), dict) else {}
        pid = str(p.get("playerId") or "")
        if not pid or pid in seen:
            if pid:
                for row in out:
                    if row["id"] == pid:
                        st = p.get("stats") if isinstance(p.get("stats"), dict) else {}
                        row["season_goals"] = row.get("season_goals") or st.get("goals")
                        row["season_assists"] = row.get("season_assists") or st.get(
                            "goalAssist"
                        )
                        row["xg"] = st.get("expectedGoals")
            continue
        st = p.get("stats") if isinstance(p.get("stats"), dict) else {}
        out.append(
            {
                "id": pid,
                "name": str(p.get("fullName") or p.get("lastName") or ""),
                "last": str(p.get("lastName") or ""),
                "side": side,
                "role": "top_scorer",
                "season_goals": st.get("goals"),
                "season_assists": st.get("goalAssist"),
                "xg": st.get("expectedGoals"),
                "shots_on_target_pg": st.get("ontargetScoringAtt"),
            }
        )
        seen.add(pid)
    return out


def summarize_player_data(payload: dict[str, Any] | None) -> dict[str, Any]:
    if not isinstance(payload, dict):
        return {}
    ml = (
        payload.get("mainLeague") if isinstance(payload.get("mainLeague"), dict) else {}
    )
    stats: dict[str, Any] = {}
    for row in ml.get("stats") or []:
        if not isinstance(row, dict):
            continue
        key = str(row.get("localizedTitleId") or row.get("title") or "").lower()
        stats[key] = row.get("value")
    recent = []
    for m in payload.get("recentMatches") or []:
        if not isinstance(m, dict):
            continue
        recent.append(
            {
                "opp": m.get("opponentTeamName"),
                "goals": m.get("goals"),
                "assists": m.get("assists"),
                "minutes": m.get("minutesPlayed"),
                "date": (m.get("matchDate") or {}).get("utcTime")
                if isinstance(m.get("matchDate"), dict)
                else None,
            }
        )
        if len(recent) >= 5:
            break
    inj = payload.get("injuryInformation")
    return {
        "id": payload.get("id"),
        "name": payload.get("name"),
        "league": ml.get("leagueName"),
        "season": ml.get("season"),
        "goals": stats.get("goals"),
        "assists": stats.get("assists"),
        "matches": stats.get("matches_uppercase") or stats.get("matches"),
        "minutes": stats.get("minutes_played"),
        "rating": stats.get("rating"),
        "yellow": stats.get("yellow_cards"),
        "started": stats.get("started"),
        "recent": recent,
        "injury": inj,
    }


def match_roster_player(
    nt_name: str, roster: list[dict[str, Any]]
) -> dict[str, Any] | None:
    """Best roster row for an NT outcome name (e.g. 'Amin Chiakha')."""
    want = _fold(nt_name)
    want_last = want.split()[-1] if want.split() else ""
    best = None
    best_s = 0.0
    for row in roster:
        full = _fold(str(row.get("name") or ""))
        last = _fold(str(row.get("last") or ""))
        score = 0.0
        if want and want == full:
            score = 1.0
        elif want_last and last and want_last == last:
            score = 0.8
            # first token / initial
            wf = want.split()[0] if want.split() else ""
            rf = _fold(str(row.get("first") or full.split()[0] if full else ""))
            if wf and rf and (wf == rf or wf[0] == rf[0]):
                score = 0.92
        else:
            wt, rt = set(want.split()), set(full.split())
            if wt and rt:
                score = len(wt & rt) / max(len(wt), len(rt))
        if score > best_s:
            best_s = score
            best = row
    if best is None or best_s < 0.55:
        return None
    return best


def _fold(s: str) -> str:
    t = (s or "").lower()
    for a, b in (
        ("æ", "ae"),
        ("ø", "o"),
        ("å", "a"),
        ("ä", "a"),
        ("ö", "o"),
        ("ü", "u"),
        ("é", "e"),
        ("è", "e"),
        ("á", "a"),
        ("í", "i"),
        ("ó", "o"),
        ("ú", "u"),
        ("ñ", "n"),
        ("ß", "ss"),
        ("ï", "i"),
    ):
        t = t.replace(a, b)
    return " ".join("".join(ch if ch.isalnum() else " " for ch in t).split())
