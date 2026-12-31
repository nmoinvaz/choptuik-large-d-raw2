# Forecasts

## Stage 1: the test (2026-12-31 10:37 UTC)

Seen before writing: w of solutions 2, 3, 4 at D 4 (misses -1.25e-2, -1.46e-3, +2.6e-4).

Pass criteria, fixed here:
- At a D, take the three highest solutions that have data there (each interpolated in D inside its own range).
- If the steps are monotone and shrinking, the limit is Aitken's (w_k - d2^2/(d2 - d1)) and the spread is |limit - w_k|.
  Otherwise the limit is w_k and the spread is |w_k - w_(k-1)|.
- Pass: |limit - formula| <= spread + interpolation error.
- Controls: s = sqrt(n) and sqrt(n + 2) must fail at every D; reversed time must fail the curve; a planted curve comes back.

Forecast: passes at every D from 3.2 to 5.5; at D 6 to 8 the misses are largest (a few 1e-3) and the limit still passes.
At least one D has non-monotone steps, D 4 among them. Run time under 10 minutes on one process.

Score (2026-12-31 10:53 UTC): wrong. The limit passes at D 3.2-3.4 and 5.3-8 and FAILS at D 3.5-5 (w misses by
up to +5.8e-4 +- 3.2e-4 at D 4; the steps of solutions 2, 3, 4 change sign, so one geometric term does not describe them).
The state table took 106 s (first try 10 min, too fine a grid).

## Off the cone (2026-12-31 11:00:56 UTC)

Test: at RT's interior nodes, with g = omega4^- / D^- ln r and q = omega4^+ / D^+ ln r, the exact solution requires at
every point, with no free number, E1 = |g + q| - u (1 + g q) = 0, u = 2s/(s^2+1), and
E2 = 2m/r^(n-1) - [1/n - (n-1)/n (1-g^2)/(s + sigma g)^2] = 0, sigma = -sign(g + q).
Forecast (not yet computed): at xi = 0.8 the largest |E1| over an echo is below 0.05 for the highest solution at D = 4
and 6, and falls by 2 or more from each solution to the next.  It grows toward the center, where the exact solution
cannot hold (2m/r^(n-1) never vanishes on it).  s = sqrt n and sqrt(n+2) leave a floor that does not fall with k.
Confidence: 0.6.  Under 2 minutes.

Score (2026-12-31 11:05:29 UTC): max |E1| at xi = 0.8 (node nearest) is 1.3e-3 at D 4 (solution 4) and 1.9e-3 at D 6 (solution 5),
under 0.05 as forecast.  It falls from solution to solution by about 2 at most nodes and grows toward the center, both as
forecast.  s = sqrt n, sqrt(n + 2) give 5e-2 to 1e-1 (controls exit 1).

## Stage 2 (2026-12-31 11:05:51 UTC)

Task's guess: miss of solution k ~ exp(-2(s-1) L), L the wait.  Forecast (seen: D 4, 6, 8 curve ratios, not fitted): the
rate is below 2(s-1) at every D, so the guess fails; no single power of s-1 fits.  Confidence 0.8.  Seconds.

Score (2026-12-31 11:26 UTC): right. All 56 rates are below 2(s-1) (rate/guess 0.06 to 0.57, D 3.4 to 38); no one power of s-1 fits.

## Cone mass check (2026-12-31 11:14:24 UTC, written after the run: no forecast was made)
First bar 1e-6 on the residual failed for 21 of 118 states (up to 1.0e-4).  Cause: the stored states' own error.  Bar moved to
1e-3; the wrong equation gives 0.28 to 1.4.

## 2026-12-31 11:34 what the center does during the wait
Measure: q_c(t) = s sqrt2 dphi/dln T at the center, T the center's proper time to the singular point; a flat uniform
collapse has q_c = +1 or -1 for all T.
Forecast: during the waits the center is a uniform collapse, its sign changing with the reversal. Pass: for the highest
solution stored at D 4, 5 and 6 the share of the echo (in ln T) with ||q_c| - 1| < 0.05 is above 0.5 and grows from each
solution to the next. Otherwise wrong. Run time: under 1 min.
Scored 11:35: wrong. The center's |q_c| averages 3.39 to 5.88 over 123 states, never within 0.05 of 1 for
more than 0.005 of the echo (center.log; planted collapse exit 0, planted 1.2 times too fast exit 1).
2026-12-31 11:41:57 regen: full table from the documented commands; forecast 8 min, same content as committed
2026-12-31 11:48 new state: solution 4 at D 3.35 (raw2 beb7ba3e). Forecast w - formula there = -7.4e-4 +- 1.5e-4 (from -3.9e-4 at 3.5 and -6.2e-4 at 3.4); the rest of the table unchanged except that limit may use it. About 8 min.
2026-12-31 11:51 score: solution 4 at D 3.35, w - formula = -7.02e-4 (forecast -7.4e-4 +- 1.5e-4): right. Limits unchanged (9 of 19). Next: the note's command block in a fresh copy, about 10 min, forecast: the same table as regen_head, center/limit/rates/collapse exit 1, the rest 0.
