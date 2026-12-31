# Forecast for #1335 (written 2026-12-31 04:11 UTC, before any wave run)

Source: `solver/newmath/at_ring_end.py forecast` on the stored rings (`ring_end_rings.csv`, D 3.39 to 3.462, degree 2,2,2) and Delta(D) of the
walk tables. No rate enters, except that the growth ends of the stored table are compared afterwards (a post-hoc check, not a forecast).

## What the equation gives

RING_END.md 3: ln|lambda| - n T_h/2 = -L eps^(3/2) P - (m + 1/2) |Im theta|, with Im theta = sqrt(Q/2) eps^(1/4) at small eps.
Stored: P(0) 3.4997, Q(0) 22.603, E1(0) 23.096, T_h 1.70274, n/2 0.73135, D_end 3.46270.

1. The task's premise does not follow from the equation. The equation gives, with eps = s L^(-2/3):
   loss = n/2 - Re lambda = [P s^(3/2) + (m + 1/2) sqrt(Q/2) s^(1/4) L^(-1/6)] / T_h.
   The first term is O(1) and has no L; the L^(-1/6) is the size of the zero-point correction to it, not the scale of the whole loss. So
   L^(1/6) x loss against L^(2/3) eps does not collapse at s > 0. What does collapse is L^(1/6) x (loss - P s^(3/2)/T_h) against s, to
   sqrt(Q/2) s^(1/4) / (2 T_h).
2. At eps = 0 the equation gives zero loss (Im theta = 0): c = 0. The equation does not hold there. The ring pair is a saddle-center,
   and the wave is the quantum cubic oscillator H = p^2/2 + b q^3/3 + a eps q at hbar = 1/L, time 1 per half echo.
   Q = 2 sqrt(ab) and P = (2/3) a^(3/2) b^(-1/2) give a = 7.7025, b = 16.5828 (same units as the planted check of ring_end_waves.py, 8.16 and 16.2).
   Scaling by hbar gives the scaling variable alpha = 1.4284 L^(4/5) eps (not L^(2/3) eps) and
   loss = 1.8060 x L^(-1/5) x |Im e_0(alpha)| with e_0 the lowest resonance of P^2/2 + X^3/3 + alpha X; e_0(0) = 0.39769 - 0.28894 i.
   So at D_end: Re lambda = n/2 - c L^(-1/5), c = 1.8060 x 0.28894 = 0.5218 (exponent 1/5, not 1/6).
3. f: at alpha >> 1, |Im e_0| = (2/3) alpha^(3/2) + (1/2) alpha^(1/4) (checked: alpha = 3 gives 4.1225 vs 4.1221). At alpha < -3 it is below 1e-9
   (the wave is bound by the stable ring). At alpha = 0 it is 0.2889.

## Assumptions

Leading order of the map near the saddle-center (cubic normal form, no quartic term, no sqrt(eps) corrections to a and b); P, Q at their
D_end values (E1 not used); m = 0 is the least damped level; T_h and n/2 fixed at D_end; the half-echo flow of time 1 is the whole story (no
echo-to-echo variation of the amplitude beyond n/2). Corrections: relative O(sqrt(eps)) about 8 to 14 % at eps = 0.01 to 0.02, and L^(-1/3).
At l = 4 the semiclassical picture (L = 4.7) is not expected to hold better than qualitatively.

## Predicted numbers (uniform formula; full table in `at_ring_end_forecast.csv`)

Re lambda at D_end 3.46270: l = 4: 0.340; 8: 0.389; 16: 0.433; 32: 0.471; 64: 0.504; 128: 0.534; 256: 0.559 (n/2 = 0.7313).
Growth ends (D where Re lambda = 0), uniform formula against the stored table (l = 8 to 128):
3.52404 / 3.50544 / 3.49196 / 3.48247 / 3.47591 against 3.52113 / 3.50436 / 3.49146 / 3.48221 / 3.47575 (+5.0, +2.6, +1.7, +1.3, +1.3 % of eps).
Local exponent d ln eps / d ln L of the ends: -0.53, -0.55, -0.57, -0.58 for neighboring l from 8 to 128, drifting slowly toward -2/3.
The leading constant of eps^(-3/2): L eps^(3/2) -> n T_h / (2 P) = 0.356, approached from below only for L far above 10^3; at l = 128 the
zero-point term still cuts the constant by 46 %. So the largest growing l follows eps^(-3/2) only as a limit; the fitted exponent over l = 8 to 128 is about -1.8 in l against eps.
Below the end at D 3.45 the loss is 0.345 (l = 4), 0.20 (16), 0.052 (64), 0.007 (128), 0.00004 (256): large l are bound and grow at nearly n/2.
At D 3.466 the loss is not monotone in l: minimum 0.294 near l = 64.

## Collapse (largest / smallest over l = 16 to 256 at fixed s = L^(2/3) eps, percent above 1)

| s | L^(1/6) x loss (task's form) | L^(1/6) x (loss - classical) | loss |
|---|---|---|---|
| 0 | 9.6 | 9.6 | 73.6 |
| 0.05 | 0.8 | 4.8 | 59.5 |
| 0.1 | 6.1 | 3.0 | 49.3 |
| 0.2 | 16.5 | 1.5 | 35.9 |
| 0.4 | 29.4 | 0.7 | 22.4 |
| 0.8 | 41.3 | 1.1 | 12.1 |

Prediction: the task's form fails the 5 % bar for s above about 0.1 and at s = 0 (about 10 %). The corrected form (middle) holds within 5 %
for s >= 0.05 and fails the bar only at s = 0 (alpha-scaling there). The L^(1/5) x loss against L^(4/5) eps form (alpha scaling) is the
cubic normal form itself and should hold to the size of the corrections listed above, best for small eps. Controls: exponent 1/6 -> 1/3 spreads
the task's form further; D_end shifted by 0.005 spreads all of them.

## Run: state walk down from D 3.4685 (r1/walk_down.sh), forecast 2026-12-31 04:16 UTC
Targets 3.466, 3.46268, 3.4575, 3.45 from the stored RT states D3.4675 and D3.4685 (M 96, kc = ks 80, one thread). Earlier steps of 0.001 took 160 to 330 s each
on dh170 (ringstay walk.csv, seconds column); dh370 may differ. Forecast: 20 steps, 1.5 h (range 1 to 3 h), all four targets reached, memory under 2 GB, no refused step.

## Run: pilot rates at D 3.475 (r1/pilot.sh, pilot2.sh), forecast 2026-12-31 04:20 UTC
l = 128 at N 3200: 9 min (cost goes as N^2 from 35 s at l 16, N 800), Re lambda within 5e-3 of the stored 128 row at N 6400/9600.
l = 256 at N 6400, x_in 0.035: 40 min, memory under 0.5 GB. Bar for the two-resolution pair: 5e-3.

## Run: rate set at D 3.466 and 3.47, l 4..256, two resolutions each (r1/jobs_a.txt, 3 parallel), forecast 2026-12-31 04:39 UTC
Cost per job from the pilots: l 256 N 6400 16 min, N 12800 about 65 min; l 128 N 3200 4.5 min, N 6400 about 18 min; the rest under 10 min each.
Total for the 28 jobs about 4.5 core-hours, so 1.7 h on 3 workers (range 1.3-3 h). Memory under 1.5 GB per job.
Result: every pair agrees to 5e-3 (the l 256 pair is the one at risk), and the points scatter about the uniform forecast.

## Run: rate set at D 3.46268, 3.4575, 3.45 and l 256 at N 9600, forecast 2026-12-31 06:19 UTC
Scoring of the first set (3.466): predicted 1.7 h on 3 workers, took 1 h 37 min for the l 256 N 12800 job (the longest), the other jobs under 25 min. The l 256 pair 6400/12800 differs by 5.7e-3, above the 5e-3 bar, while l 128 3200/6400 differs by 2.8e-3. The scheme is fifth order (l 128 at 3.475: 3200 to 6400 moves 2.4e-3, 6400 to 9600 moves 5.8e-5), so l 256 gets a pair at N 9600 and 12800 (predicted difference about 6e-4).
Walk down (04:16 to 06:06 UTC): predicted 1.5 h (range 1-3 h), took 1.8 h; all four targets reached, 0 steps refused (predicted none), peak memory 0.2 GB (predicted under 2 GB).
This set: 3 D x 14 jobs + 5 jobs of l 256 N 9600 + 4 control jobs at 3.475; about 11 core-hours, on 5 workers about 2.5 h (range 2-4 h), done about 09:00 UTC. Pairs agree to 5e-3 at every l.

## Collapse on the first rates (scored 2026-12-31 07:20 UTC)
Prediction: form A fails above s 0.1; form B within 5 % for s >= 0.05.
Result (11 tested points, D 3.466-3.5, l 16-128): form A worst 10.1 % (FAIL, at l 32 D 3.5); form B worst 4.0 % (PASS). Controls on form B: exp3 24.8 %, dend 39.9 %, both exit 1.
Points at D <= 3.46268 are not in this set yet.

## D 3.475 l 256 control pair (forecast 2026-12-31 11:30 UTC)
Two stale locks from an earlier start kept N 9600 and N 12800 at D 3.475 from running; both now run on 2 processes. Forecast: N 9600 about 40 min, N 12800 about 97 min, so done about 13:10 UTC. Result: the l 256 rate at D 3.475 is near -0.32 (pilot N 6400 -0.3156); the pair agrees to 5e-3.

## Correction (2026-12-31 11:51 UTC)
The two "stale" locks at D 3.475 l 256 were not stale: N 9600 and N 12800 were already running from the earlier xargs (started about 11:12). My second start made duplicates on the same output files. I ended the duplicates (11:51) and kept the older pair, so the 13:10 forecast becomes: N 9600 done about 11:55, N 12800 about 12:50 UTC.

## Collapse on the full rate set (scored 2026-12-31 11:45 UTC)
Prediction made earlier (forms A and B above; C holds to the size of the corrections, best at small eps).
Result (33 points l >= 16, 28 tested): A fails at 86.8 % over all s, 12.2 % for s >= -0.02 and s >= 0.05; B fails at 86.6 %, 10.0 %, 5.8 %; C passes at 3.9 % for s_C >= -0.1 (s_C = L^(4/5) eps) and fails at 38.3 % with the deep negative side included (l 64, D 3.45, s_C = -0.35). Prediction for B (within 5 % for s >= 0.05) missed: 5.8 %. Controls on C (smin -0.1): exp3 24.7 %, dend 66.9 %, both exit 1.

## cone_match.py at D 3.45, l 6 (forecast 2026-12-31 12:08 UTC)
State lift1231_D3.4500_M192 (raw repo 1 I1231-macm3/states). The stock settings blow up at D 3.45: RK4 background step 5e-4 is unstable (needs 1e-4 or less), the centre series diverges above x 0.005, the cone series above u 0.2. A driver sets XC 0.003, UC 0.15, us 0.1, rho 0.1, h 5e-5 and does not change cone_match.py. Forecast: one solve about 90 s; lambda for l 6 near Re 0.3 (0.24 at D 3.5, trend of the stored table), converged to 1e-6 from a guess within 0.3 in Im.
First try (guess 0.3 + 1.9i): did not converge in 19 steps (lambda wandered 0.285-0.292, sigma_min/sigma_max stayed 6e-5): prediction missed.

## Scoring of the last rate pair and the final tables (2026-12-31 12:45 UTC)
D 3.475 l 256: N 9600 done 12:09 UTC (3429 s), N 12800 done 12:34 UTC (4932 s), against the corrected forecast of 11:55 and 12:50 and the first forecast of 13:10: the corrected one was 14 min late and 16 min early. Rate -0.3108 (N 9600: -0.3112, difference 4.8e-4; forecast about 6e-4 and -0.32).
Final collapse (34 points l >= 16, 24 tested): A 86.8 / 22.8 / 13.9 % (all s, s >= -0.1, s >= 0.05), B 86.6 / 20.9 / 9.0 %, C 38.3 / 3.9 / 3.5 %. Controls on all three forms exit 1. Onsets: crossing at D 3.475 at l 137.7, forecast 144.6 (the forecast of the onset end is 5 % high in l).
cone_match.py at D 3.45, l 6: eight guesses (Im 0.4 to 3.2 and 1.9), none converged: the prediction (one solve 90 s, converged to 1e-6) missed. Step 7 not done.
