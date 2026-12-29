# forecast.md
- 2026-12-29 01:38 UTC: averaged tones of the solution 20 state (n20_m81, J 260, 240 bits) at J 260 and J 252: about 20 min, 4 to 8 tones above the front one resolved,
  growth step 0.50 to 0.53, frequency step 1.03 to 1.05 (the forecast of chain_forecast_20.csv gives 0.51 and 1.03 for the middle dots).
- 2026-12-29 01:43 UTC: corrected tones of solutions 12 (J 160) and 15 (J 145): 10 to 20 min each; growth steps within 0.01 of the solved steps of chain_high.csv
- 2026-12-29 01:47 UTC: corrected tones of solution 20 (J 260, 4 chunks of 5 tones): 10 min each; dots 1 to 19 within 0.02 of the corrected-tone ladder, step 0.50 to 0.52

## 2026-12-29 01:57 UTC table runs, solutions 2-12 and 15, each at the state's own J (4 at a time)
Forecast: all 12 finish within 60 min; each corrected miss below 0.03 except dot 1 (up to 0.07 at solution 15); the counts of tones above the front one equal k - 1.

## 2026-12-29 01:59 UTC scores
Solution 20 forecast (committed 097b2de00 at 01:57 UTC): scored against float64 solves of tones 10, 11, 13-19: corrected misses 0.0047 to 0.0147 (forecast of the run: dot 1 worst, others 0.02-0.03; the miss is smaller and least at tone 13), averaged 0.080 to 0.144. Steps in frequency 1.0272 / 1.0266 corrected vs solved at 13-14, 1.0567 / 1.0532 at 18-19. Forecast of the step: HIT. The tones 1-9 and 12 are not scored.
Table runs: J 100 on solutions 8-10 is too low (9: 7 of 8 tones; 10: 6 of 9); rerun at J 130. The forecast "counts equal k - 1" fails at J 100 for those.

## 2026-12-29 02:05 UTC leading-curve runs (mode_tones.py leading, solutions 6, 10, 20, 50; J 110, 130, 260, 480)
Forecast: growth steps about 0.57-0.58 (the earlier fitted closed form gave 0.58), frequency steps about 1.04, i.e. growth +5 to +10% against solved; solution 6, 10, 20 in 3 to 15 min, solution 50 in 1.5 h with fewer than 49 tones resolved.

## 2026-12-29 02:20 UTC score of the leading-curve runs
Solutions 6, 10, 20 finished in 0.6 to 4.5 min (J 110, 130, 260). Counts: the list has one dot fewer than k - 1 at 6 and 10 (the highest), two at 20, and J 170 gives the same tones as J 110 at solution 6, so J does not cure it. The front tone's analog (growth 1.6 to 1.7) is present at 6 and 10, absent at 20.
Frequency steps (and their rise rung to rung) match the solved ones within 0.4% at solution 20 (1.0097 against 1.0131 at 10-11, 1.0275 against 1.0272 at 13-14, 1.0475 against 1.0443 at 16-17, 1.0545 against 1.0504 at 17-18), as forecast "about 1.04".
Growth steps are too large, not +5 to +10% as forecast but +14% (6), +10% (10), +5% (20); the fall of the step per rung is right (-0.0018 against -0.0015 per rung at 20).
Solution 50 not scored yet.

## 2026-12-29 02:24 UTC item 4 (top of the ladder)
Result, not a forecast: |lam'_top| u_s = 0.172 to 0.196 for solutions 2 to 20 (u_s = theta0/beta of the leading curve); the tones of `leading` do not change with the series scale a (frac 0.5, 0.65, 0.85: same six values to 4 decimals at solution 6); the truncated spectrum above the top tone is empty (J 94, 102, 110 give the same 12 eigenvalues with Re > -4 at solution 6).

## 2026-12-29 02:28 UTC item 5 (front dot), `mode_tones.py front`
Averaged front tone miss against L = 2 (distance in lam'), then the 2 x 2 block with the conjugate twin (rate shifted by 2 i omega):
| solution | averaged | second order, one tone | 2 x 2 block | gap to twin | coupling product |
|---|---|---|---|---|---|
| 3 | 0.2617 | 1.1104 | 0.6711 (worse, exit 1) | 0.0885 | 0.0890 |
| 6 | 0.1838 | 0.8684 | 0.1129 | 0.0679 | 0.0520 |
| 10 | 0.1140 | 0.6136 | 0.0905 | 0.0611 | 0.0324 |
The one-tone second order is wrong by an order of magnitude because the twin's pole P/gap is 0.9 to 1.1. Sign flip (`--mutate=sign`) at solution 6: 1.416, exit 1.

## 2026-12-29 02:53 UTC score of solution 50 (leading curve, J 480)
Forecast (02:05): 1.5 h, fewer than 49 tones. Result: 48 min; 45 tones with growth above 1.9 (growth step 0.511 to 0.490, Im L step 0.968 to 1.042); top tone |lam'| u_s 0.1687 (next in the fall 0.1719 at 20). Time forecast was 2x too long; the count forecast held.
