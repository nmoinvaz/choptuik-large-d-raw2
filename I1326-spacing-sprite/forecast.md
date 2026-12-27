# Forecasts, written 2026-12-27 11:21 UTC, before static_cone.py explain was run

Known to me before writing: the plateau table (plateau.csv) and the step table of solutions_all_D.csv: step n^1.5 is 15.0 to
15.3 for k >= 3 at D 6 to 13; dmin falls by F about 2.5 per solution at D 8.5; the plateau rates at d = 0.1 are about 6.4
(arriving) and 3.1 (leaving) at D 8 to 10. Not yet compared: any formula of (a) to (d) with the steps.

- (a) F fixed: FAIL. F varies 2.7 to 2.4 with k at D 8.5 and 9.7 to 1.5 over D. step = 2 ln F / rate with rate 4 or n/2: FAIL
  (the data say 2 ln F/step is 2.0 to 2.2, not 4 or n/2 = 2.5 to 5).
- (b1) pi/Im lambda at Lam = 0: FAIL (2.0 against 0.92 at D 8.5; none at all for n >= 8).
- (b2), (b3) half turn at the echo frequency: FAIL by a factor 2 or more.
- (c) null round trip: FAIL; no n in it, steps change 4.5-fold over D 5.5 to 13.
- (d) the plateau pair: its rates fit the relation within 10 to 25%; I expect no formula in it to give the step to 2%.
- Control (rate of D + 2) fails for anything that passes: not applicable if nothing passes; planted run shows the control works.
- Verdict forecast: none of (a) to (c) explains the step; the relation explains the plateau rates, not the spacing.
