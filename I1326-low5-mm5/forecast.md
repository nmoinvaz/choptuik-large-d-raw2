## Solution 5 at D 5, from solutions 1 to 4 (written 2026-12-30 16:08 UTC, before any solve; fc/fc.py, output fc/fc.txt)
- Rule A (the step from solution 3 to 4 at D 5 again): Delta(5) = 13.798.
- Rule B (that step times the ratio of the last two steps at D 6.25, 1.0101): Delta(5) = 13.824.
- Rule A at D 6.25 is 0.017 low, so B is the one I expect to be nearer; my range is 13.80 to 13.84.

## Round trip (written 2026-12-30 16:08 UTC, before the first conversion)
- Conversion of D 7, 6.6, 6.25 on 128 points: under 2 min each, under 3 GB.
- Solves on 128 points, 3 threads: 10 to 20 min each, about 4.2 GB (solution 4 at D 4.9 took 10 min and 4.2 GB).
- D 7 and 6.25 come back within 1e-6 of the stored period; 6.6 within 3e-6.

## D 6.4205 and 6.7947 on 96 points (written 2026-12-30 17:20 UTC, just after their start)
- Both solve with the f64 factors, as D 7 and 6.6 did, in 15 to 35 min each, about 2.8 GB each.
- Delta within 1e-8 of the start (the log-grid value) at both.

## D 6.7947 with --curve=1e-14 (written 2026-12-30 17:30 UTC)
- The stages 1e-12 and 1e-19 pass by the second Jacobian, the stage 1e-26 converges by the fifth; under 15 min on 2 threads.
- Delta within 1e-8 of the start, error by the rows below 3e-9.

## D 6.4205 and 6.7947 with --tol=1e-4 (written 2026-12-30 17:53 UTC)
- Both end SOLVED at Jacobian 2 (the first exact one), in 8 to 15 min each.
- Delta within 3e-9 of the start, constraint below 1e-8.
