# forecasts (written before the runs; times from `date -u`)
- 2026-12-29 01:12 table run (`front_slope.py table`, 7 solutions x 2 blocks): about 3 minutes; a1 of solution 1 within 1e-11 of 3.032452167583 on block A (J 60 M 17), blocks A and B of solutions 6 and 7 within 3e-3 of each other.
- 2026-12-29 01:24 `mode_cert.py run inf130.json 48 25 --from=2.5,0 --to=2.52,0` (a piece 0.5 from the zero at 2): about 4 minutes, near/high/wide each below 0.9 (n1.md section 4 has 0.63, 0.60, 0.74 at Re 4).
- 2026-12-29 01:55 `front_slope_cert.py run inf130.json --J=56 --M=41 --x=4/5 --k=2`: about 2 min; theta below 0.8, half-width of a1 below 0.5 (the run at J 48, M 41 gave 0.82 with theta 0.777).
- 2026-12-29 02:05 batch of `front_slope_cert.py run` (main J 56 M 41 x 4/5; alt J 52 M 43 x 3/4; mutations g, rE, gauge, columns, border, r1 at J 48 M 41): about 15 minutes in all; main exit 0 with half-width near 0.49; g, rE, gauge, columns exit 1; r1 exit 0 (its effect, 0.076, is below the half-width); border exit 1 (singular border or no closing). Not scored yet.
- 2026-12-29 02:14 the batch again after fixing a negative error term (a difference of two float sums made a dropped-mass bound negative): same exits as the first batch except alt, which now exits 0 (gate: contains the fit value and lies right of 0); main half-width near 0.46 or a little more (the negative terms made the first values too small); 15 minutes.
- 2026-12-29 02:27 `mode_finite.py continue` of solution 1 from D = inf to D 5002, 2002, 1002, 502 at J 36 (conv_v's Newton, M 49): about 20 minutes, each state to |R| below 1e-9; then the eigenvalue of the pencil near 2 at each, (lambda - 2)/e within 2e-3 of 3.0324 - 34.38 e.
- 2026-12-29 02:31 final reruns (`front_slope.py` check with its four mutations, symmetries, finite, table): about 6 minutes; every plain command exit 0 and every mutation exit 1; the table's a1 equal to the committed CSV to the last printed digit.

# scored (2026-12-29 02:45, `date -u`)
1. table run: forecast 3 min, got 3 min (01:12 to 01:15); a1 of solution 1 on block A off by -2.5e-13 (forecast 1e-11): right; blocks A and B of solutions 6 and 7 differ by 4.8e-4 and 1.9e-3 (forecast 3e-3): right.
2. piece 0.5 from the zero: forecast 4 min and all three below 0.9; got 2 min, near 0.655, high 0.611, wide 0.756: right.
3. J 56, M 41: forecast 2 min, theta below 0.8, half-width below 0.5; got 111 s, theta 0.622, half-width 0.489: right (the first run, with the negative error term, gave 0.456).
4. batch: forecast 15 min, got 11 min; exits as forecast (main 0, alt 0 after the gate change, g, rE, gauge, columns, border 1, r1 0); main half-width forecast "near 0.46 or a little more", got 0.489: right.
5. continuation: forecast 20 min, got 2 min (conv_v's Newton took 3 iterations a step); |R| below 4e-14, forecast 1e-9: better; (lambda - 2)/e within 1.3e-7 of the fit's series at the worst D (forecast 2e-3): better.
6. final reruns: forecast 6 min, got 4 min; every plain command 0, every mutation 1, the table identical to the committed CSV: right.
