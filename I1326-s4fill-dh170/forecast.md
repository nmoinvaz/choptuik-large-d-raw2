# forecast.md: #1326 s4fill (times from `date -u`)

## Stage 1: periods and time per point (written 2026-12-31 19:57 UTC, before any solve)
- Periods: fc/fc.txt (written by fc/fc.py, polynomial in ln(D - 2) through the six nearest stored values, exact interpolation).
  Forecast error of that polynomial by leave-one-out: 1e-6 to 3e-6 at D 5.08 to 5.75 (spacing 0.1), 4e-5 to 3e-4 at D 6 to 8 (spacing 0.4 to 0.5).
  So the forecast is a check only after the points between are in; the solve's start must come from the walk's neighbors at spacing 0.1 to 0.15.
- Time per point: 40 to 90 min on 1 thread (the D 5.39 solve of I1326-low4-mm5 took 18 min on 2 to 3 threads of an M5 Pro under load).
  Peak memory 2 to 3 GB per solve on 96 points; 4 at once: 12 GB at most.
- Whole task: stage 3 is 13 points, stage 4 is 8, stage 5 unknown; with 4 solves at once 10 hours reach stage 3 and part of stage 4.

## Stage 2: known case D 5.39 (written before the run)
- Start predicted by order 6 in 1/D from the solved states 5.08, 5.18, 5.28, 5.3, 5.5, 6 (taper 32). Forecast: SOLVED, Delta 10.032947816 within 1e-6
  of the stored 10.03294781636, top quarter of harmonics below 1e-8, constraint below 1e-9, 45 to 90 min.
