## Solution 5 at D 5, from solutions 1 to 4 (written 2026-12-30 16:08 UTC, before any solve; fc/fc.py, output fc/fc.txt)
- Rule A (the step from solution 3 to 4 at D 5 again): Delta(5) = 13.798.
- Rule B (that step times the ratio of the last two steps at D 6.25, 1.0101): Delta(5) = 13.824.
- Rule A at D 6.25 is 0.017 low, so B is the one I expect to be nearer; my range is 13.80 to 13.84.

## Round trip (written 2026-12-30 16:08 UTC, before the first conversion)
- Conversion of D 7, 6.6, 6.25 on 128 points: under 2 min each, under 3 GB.
- Solves on 128 points, 3 threads: 10 to 20 min each, about 4.2 GB (solution 4 at D 4.9 took 10 min and 4.2 GB).
- D 7 and 6.25 come back within 1e-6 of the stored period; 6.6 within 3e-6.
