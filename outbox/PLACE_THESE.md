# PLACE_THESE

```text
python run_nt.py place-ack --ids 9a657a068f32,e0d6af42f673
```

If not placing:

```text
python run_nt.py abandon --ids 9a657a068f32,e0d6af42f673 --reason not_placed
```

**Args:** from=`16:00` to=`19:00` live=`yes` date=`2026-08-01`  
**Odds SSOT (this run):** `collection_20260801_155111.json` · dump `current_odds_2026-08-01_1551.txt`  
**n_seats_spawned:** **4** · **n_settle_learn_seats:** **0** (no new settles this turn)  
**Learnings applied:** football edges thin; avoid short Viking ML; Inter process_miss noted; mults auto on append (football ×1.05, stake still ~10)

## Removed before re-run

| bet_id | Selection | Reason |
|--------|-----------|--------|
| 234048aaa467 | Lys–Bjarg U3.5 | operator_remove_before_rerun_1600 |
| c67320e506c8 | Start DNB @3.90 | operator_remove_before_rerun_1600 |

## New this run (price-locked)

| # | bet_id | Structure | Market ID | Match | Selection | Odds | Stake | EV |
|---|--------|-----------|-----------|-------|-----------|------|-------|-----|
| 1 | **9a657a068f32** | mid **DC** | **Dobbelsjanse HU** (≠ DNB) | Start vs Viking | **Start eller Uavgjort** | **2.55** | 10 | +0.071 |
| 2 | **e0d6af42f673** | **total** corners | Team corners O | Start vs Viking | **Viking hjørnespark O6.5** | **1.97** | 10 | +0.064 |

### Market ID check (Start)

| Product | NT string | Odds on SSOT |
|---------|-----------|--------------|
| **DNB** | Uavgjort tilbakebetales: Start | **3.90** (not logged this run) |
| **DC 1X** | Dobbelsjanse 2-veis HU: Start eller Uavgjort | **2.55** ← logged |
| HUB Start | HUB: Start | 5.20 |

## Already open (ConfirmedPlaced)

| bet_id | Match | Selection | Odds |
|--------|-------|-----------|------|
| 782835d01f62 | Fredrikstad vs Sandefjord | Under 2.5 | 2.00 (board now 2.05) |
| 8afa5686cdd4 | Start vs Viking | BTTS Ja | 1.62 |

**Concentration note:** 3 open exposures on Start–Viking (BTTS + DC + Viking corners).  
**Dog+HC count: 0** · Seats B/C/D returned **0** placeables (honest −EV)

## Risk

Equity **528.73** · Open **40** · Remaining **~2**
