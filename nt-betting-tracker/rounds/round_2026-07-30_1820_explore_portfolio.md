# Portfolio — desk-run explore 18:20–00:00 live=yes

## Intent

Operator asked to sample **new market types** (few/zero history). Daily remaining risk was only **12 NOK** → max **one** new seat.

## History gaps (pre-run)

| Family | n in log | Board available? |
|--------|----------|------------------|
| CORNERS | 0 | no lines in window |
| CARDS | 0 | no |
| PLAYER_PROPS (scorer) | 0 | yes — no +EV after research |
| DNB | **0** | yes |
| BB_TOTALS | **0** | yes |
| Football HC | 1 | yes |
| GamesTotal tennis | 2 | yes |
| HUB / ML / BTTS / O2.5 | heavy | — |

## Logged (this run)

| bet_id | Match | Selection | Odds | Stake | EV | cat |
|--------|-------|-----------|------|-------|-----|-----|
| (see PLACE_THESE) | Hradec Kralove vs Tromsø | Uavgjort tilbakebetales: Hradec Kralove | 2.30 | 10 | +0.144 | **DNB** (first) |

**DNB EV formula used:** `p_win×odds + p_draw − 1` (draw refunds stake).

## Near-miss explore seats (not logged — risk cap)

| Match | Selection | Odds | EV | cat | Why not |
|-------|-----------|------|-----|-----|---------|
| Zalgiris vs Dinamo Tbilisi | Handikap 3-veis 0:1: Dinamo Tbilisi +1 | 1.85 | +0.073 | HC | no remaining risk after DNB |
| Prozorova vs Stearns | Totalt antall games 21.5: Over 21.5 | 1.85 | +0.073 | GamesTotal | risk |
| Twins vs Royals | Minnesota Twins totalt 4.5 (EI): Under 4.5 | 1.83 | +0.061 | BB_TOTALS | risk |
| Props / CS / win-to-nil | various | — | −EV | — | research reject |

## Research files

- `outbox/research_seat_explore_fb_2026-07-30.md`
- `outbox/research_seat_explore_tennis_2026-07-30.md`
- `outbox/research_seat_explore_mlb_totals_2026-07-30.md`
- `outbox/research_seat_explore_props_2026-07-30.md`
