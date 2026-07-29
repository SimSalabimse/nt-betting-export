# LuminaNT / bridge — Phase E / P2 backlog

**Date:** 2026-07-29  
**Status:** Explicit backlog only — **no fake stubs**  
**Repo:** `nt-betting-export` (bridge) + related LuminaNT UI when real behavior lands  

These capabilities are **not** implemented in Phase A–D of the desk-run hybrid host. Do not ship empty or misleading “success” paths for them. Soft-refuse (`BRIDGE_UNSUPPORTED`, exit 1) is preferred until a real bridge implementation exists.

---

## Capital unfreeze / unlock-secure

- **Not in Phase A–D; implement only with real bridge behavior.**
- Today: `python run_nt.py capital unfreeze` / `capital unlock-secure` → soft refuse (`BRIDGE_UNSUPPORTED …`, exit 1).
- P2 requires honest dual-ledger / policy semantics (Variant A SECURE, phase floors) — not a toast-only no-op that pretends capital moved.

---

## control-signals emit

- **Not in Phase A–D; implement only with real bridge behavior.**
- Today: `python run_nt.py control-signals emit …` → soft refuse (`BRIDGE_UNSUPPORTED control-signals emit`, exit 1).
- P2 requires durable signal append + operator-visible list semantics that match engine intent; do not invent calibration gates in UI alone.

---

## learn mult proposals (`n ≥ 10` and `process_miss`)

- **Not in Phase A–D; implement only with real bridge behavior.**
- Today: learning mults stay locked at 1.0 until `min_sample=10` per bucket; proposals stay empty; skills edge narrative goes to `sport_edges_and_filters.md` with `learn=` / `may_update_edges` gating.
- P2 may emit real mult proposals when sample floor is met **and** taxonomy allows (`process_miss` / process half of `mixed`) — never invent FEH mult moves from thin or `unforeseeable` / `monitor` alone.

---

## Related

- Fidelity matrix: `docs/LUMINANT_LIMITATIONS.md`
- Desk-run design: `docs/superpowers/specs/2026-07-29-desk-run-hybrid-design.md`
- Implementation plan: `docs/superpowers/plans/2026-07-29-desk-run-hybrid.md`
