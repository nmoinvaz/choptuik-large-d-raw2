# Forecast (written 2026-12-27 03:16 UTC, before running anything)

Three most likely ways to a wrong period with small steps in M and in the layout:

1. **A table in less than quad-double inside the quad-double residual.** `functools.cache` on `cheb(N)` is filled by the
   double-double Pieces object, which `one()` builds first at mp.dps 50; the quad-double object then reuses 50-digit
   Chebyshev points, derivative and integration matrices, and `lay`'s x. Also built in double-double and then promoted:
   `fine.k` (the cut combination, from `s.join`), `gam` (float64, harmless as a grid), and `clean`'s keep. At a gain
   of ~1e29 a 1e-50 table error costs ~1e-21 (harmless), but a 1e-32 error (k, or any dd constant) costs ~1e-3 of the
   author's-test scale, so the largest suspect is whatever is dd. My forecast: the cached tables are the largest error
   (about 1e-50), k is dd (1e-32 to 1e-31 relative), and the period moves by less than 1e-9 either way.
2. **A small Newton step does not bound the error along the weak directions.** The acceptance tests (sweeps, GMRES,
   `left` < 1e-4) all use the same tangent and the same rounded float64 factors, so a residual along a weak direction
   can be 1e-20 while the step is 1e-14. I expect my 64-digit residual at the stored D 12 state to be ~1e-30 to 1e-26
   at the grid points, and the implied period error ~1e-3 to 1e-1 times the stated error for solution 6, with solution 7
   (p 20.3) the worst.
3. **Errors that M and layout steps cannot see:** the cut, uend and u0 stay fixed (cut 0.4, uend 1.3) in all neighbors;
   the derivative-jump rows not imposed at a cut may leave a jump of order the truncation error; the stated "error" is
   the larger last step, not a bound (previous review: 200 times too large at D 8.5 but equal to the error at D 12).
   I expect uend or layout changes to move the D 12 and D 14.75 periods by a few times 1e-9 to 1e-8, comparable to
   the stated 1.5e-8 and 5.3e-9, so those two rows are the thinnest.

Expected verdict: no fault larger than the stated errors; solution 6 at D 9.4 (9.5e-8) and solution 7 (5.3e-9) are
unproven for lack of a second method / margin; "error" wording.

## Run forecast: own solves (written 03:30 UTC)
`log_chain.py solve D13,D14,D11 states 12 65:3x32+64:1.3:0.0414 --exact --it=20`: about 150 s, 2 factorings, 2.9 GB, 4 threads.
Period 4.8391788740539 or 4.8391788742035 (the two layouts' starts differ by 1.5e-10, the note says), so I predict within 3e-10 of
either, last step below 1e-14, start off by 1e-5 to 1e-4 (else I adjust the start set). Another layout (3x28+60) predicted 1.5e-8 higher than
3x32+64 (steps shrink geometrically from -1.55e-8 for 52 to 64): within 5e-9 of 4.83917887 ; uend 1.4: within 1e-8 of the 1.3 value.

## Table-effect solves (written 03:40 UTC), from the stored x6 state, M 65 3x32+64 uend 1.3 u0 0.0414, `--exact`, one at a time, about 2-3 min each
control (author's tables): 4.8391788740539 +- 3e-12.  `--exacttab` (75-digit tables): within 1e-13 of the control (50-digit table error 5e-50 x gain 1e29 = 5e-21 even at
the largest entry-by-entry sum, so I expect no visible change).  `--perturb=1e-40` (random relative error in all radial matrices): period shift between 1e-12 and 1e-5
(author's one entry at 1e-34 gives 8.2e-6; many entries add up randomly, 1e-40 is 1e6 smaller: 1e-11 to 1e-9 predicted); this gives the gain from table error to period.
My start-dependence note: my first own solve from D 13, 14, 11 states gave 4.8391788861423, +1.2e-8 from the stored 4.8391788740539 at the same M, layout, uend, u0.

## Neighbor solves at D 12 (written 04:05 UTC), from the stored x6 state, `--exact`, 3 to 6 minutes each, one at a time
Series says the chain row is +3.2e-8 high at M 65 (series M step 1.2e-7); layout step 52 -> 64 was -1.55e-8.
- M 73 (3x32+64): 4.83917884 +- 2e-8 (I expect it to move toward the series: -3e-8).
- 3x36+72 at M 65: -5e-9 from the row (ratio 0.3 of the last layout step).
- 3x28+60: +3e-9 from the row.
- uend 1.4: within 3e-9 of the row.   cut 0.5: within 5e-9.   u0 0.05: within 1e-8.
If any moves the period by more than 1.5e-8, the stated error of the D 12 row is too small.

## Sensitivity solves (written 03:50 UTC), from the stored x6 state, same settings, 2 to 4 minutes each, after the neighbor solves
`--kscale=1e-3` (the cut matrices k times 1.001) and `--gamscale=1e-3` (the map's gam times 1.001): they change the discrete system, not the equations. I expect k to move the period by
less than 1e-10 (it enters through rows that vanish to 5e-13 and sit far from the cone) and gam by 1e-9 to 1e-8 (the start-dependence of 1.2e-8 seen between my solve and the stored one).
Planted-table solves: `--perturb=1e-40` moves the period by -1.1e-8 after the first step (seen); I expect the converged shift -1.1e-8 +- 3e-9 and `--perturb=1e-50` about -1e-18 (below the noise 1e-15).

## Residual in 64 digits through the author's solver (written 03:45 UTC), D 12, `resid64 --step`, one factorization, 2.9 GB, about 2 min
Phase 1 (done): my mpmath residual (own tables, own F by collocation) equals the author's quad-double residual at the stored state to 2e-48 (first rows), 1.6e-46 (second rows), 4e-51 (cone rows).
Phase 2 forecast: the step from the author's residual is the rounding of the stored double-double state (period change about 1e-30 or below); the step from my residual differs from it in
the period by less than 1e-12 (gain 1e29 to 1e31 times 1e-46 = 1e-17 .. 1e-15). A planted 1e-40 in one cone-point row moves the period by 1e-11 to 1e-9 (gain 1e29-1e31); at the cuts 1e9 or less.

## M 81 at D 12 (written 03:50 UTC), from my M 73 state, 3x32+64 then 3x36+72, about 3 to 5 minutes each, 3.5 GB
M 73 -> 81 step: -3e-9 (between 0 and -1e-8; series M 65 4.839178841659 suggests the limit near 4.83917884). 3x36+72 at M 81: within 3e-10 of 3x32+64.

## More M steps (written 03:52 UTC), one at a time after the M 81 job; each 4 to 12 minutes, at most 5 GB
- Solution 7, D 14.75: M 89 at 3x32+64 from the stored M 81 state. Last steps: M 73 -> 81 -1.5e-9. Forecast M 81 -> 89: -3e-10 (range -2e-9 .. +1e-9); stated error 5.3e-9 holds.
- Solution 4, D 6.6: M 89 at 25+25+25+25+24+24+38 from the stored M 81 state (+4.7e-7 was 73 -> 81, 57 -> 73 -5.9e-5). Forecast 81 -> 89: +5e-9 (range 1e-9 .. 5e-8), so the stated 4.7e-7 is about 100 times too large.
- Solution 6, D 9.4: M 105 at 26+26+26+25+25+40 from the stored M 97 state (89 -> 97 was -9.5e-8). Forecast 97 -> 105: -1e-9 (range -1e-8 .. 0). If memory over 5.5 GB I stop it.

## Other random shifts (written 04:00 UTC): `--shiftseed=1000 --rankplus=10`, from the stored D 12 state, 2 min
The elimination's random shifts (seed 0) are replaced by others and the rank raised by 10: a different inverse of the same tangent. Forecast: the period equals the control to 1e-14 and the last step is below 1e-20.
In the elimination test (`review_log_chain.py elim`), a corrupted small system gives a step wrong by 44% that the sweeps accept (last sweep 1e-12): I expect the acceptance by sweeps to share the inverse and so to be blind to it.

## uend from the series state (written 03:55 UTC)
`uend 1.4` from the stored state failed (start off by -0.34, NOT SOLVED, exit 1), so the uend variants start from the series state s6_D12_M65_J2090 (3 solves, 4 to 6 minutes each, M 65, 3x32+64, u0 0.0414):
uend 1.3, 1.2, 1.4. Forecast: the three periods agree with each other within 2e-8 and with the stored row (4.8391788740539) within 3e-8; a spread above 1.5e-8 would say the error needs a term for the map.

## resid64 on solution 7 (D 14.75, M 81, 3x32+64) and solution 6 (D 9.4, M 97, 28x5+42) (written 03:55 UTC), after the uend solves, 4 to 8 minutes each, 3.8 to 4.5 GB
Forecast: my residual equals the author's to 1e-44 or better at both; the period implied by my residual through the author's solver differs from the author's by less than 1e-12 (x7) and 1e-13 (D 9.4);
the cone-row gain is larger than at D 12 (p 20.3 and 14.7 against 12.3): about 1e31 for solution 7.

## Start dependence of solution 7 (written 04:05 UTC)
Results so far at D 12 (M 65, 3x32+64, same start's map): k x 1.001: +1e-13; gam x 1.001: -4.5e-10; cut 0.5: -2.1e-12; u0 0.05: +7e-12; 3x36+72: -2.1e-12; 3x28+60: +6.3e-10; 3x32+52: +1.5e-8.
The one solve from other starts (D 13, 14, 11) moved the period by +1.2e-8: gam differed by 1.6e-5 in a coefficient.
Test: D 14.75 from the series state (M 73 J 1500) to M 73 and then M 81 at 3x32+64 uend 1.3 u0 0.0674 (5 to 8 minutes, 3.8 GB), after the D 9.4 job.
Forecast: the period differs from the row 4.2830616633117 by 3e-9 (range 3e-10 .. 3e-8): a difference above 5.3e-9 would put the row's error under the start dependence.

## Score of the resid64 forecast (04:05 UTC; the first run at D 12 stopped at the cone-row plant, rerun queued)
Forecast: the step from the author's residual is the dd rounding of the stored state (period change about 1e-30 or below). Seen: the step is 4.7e-14, period +4.2e-16 (the stored
state is 1e-14 off a root of the system with k taken from it, k was taken from the start in the original solve). Forecast: my residual and the author's differ in the period by less than 1e-12. Seen: 8.7e-23.
Forecast gain at the cone 1e29 to 1e31 per unit residual. Seen: 4.6e26 (first rows, harmonic 10, U 1.006), 2.5e26 (second rows), 1.1e26 at the last cut, 3.3e8 at the first cut, 4.6e5 next to the center.

## Layout step of solution 7 at M 81 (written 04:10 UTC), after the D 12 resid64 rerun; 6 to 8 minutes, 4.5 GB
D 14.75, M 81, 3x36+72 from my own M 81 state of the series start. At M 81 the coarse layout 3x28+56 is 7e-8 below 3x32+64 (at M 73 only 5e-9 above); I forecast 3x36+72 within 2e-9 of 3x32+64 (range 3e-10 .. 2e-8).

## resid64 on my own converged state (written 04:35 UTC)
The step from the stored D 12 state was 4.7e-14, not the 1e-27 or less that a converged state gives. My explanation: the cut matrices k were taken from the start state of the original solve, and
`resid64` takes k from the stored state; the root of the system moves with k (1e-3 in k moves the period by 1e-13, section 2). Test: `resid64 --step` on my own control state t_control (solved with the k of its
own start x6, whose final state is 4.6e-14 from x6): forecast step 1e-20 or smaller. If it is again 4.7e-14 the explanation is wrong and the dd storage or the weak directions are the cause.

## gam x 1.01 on solution 7 (written 04:42 UTC), D 14.75 M 81 3x32+64 from the stored state, 6 minutes, 3.8 GB
The series start gives the same state as the stored one (M 73: 4.2830616647923 both), so the start-dependence test has no second start. Instead the map's gam is scaled by 1.01 (ten times the D 12 test,
which moved the period by -4.5e-10). Forecast: the period moves by 5e-9 in size (range 5e-10 .. 5e-8); above 5.3e-9 the stated error would be under the map's effect.

## Solution 3, D 5.4, M 81 (written 04:52 UTC), 4x28+64 from the stored M 73 state, 3 to 5 minutes, about 3 GB
The M step 65 -> 73 was +3.1e-7 and the agreement with the RT table +3.6e-9 at M 73. Forecast for 73 -> 81: +2e-9 (range -5e-9 .. +1e-8), which would move the agreement to within 3e-9 of the table's error 2.9e-10.

# Scores (written 05:08 UTC)

| forecast | seen | score |
|---|---|---|
| step 1, way 1: tables the largest error (about 1e-50), period moves under 1e-9 | radial qd tables 5e-50 from the cache; period moves 1e-15; but `k` is float64 (7e-16), not double-double | half right |
| step 1, way 2: small step does not bound the weak directions | the sweeps accept a wrong small system (44% off, last sweep 1e-12); my 64-digit residual and other shifts agree with the program | right on the mechanism, no effect on the rows |
| step 1, way 3: D 12 and D 14.75 thinnest | D 12 wrong by 2.0 times its error; D 14.75 right by 1000 times | half right |
| control re-solve within 3e-12 of the row | +1.2e-15 | right |
| `--exacttab` within 1e-13 of control | identical | right |
| `--perturb=1e-40` shifts 1e-11 to 1e-9 | +1.33e-8 | wrong (10 times more) |
| `--perturb=1e-50` about 1e-18 | +1.2e-15 (the noise) | right |
| M 73 at D 12: 4.83917884 +- 2e-8 | 4.8391788435485 | right |
| 3x36+72 at M 65: -5e-9 | -2.1e-12 | wrong (smaller) |
| 3x28+60: +3e-9 | +6.3e-10 | right in sign, 5 times smaller |
| cut 0.5 within 5e-9; u0 0.05 within 1e-8 | -2.1e-12; +7e-12 | right |
| uend 1.4 within 3e-9 (from the stored state) | that start failed (NOT SOLVED); from the series: 1.3, 1.2, 1.4 within 1.2e-11 | right after the change |
| k x 1.001 under 1e-10; gam x 1.001 1e-9 to 1e-8 | +3.6e-14; -4.5e-10 | k right, gam 2 times smaller than the range |
| resid64: stored step is the dd rounding (1e-30); my f differs in period under 1e-12; gain 1e29 to 1e31 | 4.7e-14 (k of the stored state); 8.7e-23; 4.6e26 at D 12, 1.7e30 at D 14.75 | step wrong, 2nd right, gain 3 orders low at D 12 |
| M 81 at D 12: -3e-9 (0 to -1e-8); 3x36+72 at M 81 within 3e-10 | +1.2e-10; +1e-13 | wrong size, right order |
| D 14.75 M 89: -3e-10 (-2e-9 .. +1e-9) | -4.3e-12 | in range, 70 times smaller |
| D 6.6 M 89: +5e-9 (1e-9 .. 5e-8) | +2.3e-8 | right |
| D 9.4 M 105: -1e-9 (-1e-8 .. 0) | +2.9e-8 | wrong (sign, size) |
| other shifts give the control to 1e-14 | identical state | right |
| uend 1.2, 1.4, 1.3 agree within 2e-8 | within 1.2e-11 | right |
| gam x 1.01 at D 14.75 moves 5e-9 | +2.2e-12 | wrong (small) |
| D 5.4 M 81 +2e-9 (-5e-9 .. +1e-8) | -3.8e-9 | in range |
| 3x36+72 at M 81, D 14.75, within 2e-9 | +2e-13 | right |
| resid64 on my converged state: step 1e-20 or below | 2.8e-21 | right |
