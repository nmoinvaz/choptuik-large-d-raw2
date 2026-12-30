# Forecast, written 2026-12-30 08:53 UTC before the solution-1 rate runs and before any resummation of a rate

What is known when this is written: lam_j of solution 1 at (M 17, J 60, K 8, 200 bits) for the front (lam_0 = 2): a1 = 3.0324522, a2 = -34.38130, a3 = 525.83, a4 = -8166.7,
a8 = -5.548e8, ratios -11.3, -15.3, -15.5, -15.8, -16.1 for j = 3..6. The rates 0 and 1 give lam_j = 0 to 1e-18 relative at order 4.

Step 2, solution 1 (the front, gamma = 1/lam_1 of the table).
- The ratios of the l_j head for n_s = D - 2 = -18.29 (the period's nearest singular point) and not for -16.29: expected n_s within 2% of -18.29 from the last 20 orders.
- Two truncations (M 21 J 100, M 25 J 120) agree on l_j to 1e-12 up to order 40 and to 1e-6 up to order 60.
- Resummed gamma against the stored solves, relative miss: below 1e-9 for D >= 20, below 1e-7 at D = 10, below 1e-5 at D = 4, below 1e-3 at D = 3.5. Below D = 3.3 the spread
  of the five fractions exceeds the miss and the series stops being useful. This is a guess from the period's 3.7e-9 at D = 4 with 60 orders, one operator more.

Step 3, the first pair of solution 2.
- (swing)^2 is smooth through the meeting where the swing is not: a fit of (swing)^2 against e over the last stretch before the meeting (D from the meeting dimension up to 1.4 times it)
  has a residual at least 10 times smaller than the fit of the swing itself, and the fitted line for (swing)^2 crosses zero at the solved meeting within 0.2 in D.

Step 4, meeting dimension from T^2 = 4P against the solved 19.2351, 25.7068, 32.2759, 38.99: relative miss 1e-3 for solution 2, growing with the solution number to 1e-2 for 5.
The states of solutions 10 and 11 at D = infinity are not among n1 .. n9, so 10 and 11 cannot be derived here. Baseline for 11 from the solved list alone (differences 6.47 6.57 6.71 6.89 7.05 7.20
7.22 7.18): 81.7, give or take 0.8.

Step 5, T^2 - 4P in s = k/(D - 2): the curves for k = 2..9 approach one curve for growing k, with a spread falling about like 1/k, zero at s = 0.138 within 3%.

Controls: dropping one order of X (j = 2) gives lam_j != 0 for the rates 0 and 1 (exit 1); dropping eps and gam gives a1 = -0.25, not 3.03 (exit 1; seen at M 17 J 60).

## Solution 11 (written 2026-12-30 before the step-4 numbers of solutions 6-9 are quoted; the solved rows of D 78.3, 81 and 85 were not looked at)

No D = infinity state exists for solutions 10 and 11, so the equations alone cannot give their meeting. The forecast is from
the meetings of solutions 2-10 in notes/DOTS_MOVE.md (D 19.235, 25.707, 32.276, 39.0, 45.88, 52.93, drawn-curve values
67.39 and 74.61 for 9 and 10): the steps between neighbours are 6.47, 6.57, 6.72, 6.88, 7.05, then about 7.2 and 7.3 (the
solution-8 value lies near 60.1, not quoted). The meeting strength k/(D - 2) approaches 0.1378 from below. Both give
D = 81.8 for solution 11, with a range of 81.3 to 82.4 (the range of the step 7.2 to 7.7 and of the strength 0.1376 to 0.1380).
The derived chain of solutions 2-9 will be scored against this only as a trend; solution 11 itself is not derived.

## Score of the first solution 6 and 7 meetings (2026-12-30 14:25 UTC, before the M 31 rerun)
Written before the second truncation of solution 6 (M 31, J 110) is read. Expectation: the series of solutions 6 and 7 lose digits
earlier than those of solutions 2-4 (the ratios of successive coefficients are steady to order about 20 for 6, 15 for 7, not to 50),
and the second truncation of solution 6 agrees with M 21 to 1e-8 or better up to order 20, and no further than order 35.

## Score (2026-12-30, after the final tables; numbers from notes/DERIVED_RATES.md)

- Front's n_s within 2% of -18.29: held (-18.2912 from 80 orders, 0.01%).
- Two truncations agree to 1e-12 up to order 40: missed (1e-10 at orders 10 to 30).
- Gamma miss below 1e-9 for D >= 20, 1e-7 at D 10, 1e-5 at D 4, 1e-3 at D 3.5: held (1.5e-13 at D 20 to 100, the stored floor; 1.4e-16 at D 10 to 20; 1.2e-7 at D 4 to 5; 7.7e-6 at D 3.5 to 4). Not useful below D 3.3: held.
- (swing)^2 smooth where the swing is not, zero within 0.2 of the solved meeting: held for the smoothness (the swing's polynomial is 0.9 to 2.1 low, sq's within 0.9); missed for 0.2 (misses 0.24 to 0.88 for the one- and two-row interpolants of sq).
- Meeting misses, relative, 1e-3 growing to 1e-2 for solutions 2 to 5: missed. Actual 3.2e-4, 3.7e-4, 4.2e-4 (M 31), 1.5e-4.
- Solutions 10 and 11 cannot be derived (no states). Solution 11's forecast D 81.8 (81.3 to 82.4) stays unscored; its solved rows were not read.
- Curves approach one curve with a spread falling like 1/k and a zero at 0.138 within 3%: held for the zero (Aitken 0.1385), missed for the spread (exponent 1.1 to 1.6 at s <= 0.10).
- Solutions 6 to 9: the first M 21 runs scattered (31 to 54 for solution 6); the M 31 runs of 6 and 7 give 45.8849 and 53.1339 against drawn 45.88 and 52.93. Solutions 8 and 9 at M 25 give no stable meeting.
