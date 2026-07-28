"""K18: richer evidence packs from rounds/*.md + bet notes (not FEH engine)."""
from __future__ import annotations

import json
import re
from datetime import datetime, timezone
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parent.parent
ROUNDS_DIR = ROOT / "nt-betting-tracker" / "rounds"
EVIDENCE_DIR = ROOT / "evidence"
STATE = ROOT / "data" / "state"

_STOP = frozenset(
    {
        "vs",
        "v",
        "fc",
        "the",
        "and",
        "of",
        "at",
        "de",
        "la",
        "totalt",
        "antall",
        "over",
        "under",
        "mål",
        "mal",
        "vinner",
        "hub",
        "ml",
        "ou",
    }
)


def _now_iso() -> str:
    return datetime.now(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def parse_notes_meta(notes: str) -> dict[str, Any]:
    """Extract p_model / EV / grade / sources / NO_WEB from classic or luminant notes."""
    text = notes or ""
    out: dict[str, Any] = {
        "p_model": None,
        "ev": None,
        "grade": None,
        "sources": [],
        "no_web": None,
    }
    m = re.search(r"p_model\s*=\s*([0-9]*\.?[0-9]+)", text, re.I)
    if m:
        try:
            out["p_model"] = float(m.group(1))
        except ValueError:
            pass
    m = re.search(r"EV\s*=\s*([+-]?[0-9]*\.?[0-9]+)", text, re.I)
    if m:
        try:
            out["ev"] = float(m.group(1))
        except ValueError:
            pass
    m = re.search(r"grade\s*=\s*([A-Za-z]+)", text, re.I)
    if m:
        out["grade"] = m.group(1).upper()
    m = re.search(r"sources\s*=\s*([^;]+)", text, re.I)
    if m:
        raw = m.group(1).strip()
        out["sources"] = [
            u.strip() for u in raw.split("|") if u.strip().startswith("http")
        ]
    m = re.search(r"NO_WEB\s*=\s*([A-Za-z0-9_\-]+)", text, re.I)
    if m:
        out["no_web"] = m.group(1).strip()
    return out


def _tokens(text: str) -> set[str]:
    raw = re.findall(r"[a-z0-9æøåäöü]+", (text or "").lower())
    return {t for t in raw if len(t) >= 3 and t not in _STOP}


def load_round_files(rounds_dir: Path | None = None) -> list[dict[str, Any]]:
    """Load all markdown rounds newest-first."""
    d = rounds_dir or ROUNDS_DIR
    if not d.is_dir():
        return []
    files = sorted(d.glob("*.md"), key=lambda p: p.stat().st_mtime, reverse=True)
    out: list[dict[str, Any]] = []
    for path in files:
        try:
            text = path.read_text(encoding="utf-8", errors="replace")
        except OSError:
            continue
        try:
            rel = path.relative_to(ROOT).as_posix()
        except ValueError:
            rel = path.as_posix()
        out.append(
            {
                "path": path,
                "rel": rel,
                "name": path.name,
                "text": text,
                "lower": text.lower(),
                "mtime": path.stat().st_mtime,
            }
        )
    return out


def score_round(round_lower: str, match: str, selection: str) -> int:
    """Fuzzy score: significant tokens from match/selection present in round body."""
    score = 0
    mtoks = _tokens(match)
    stoks = _tokens(selection)
    for t in mtoks:
        if t in round_lower:
            score += 3
    for t in stoks:
        if t in round_lower:
            score += 2
    m = (match or "").lower().strip()
    if m and len(m) >= 6 and m in round_lower:
        score += 8
    if mtoks:
        hit = sum(1 for t in mtoks if t in round_lower)
        if hit >= 2:
            score += 4
    return score


def match_round_for_bet(
    match: str,
    selection: str,
    rounds: list[dict[str, Any]] | None = None,
    *,
    min_score: int = 6,
) -> dict[str, Any] | None:
    """Prefer newest round that mentions the fixture (highest score, then mtime)."""
    rounds = rounds if rounds is not None else load_round_files()
    best: dict[str, Any] | None = None
    best_score = 0
    for r in rounds:
        sc = score_round(r["lower"], match, selection)
        if sc < min_score:
            continue
        if best is None or sc > best_score or (
            sc == best_score and r["mtime"] > best["mtime"]
        ):
            best = r
            best_score = sc
    return best if best is not None and best_score >= min_score else None


def _summary_from_round(text: str, max_len: int = 480) -> str:
    """Pull a short narrative excerpt from a round markdown file."""
    lines: list[str] = []
    for ln in text.splitlines():
        s = ln.strip()
        if not s:
            if lines:
                break
            continue
        if s.startswith("#"):
            s = s.lstrip("#").strip()
            if s:
                lines.append(s)
            continue
        if s.startswith("|") or s.startswith("---"):
            if "Thesis" in s or "Est. EV" in s or "Outcome" in s:
                lines.append(re.sub(r"\|+", " | ", s).strip(" |"))
            continue
        if s.startswith("**") and s.endswith("**"):
            lines.append(s.strip("*").strip())
            continue
        if s.startswith("- ") or s.startswith("* "):
            lines.append(s[2:].strip())
        else:
            lines.append(s)
        if sum(len(x) for x in lines) >= max_len:
            break
    blob = " ".join(lines).strip()
    blob = re.sub(r"\s+", " ", blob)
    if len(blob) > max_len:
        blob = blob[: max_len - 1].rstrip() + "…"
    return blob


def _failure_modes_from_round(text: str) -> str | None:
    low = text.lower()
    if "failure" in low or "slippage" in low or "research quality" in low:
        for marker in (
            "### Research quality flags",
            "### Pattern notes",
            "Slippage",
            "failure",
        ):
            idx = low.find(marker.lower())
            if idx >= 0:
                chunk = text[idx : idx + 280]
                chunk = re.sub(r"\s+", " ", chunk).strip()
                return chunk[:240]
    return None


def build_evidence_payload(
    row: dict[str, Any],
    *,
    rounds: list[dict[str, Any]] | None = None,
    research_meta: dict[str, Any] | None = None,
) -> dict[str, Any]:
    """Build classic_bridge_v1 evidence JSON for one luminant bet row."""
    bid = row.get("bet_id") or "unknown"
    match = row.get("match") or ""
    selection = row.get("selection") or ""
    notes = row.get("notes") or ""
    note_meta = parse_notes_meta(notes)
    meta = dict(research_meta or {})
    p_model = note_meta.get("p_model")
    if p_model is None:
        p_model = meta.get("p_model")
    ev = note_meta.get("ev")
    if ev is None:
        ev = meta.get("ev")

    rnd = match_round_for_bet(match, selection, rounds)
    summary = ""
    failure = "Variance; odds movement; unaccounted injuries."
    sources: list[dict[str, str]] = []
    round_path: str | None = None

    if rnd:
        round_path = rnd["rel"]
        summary = _summary_from_round(rnd["text"])
        fm = _failure_modes_from_round(rnd["text"])
        if fm:
            failure = fm
        sources.append(
            {
                "url": round_path,
                "takeaway": (summary[:160] if summary else rnd["name"]),
            }
        )

    if not summary and notes:
        summary = notes[:240]
    if not summary:
        summary = f"{match} / {selection}".strip(" /")

    # Prefer sources= web URLs over NO_WEB when both present.
    note_sources = note_meta.get("sources") or []
    if note_sources:
        for url in reversed(note_sources):
            sources.insert(0, {"url": url, "takeaway": "Stage 2 web source"})
    elif note_meta.get("no_web"):
        sources.insert(
            0,
            {
                "url": "NO_WEB",
                "takeaway": f"Web research not available: {note_meta['no_web']}",
            },
        )

    if not sources:
        sources.append(
            {
                "url": "classic_skills_bridge",
                "takeaway": "Research captured in Grok Stage 2 notes"
                if notes
                else "Minimal stub — no rounds/*.md match",
            }
        )
    elif notes and "p_model=" in notes.lower() and not note_sources:
        # Avoid duplicating noisy notes takeaway when web sources already lead.
        sources.append(
            {
                "url": "bet_notes",
                "takeaway": notes[:160],
            }
        )

    payload: dict[str, Any] = {
        "bet_id": bid,
        "match": match,
        "selection": selection,
        "label": match,
        "p_model": p_model,
        "ev": ev,
        "summary": summary,
        "failure_modes": failure,
        "sources": sources,
        "schema": "classic_bridge_v1",
    }
    if round_path:
        payload["round_path"] = round_path
    if note_meta.get("grade") or meta.get("grade"):
        payload["grade"] = note_meta.get("grade") or meta.get("grade")
    return payload


def write_evidence_from_rounds(
    rows: list[dict[str, Any]],
    *,
    root: Path | None = None,
    rounds_dir: Path | None = None,
    evidence_dir: Path | None = None,
    research_lookup=None,
) -> list[dict[str, Any]]:
    """Overwrite evidence/{bet_id}.json for each row; return payloads written."""
    root = root or ROOT
    ev_dir = evidence_dir or (root / "evidence")
    ev_dir.mkdir(parents=True, exist_ok=True)
    rounds = load_round_files(rounds_dir or (root / "nt-betting-tracker" / "rounds"))
    written: list[dict[str, Any]] = []
    for r in rows:
        bid = r.get("bet_id") or "unknown"
        meta = None
        if research_lookup is not None:
            try:
                meta = research_lookup(r.get("match", ""), r.get("selection", ""))
            except Exception:  # noqa: BLE001
                meta = None
        payload = build_evidence_payload(r, rounds=rounds, research_meta=meta or {})
        path = ev_dir / f"{bid}.json"
        path.write_text(
            json.dumps(payload, indent=2, ensure_ascii=False) + "\n",
            encoding="utf-8",
        )
        written.append(payload)
    return written


def write_evidence_links(
    payloads: list[dict[str, Any]],
    *,
    state_dir: Path | None = None,
) -> Path:
    """Rewrite data/state/evidence_links.jsonl — one link per evidence file."""
    state = state_dir or STATE
    state.mkdir(parents=True, exist_ok=True)
    path = state / "evidence_links.jsonl"
    lines: list[str] = []
    ts = _now_iso()
    for p in payloads:
        bid = p.get("bet_id") or "unknown"
        match = p.get("match") or ""
        entry: dict[str, Any] = {
            "bet_id": bid,
            "path": f"evidence/{bid}.json",
            "match": match,
            "selection": p.get("selection") or "",
            "label": p.get("label") or match or bid,
            "has_p_model": p.get("p_model") is not None,
            "updated_at": ts,
            "source": "classic_bridge_k18",
        }
        if p.get("round_path"):
            entry["round_path"] = p["round_path"]
        lines.append(json.dumps(entry, ensure_ascii=False))
    path.write_text("\n".join(lines) + ("\n" if lines else ""), encoding="utf-8")
    return path
