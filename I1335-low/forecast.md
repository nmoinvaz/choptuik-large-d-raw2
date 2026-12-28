# forecast (written 2026-12-28, before the runs)
- step 1 (modes, tensor and vector, D 150/100/70, l 2,3,4,6): tensor rightmost within 1e-3 of -l at D 150, within 3e-3 at D 70; vector 1-l minus 0.02 (D 150) to 0.1 (D 70) at l = 2. Both chains ~25 min each.
- ladder (tensor and vector, l 2,3,4,6, D 150,100,70,67.74,60.01,55,50,45.05, ~64 jobs per type at ~80 s each, run in 2 processes): ~85 min each, started 06:20 (date -u). Forecast: tensor within 3e-5 of -l down to 45.05 (D=70 had -l-3e-6 at l=2; shift grows ~ as 1/D^2 times l^2); vector l=2: -1.05 at 70, -1.07 at 60, -1.10 at 50, -1.13 at 45 (shift of order 0.05 per 10 in D); no pair becomes complex, none right of -0.9 (l=2).

# scores (2026-12-28, after the runs)
- step 1: tensor shift at D = 150, 70 was 1e-6, 3e-6 (forecast 1e-3, 3e-3: right, loose). Vector l = 2: 0.015 and 0.049 below 1 - l (forecast 0.02 and 0.1: right in order, loose).
- ladder: wall time 28 min per type (forecast 85 min: wrong, jobs took 50 s, not 80 s). Tensor within 3e-5 of -l down to D = 45.05: right for l = 2 to D = 50 (<= 4e-6), wrong at 45.05 (6e-5, change 3e-3) and at l >= 3 below 55. Vector l = 2: -1.0643 (60), -1.0901 (50), -1.1108 (45) against forecast -1.07, -1.10, -1.13: right, a little high. "No pair becomes complex": wrong, l = 4 from D = 70, l = 6 from D = 100, l = 3 from 55.
- grid: forecast that the grid gives the two zeros within 2.5 h: wrong (neither at D = 67.74 nor D = 10 for the field).
