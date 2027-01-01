# Forecasts, Rust port of polar.cpp

Written 2027-01-01 12:48 UTC, before any Rust run. Machine: Mac M5, 18 cores, 48 GB, load near 12 from other
sessions. Limits: 6 threads, 24 GB, end by 22:42 UTC.

Measured for the forecast, one thread, n = 3210: Accelerate dgetrf 0.165 s, dgetrs with 643 columns 0.080 s,
multidouble 10.11.0 factor_f64 1.52 s.

| stage | run | forecast of wall time | forecast of result |
|---|---|---|---|
| a | solution 1, M 96 and 128 | under 1 min each | C++ values to 2e-13 |
| b | solution 2, M 224 and 256 | 15 min each | 7.6963085225 to 1e-8, grids agree to 1e-9 |
| c | solution 3, M 320, S 48, one Newton step | 5 min | |
| c | solution 3, from the C++ state | 45 min | 11.32497234544 to 1e-7 |
| c | solution 3, both moved starts and a second grid | 3 h | both return to 1e-7 (least sure) |
| d | solution 5, D 4 | not run | needs radial degree 1024 or more |
| e | controls on solution 1 | 10 min | coefficient fires, kink does not, as in C++ |

Memory: solution 3 under 4 GB.

Solution 5: polar_resolution.csv gives degree 323 for 1e-3 of the field and "1024 or more" for 1e-5. At M 1024 one step
of the tangent factors a system of order 10250, about 35 times the work of M 320, and a piece holds 2050 unknowns.

## 2027-01-01 13:38 solution 3, M 320, two starts at 3 threads each (written before the run)
- A, from the flow start (runs.py): may not converge without the C++ damping; if it does, 11.32497234544 in about 3 h.
- B, from the C++ state: one Newton step 10 min; 11.32497234544 to 1e-7 in at most 8 steps, about 1.5 h.

## 2027-01-01 14:04 solution 2 again, six runs, 3 threads, beside run A (written before the run)
- Same periods as the first pass (r2) in the digits the grid fixes, every log "converged", about 1 h in all.

## 2027-01-01 14:32 scoring and next
- 13:38 run A: did not converge (wrong forecast of "may"). Stopped at it 7: residual 0.10, lambda 0.028, period 11.3250234 and drifting. Run B: stopped after one solve; its full Newton step moves the period by -0.127 and a field by 3e4, so the C++ state at residual 1e-8 is outside the linear range.
- Next (written before the run): solution 3 from the flow start on coarse grids M 128, 192, 256, S 48, map 0.01, 3 threads. Forecast: M 128 converges (1 min a step) with a period within 1e-3 of the flow program; 256 is doubtful. At most 2 h.

## 2027-01-01 14:56 scoring and next
- 14:32 coarse grids: wrong. M 128, 192 and 256 are under-resolved (start residual 1.6e4, 3.3e2, 2.6e1) and Newton refuses.
- 14:41 start residuals: map 0.001 is worse than 0.003 (6.0e5 at M 320, 8.2e3 at M 384).
- Probe of the Newton step at the C++ state, 3 threads (written before the run): 10 min; the step is Newton's (rest as e^2), and the largest e with a linear residual is 1e-5 or less.

## 2027-01-01 15:13 scoring
- Probe: right on both. Step 489 s plus 13 residuals (12 min). Rest 3.25e3 e^2 down to e = 1e-12, and only e below 3e-12 is linear.
- Drift and weak singular values at the same state (written before the run): 5 min; drift 3.2e13 as in C++, smallest sigma near 1e-16 of the largest.

## 2027-01-01 15:17 solution 3 moved starts and the controls (written before the runs)
- Moved starts +-0.1 % from the C++ state, 2 threads each, at most 12 steps: neither converges (the probe), about 2 h; periods stay near 11.3338 and 11.3162, not back to 11.3249724.
- Controls, 1 thread: coefficient fires (exit 0), --mutate same exits 1, kink does not fire (exit 1), 10 min.

## 2027-01-01 15:45 confirm, solutions 1 and 2 (written before the runs)
- Both accepted. Solution 1 (M 96, finer 128, 1 thread): 2 min. Solution 2 (M 224, finer 256, 2 threads beside 4 others): 45 min.

## 2027-01-01 16:25 scoring
- Moved starts: right that neither converges. Wrong on the time (15 and 37 min, not 2 h): both ended "Refused". The start moved up left for 11.3403, not near 11.3338.
- Controls: right on all three.
- Confirm: right, both accepted. Solution 1 under 2 min, solution 2 in 42 min.
