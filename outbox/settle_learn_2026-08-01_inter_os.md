# Settle-learn — 2026-08-01 (Inter ML + Austevoll/Os O3.5)

Read-only seat. No ledger / bankroll mutations.

---

## 1) Manchester City vs Inter | HUB: Inter ML @2.75 | Loss −10

| Field | Value |
|-------|--------|
| **match / selection** | Manchester City vs Inter (Asia Tour pre-season, Kai Tak / Hong Kong) · Inter moneyline @2.75 |
| **Result / P_L** | Loss · −10 |
| **actual score / key events** | **FT 1–1** (90′). Mubama 14′ (Semenyo assist); Pavard ~20′ (Dimarco supply). City late chances (McAidoo woodwork/wide). Trophy decided on pens: **Inter 3–1** (City: Ait-Nouri, Khusanov, Nico miss; Echeverri scores). Att. ~42k. |
| **City XI (actual)** | Donnarumma; Lewis, Khusanov, Gvardiol, Mfuni; Kovacic, Reijnders; Semenyo, Foden (c), Savinho; Mubama. Heavy half-time rotation. |
| **Inter XI (actual)** | Martinez; Pavard, Augusto, Bisseck, Dimarco; Stankovic, Diouf, Mkhitaryan, Barella; Iddrissou, Esposito. Half-time seniors (Bastoni etc.) + further rotation. |
| **thesis** | City youth-heavy Maresca XI; Inter stronger first XI; Inter ML value. |
| **thesis_hold?** | **partial → fail for market** |
| **vs thesis** | Youth/absence angle only **partially** true: World Cup absences (e.g. Haaland/Rodri not on tour) and Mfuni/Mubama started, but City XI also included Donnarumma, Gvardiol, Foden, Kovacic, Reijnders, Semenyo, Savinho, Lewis — not a pure youth side. Inter started real seniors (Barella, Dimarco, Pavard, Mkhitaryan) mixed with fringe/young (Iddrissou, Esposito, Stankovic, Diouf). Game was **even over 90′**; Inter “won” only on pens. Standard **90′ ML** settles **draw → lose**. Preseason draw variance + mutual rotation made Inter ML @2.75 a weak process bet even if Inter looked “stronger on paper.” |
| **learn=** | `process_miss` |
| **edge_allowed** | yes (`may_update_edges`) |
| **result_sources=** | https://www.mancity.com/news/mens/inter-hong-kong-asia-tour-match-report-63921168 \| https://www.mancity.com/news/mens/inter-hong-kong-tour-team-news-tactics-63921167 |
| **additive_edge_proposal** | Preseason club friendlies: **do not take straight ML** on “stronger XI / youth-heavy opponent” when both sides rotate and 90′ draw is live; require clear 90′ settlement edge or skip — pens/trophy do not pay 90′ ML. (n=1, additive only.) |

---

## 2) Austevoll vs Os | Totalt O3.5 @1.38 | Win +3.8

| Field | Value |
|-------|--------|
| **match / selection** | Austevoll vs Os (Norway 3. divisjon Group 3, Rd 14) · Over 3.5 goals @1.38 |
| **Result / P_L** | Win · +3.8 |
| **actual score / key events** | **Austevoll 1–5 Os** (6 goals total → O3.5 clear). HT 0–1. Goals: Robin Johnsen Vindenes 25′; Daniel Kvalvågnes **53′, 55′, 56′** (hat-trick burst); Kristoffer Røttingen 64′; Marcus Dalseide 66′ (Austevoll). Second half **1–4**. Pre-match context: Os 1st (~30 pts), Austevoll 9th; prior H2H Os 4–2 Austevoll (May 2026). League profile high-scoring; Os attack prolific (pre-match ~47 GF in 13). |
| **thesis** | High-scoring 3.div; Os strong attack → goals. |
| **thesis_hold?** | **yes** |
| **vs thesis** | Thesis validated cleanly: Os away attack steamrolled mid-table home side; 6 goals with a three-goal blast in ~3 minutes. Short O3.5 @1.38 still cleared with margin (not a 4-goal squeaker). Process (division total + Os attack strength) matched outcome; no research contradiction. |
| **learn=** | `monitor` |
| **edge_allowed** | no |
| **result_sources=** | https://4score.ru/en/events/austevoll-os-01-08-2026/ \| https://www.sofascore.com/football/match/austevoll-os-tf/VqsCWc |
| **additive_edge_proposal** | None (win validates process; n=1 short-price O3.5 — track 3.div / Os totals, no hard edge write). |

---

## Summary table

| Match | Selection | Result | P/L | learn= | Edge? | result_sources |
|-------|-----------|--------|-----|--------|-------|----------------|
| Man City vs Inter | Inter ML @2.75 | Loss (FT 1–1) | −10 | `process_miss` | Y | mancity match report + team news |
| Austevoll vs Os | O3.5 @1.38 | Win (1–5) | +3.8 | `monitor` | N | 4score event + Sofascore match |

**Notes:** Inter pens win is context only — ML loss is 90′ draw. Austevoll/Os sources show full goal timeline; 4score captured 1–5 live through late 2H.
