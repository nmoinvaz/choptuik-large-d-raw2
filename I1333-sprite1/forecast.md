# Forecast (written 2026-12-27 13:08 UTC, before the list)

One case (D 12, r_1, K 80, box about -28 < Re < 6, 0.05 < Im < 12) takes 5 to 10 minutes; the first is running (started 13:04).
If it takes 8 minutes, the 13 values of D times r_1..r_4 (about 48 cases) on 4 processes take about 100 minutes.
Expected result: only real rates and no complex pair near zero at D >= 5 (the earlier winding in the box -3 < Re < 6 at D 12 r_1 gave 2 more zeros than the real ones: one complex pair
between -3 and -0.487), so I expect a few pairs with Re between -3 and -0.5, moving toward zero as D grows or falls: unknown which way.
launched 13:12: four processes a-d
14:06 start D=4 j=1 K=240 (h_c); forecast 25 min, expect the nearest pair near -1.4 (extrapolation of D 4.5 to 5)

## Scoring (written 14:35 UTC)

- Time per case: forecast 5 to 10 minutes. Actual 3 to 5 minutes at K 80 on 4 processes (the D = infinity cases 2 to 4 minutes, in spite of the box to -64); 14 minutes at K 180 (D 4.5), 13 minutes at K 240 (D 4, no result).
  The list took 80 minutes of wall time (13:10 to 14:28), not 100: a hit on the total, a miss on the case (too slow by a factor of 2).
- Result: forecast "a few pairs with Re between -3 and -0.5". Actual: every stable pair has Re <= -1.588, so the nearest is 3 times farther than the forecast's -0.5; at D 12, r_1 the
  nearest is -2.52. A miss on the size, a hit on "no pair near zero". The forecast of which way the nearest pair moves ("unknown") is now answered: toward zero as D falls.
- D = 4, r_1 (14:06): forecast 25 minutes and a nearest pair near -1.4. Actual: 13 minutes, and the case does not close (the planted rate 1 is above the box's edge D - 3.02 = 0.98 and the
  winding number is 3 against 1 real rate found). A miss.
14:34 final rerun with the final script, K=auto target -4, four processes f_a..f_d; forecast 50 minutes, same rows as before up to the K chosen
