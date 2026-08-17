"""Pure placeability assessment for football match sims.

Single function → {placeable, uninformative, reasons}. No double bookkeeping.
"""
from __future__ import annotations

from dataclasses import dataclass, field, asdict
from typing import Any


@dataclass(frozen=True)
class Placeability:
    placeable: bool
    uninformative: bool
    reasons: tuple[str, ...] = ()
    peak_scoreline: str = ""
    peak_p: float = 0.0
    why_lambdas: str = ""

    def to_dict(self) -> dict[str, Any]:
        d = asdict(self)
        d["reasons"] = list(self.reasons)
        d["uninformative_reasons"] = list(self.reasons)  # alias for diagnostics
        return d


def assess_placeability(
    *,
    data_quality: str,
    lambda_home: float,
    lambda_away: float,
    top_scorelines: list[dict[str, Any]] | None = None,
) -> Placeability:
    """Decide if a football match sim may feed live place / portfolio sizing.

    Laws:
    - prior_only / none / error → never placeable
    - uninformative peak (esp. 1-1 with prior-like or near-symmetric partial λs) → not placeable
    - full|partial with informative matrix → placeable
    """
    dq = (data_quality or "none").lower()
    top = list(top_scorelines or [])
    peak = top[0] if top else {"score": "?", "p": 0.0}
    peak_score = str(peak.get("score") or "")
    peak_p = float(peak.get("p") or 0.0)
    reasons: list[str] = []

    if dq in ("prior_only", "none", "error"):
        reasons.append(
            f"data_quality={dq} — no real λ/xG; refuse live place"
        )
        why = (
            f"λh={lambda_home:.3f} λa={lambda_away:.3f} from data_quality={dq}; "
            f"peak={peak_score} — league-average prior without team rates"
            if dq == "prior_only"
            else f"λh={lambda_home:.3f} λa={lambda_away:.3f} data_quality={dq}"
        )
        return Placeability(
            placeable=False,
            uninformative=True,
            reasons=tuple(reasons),
            peak_scoreline=peak_score,
            peak_p=peak_p,
            why_lambdas=why,
        )

    # Uninformative matrix laws (fail-closed).
    # League-average prior is ~1.35 both sides; real digs usually show |λh−λa|≥0.25
    # or totals away from ~2.7. Partial that still peaks 1-1 like a prior is not placeable.
    total_lam = float(lambda_home) + float(lambda_away)
    prior_like = (
        abs(lambda_home - lambda_away) < 0.15
        and 1.20 <= lambda_home <= 1.50
        and 1.20 <= lambda_away <= 1.50
        and 2.4 <= total_lam <= 3.0
    )

    if peak_score == "1-1":
        # partial + near-symmetric mid λs peaking 1-1 → uninformative (the process failure)
        if dq == "partial" and abs(lambda_home - lambda_away) < 0.25:
            if 1.10 <= lambda_home <= 1.60 and 1.10 <= lambda_away <= 1.60:
                reasons.append(
                    f"peak scoreline {peak_score} (p={peak_p:.3f}) with near-symmetric "
                    f"mid-range λ ({lambda_home:.2f}/{lambda_away:.2f}) under partial — "
                    "matrix uninformative"
                )
        # even "full" badge with pure prior-like λs + 1-1 peak → refuse
        if prior_like:
            reasons.append(
                f"peak 1-1 (p={peak_p:.3f}) with prior-like λs "
                f"({lambda_home:.2f}/{lambda_away:.2f}) — matrix uninformative"
            )

    # Extreme concentration on 0-0 with low totals under partial
    if peak_score == "0-0" and total_lam < 1.8 and dq == "partial":
        reasons.append(
            f"peak 0-0 with low total λ={total_lam:.2f} under partial — matrix uninformative"
        )

    uninformative = len(reasons) > 0
    placeable = (dq in ("full", "partial")) and not uninformative

    why = (
        f"λh={lambda_home:.3f} λa={lambda_away:.3f} from data_quality={dq}; "
        f"peak={peak_score} dominates because Poisson×DC mass concentrates near expected goals"
    )
    if uninformative:
        why += " — FAIL_CLOSED uninformative"

    return Placeability(
        placeable=placeable,
        uninformative=uninformative,
        reasons=tuple(reasons),
        peak_scoreline=peak_score,
        peak_p=peak_p,
        why_lambdas=why,
    )
