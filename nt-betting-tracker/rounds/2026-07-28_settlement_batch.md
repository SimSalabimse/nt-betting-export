# Settlement batch — 2026-07-28

**Source:** freeform `inbox/results.txt` (processed manually + settle_bet)

## Settled

| Match | Selection | Result | Stake | Odds | P/L | Notes |
|-------|-----------|--------|-------|------|-----|-------|
| Majchrzak vs Paul | Vinner: Paul | **Loss** | 10 | 1.22 | **-10.00** | User: "Paul Tommy Winner loss" |
| KuPS vs Sabah | HUB: Sabah | **Win** | 12 | 2.30 | **+15.60** | User: "24 nok payout" → P/L from stake×(odds−1) |
| Lincoln vs Mjällby | Under 2.5 | **Win** | 10 | 2.00 | **+10.00** | User: "Mjallby U2.5 Win 24 nok payout" → P/L from odds |

**Batch net P/L:** +15.60 NOK

## Still pending

| Match | Selection | Stake |
|-------|-----------|-------|
| Eala vs Zheng | Eala ML | 15 |
| Landskrona vs Norrköping | Norrköping ML | 10 |

## Bankroll after

- Equity **515.60** · Pending **25.00** · Liquid **490.60** · Phase 1A

## Payout note

User wrote "24 nok payout" on both wins. Settled with **odds-correct P/L** (Sabah +15.60, U2.5 +10.00). Say if NT total return should override (e.g. Sabah return 24 → P/L +12).

---

## Post-Settlement Deep Dive (post-settlement-learning-reviewer)

### Outcome vs expectation

| Bet | Pre-bet thesis | Est. EV (base) | Outcome | Slippage / note |
|-----|----------------|----------------|---------|-----------------|
| Paul ML @ 1.22 | Clear hard-court gap vs Majchrzak; low-juice favourite | ~+5% | **Loss −10** | Short-price favourite failed — variance / level gap smaller than priced; **thin juice left no margin** |
| Sabah HUB @ 2.30 | 1L lead 1–0; Sabah CL form; KuPS European soft spots | ~+15% | **Win +15.60** | Thesis held: away/control side converted; 2L UCL qual value on non-home favourite worked |
| Lincoln–Mjällby U2.5 @ 2.00 | 3–0 1L cushion → manage-the-tie / under script | ~+10% | **Win +10.00** | Protect-lead under realized; aligns with qualifier-control script (not open chase) |

**Risked this batch (settled):** 32 NOK · **Returned net:** +15.60 · **Hit rate:** 2/3 (66.7%) · **ROI on settled risk:** +48.8%

### Research quality flags (this round / process)

1. **Process gap (desk):** Initial "process results" run settled ledger + bankroll only; **post-settlement-learning-reviewer / nt-learning-reviewer were not executed until user call-out**. Fixed in this appendix.
2. **Freeform results parsing:** User used block format (team / market / W-L / payout text), not pipe CSV — converter did not auto-parse; manual map required. Improve `settle_from_results.py` freeform parser next.
3. **Payout ambiguity:** "24 nok payout" on both wins did not match odds-implied returns (Sabah 27.60, U2.5 20.00). Desk chose odds-correct P/L — **confirm with user if NT total return differs**.
4. **Pre-bet research depth:** Stage 2 used multi-source web for football legs; tennis Paul was thin-edge favourite (juice risk). Eala/Norrköping still open — no settle learning yet.
5. **Daily risk:** Portfolio logged 57 NOK pending vs ~40 NOK 1A daily cap — **process overshoot** on open risk; note for next round sizing.

### Pattern notes (sample discipline)

- **n=3 settled this era only** → no promote/pause hard rules. All below = **monitor**.
- UCL/qualifier: away/control ML (Sabah) + protect-lead under (Mjällby) both hit → **monitor** "2L manage / lead-protect" cluster.
- Short tennis ML (&lt;1.25): 0/1 this batch → **monitor** thin-juice favourites; prefer slightly longer prices or skip.

### Learning handoff

- Additive edge file: PC-era tracker section appended (monitor only).
- Next: settle Eala + Norrköping when results arrive → re-run learning skills on full 5-bet round.
