# Forecasts (written before the runs)
- 1/98 join, c90_73r against itself: dist 0, the join holds for r_new up to r_u / kappa(new->old) with r_u = (1 - Z)/C ~ 7.6e-14 and kappa 1.6008, so ~4.7e-14: about 33x the 1.449e-15 of `far_box_join.py numbers`.
- 1/98 join, c90_73 (unrefined): FAIL narrowly. Star-norm distance (weights >= 1, l2 over the block) ~ 1e-13 against the room 7.6e-14 - 1.6 r_new.
- chain.sh (nk_point walk D inf -> 300 -> 250 -> 200 -> 175, float64): unknown time, guess 10-30 min total.
- box4/box5 dist at D 200: 4.12e-25 (stored), expect the same to 3 digits.
- far_box_cone run on test_poly7.json (7 Chebyshev nodes, box 1/173..1/98, r_new 1e-14): pieces of width about 3e-5 to 1e-4 (the box is 4.4e-3 wide): 60 to 200 pieces at 13 s, 4 procs: 5 to 15 min. Result: exit 0; largest e m^2 at e = 1/98 about 0.0234 (rho/(e m^2) about 1.7); least |Y(0,1)| about 2.74; defect < 1e-8.
- nk_point D 100 center against c90_73r (conv M 73, J 90): l1 distance 1e-12 to 1e-8 (the two systems differ above harmonic 71).

# Scores (2026-12-28 03:40 UTC)
- c90_73r against itself: dist 1.6e-59 (zero up to the balls), r_new max 4.7523e-14 (forecast ~4.7e-14): right.
- c90_73: FAIL, as forecast; the distance is 4.64e-13 in the star norm (forecast ~1e-13): verdict right, size 4.6 times off.
- chain.sh: about 40 min with other jobs running (guess 10-30): late.
- box 4 / box 5 at D 200: 4.1196e-25 (stored 4.12e-25): right.
- far_box_cone run on test_poly7: 16 pieces closed at once, 3 pieces by cutting from one; about 2 min (forecast 60-200 pieces, 5-15 min): wrong on pieces and time. Numbers: e m^2 0.02335 (forecast 0.0234), rho/(e m^2) 1.715 (1.7), |Y(0,1)| 2.7332 (2.74), defect 1.2e-11 (<1e-8): right.
- nk_point D 100 against c90_73r: l1 2.5e-14 (forecast 1e-12 to 1e-8): better than forecast.
