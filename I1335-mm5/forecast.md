# forecast (written 2026-12-29 before the first ring_waves.py run)
- flat test (c = a = 1, x_min 0.01, dxi 0.02, order 6): first three rates -l-k to 5e-3. Run time under 1 min per case.
- stored test: D 6, 5, l 2, 3 within the bars of the docstring (Re 0.05, Im 0.1). Expect the right edge (one-sided stencils) to be the risk.
- mutants a1, noang miss.

## after the first runs (03:20 UTC)
- Without a sponge the power iteration finds cone-localized modes (Re -0.8 at D 6, l 2; they move with the grid) instead of the stored -1.518 +- 0.407i. The stored-rate test is therefore done by evolving the stored eigenfunction for one half echo (not by power iteration).
- With a sponge from x = 0.3 the leading wave at D 3.2, l 16 sits at x = 0.0300 (the stable ring: 0.0297) with Re lambda = 0.597 (forecast n/2 = 0.60).

## scan (written 03:28 UTC before the scan of D 3.2, 3.3, 3.4 with the new stopping rule)
- Each (D, l) takes 1 to 10 min; the 11 values of l at one D take about 40 min on one core. Result expected from the first runs: leading Re lambda at l >= 16 equal to n/2 within 0.05 (0.60, 0.65, 0.70 at D 3.2, 3.3, 3.4) with x of the leading wave at the stable ring (0.0297, 0.0440, 0.0640).
- Expected miss: the Im lambda of the written forecast (2 pi l turns + (j + 1/2) theta) / T leaves out the action integral of (pi dx - h dtau) over the ring's half echo; I expect it to miss and a corrected one to fit.
- Expected: the unstable ring's family at +0.03 (D 3.4) not to be the leading one; the second method (Chebyshev-xi monodromy) to agree with the time domain on the leading rate to 1e-3.
- Area of the stable region (rays): expected l_one_level = 2 pi / A of order 3 to 10 at D 3.4, falling as the ring rounds at 3.2.

## takeover, without the sponge (written 2026-12-29 03:37 UTC)
- D 6 l 2 with a sponge from x = 0.9 grew at +1.886 (t3_D6_xs0.9.log): I expect the sponge to act as a mirror that moves in with x = const, so it is not safe for the scan.
- Without any sponge at D 3.2 l 16 and l 8 the leading rate should come back as with it (+0.5969, +0.5876, to 1e-3); at D 4 and D 3.5 the leading rate is expected negative. 2 to 6 min each, 4 in parallel.

## takeover results without the sponge and bars (written 2026-12-29 03:48 UTC)
- D 3.2 l 16 / l 8 without sponge: +0.59684 / +0.58761, with it +0.5969 / +0.5876: agree. D 3.5 l 16 grows: +0.0444 (dxi .02), +0.0453 (dxi .015), +0.0446 (diss 50), +0.0442 (sponge from 0.3): the coordinator's "D >= 3.5 no family" may be wrong.
- Scan: no sponge. Each (D,l): base run, then from its subspace a finer grid (dxi x 0.75) and half the time step. Bar: leading |dRe| <= 0.01 both times.
- x_min bar: leading Re moves by <= 0.002 when x_min goes from 0.006 to 0.012 at D 3.2 l 16; expected to pass (the ring is at 0.030).
- flat: passes as before (second bar), noang exits 1. stored (D 6, 5; l 2, 3): 4 of 4 pass, a1 and noang exit 1. About 3 min.

## x_min scored, stored test changed (written 2026-12-29 03:52 UTC)
- x_min bar FAILED: D 3.2 l 16 leading Re +0.2730 (x_min .012), +0.5962 (.006), +0.5968 (.003): the wave reaches down to about 0.006, below the ring. The scan uses x_min <= 0.004 at the ring states and halves it as a third check.
- stored: failed 4 of 4 at first. The reference pencil was wrong for it (mode_wave_grid.py, then too coarse a grid of mode_wave_grid2.py): at Nx 36, M 24 it passes 4 of 4 with the bars unchanged.
- flat: passes (second bar), noang exit 1, as forecast. The grid of this test is finer with less dissipation than the scan's (dxi .01, diss .5 against .02, 5).
- checks per row: grid (dxi x 0.75), dt (cfl .4), x_min/2, each |dRe| <= 0.01.

## scan (written 2026-12-29 03:54 UTC), commit f52b3c6a7, no sponge
- Time: D 3.2 to 3.4 about 40 to 60 min per D for the 11 l with checks; D 3.5 to 5 about the same; area 20 to 60 min.
- D 3.2, 3.3: leading Re > 0 from a small l (l <= 4) and within 0.02 of n/2 = 0.60, 0.65 for l >= 16. D 3.4: the same from l about 8, within 0.03 of 0.70 for l >= 16.
- D 3.5: grows at l = 16 (+0.044) but not at l = 32 (-0.158): I expect no growth at l >= 24 and growth only in a window of l. D 3.8, 4, 5: no l grows.
- All rows at the ring states pass the three checks; rows below Re = -0.8 (D >= 3.5) may fail them (cone modes).

## second method changed (written 2026-12-29 03:58 UTC, before the runs)
- The pencil of mode_wave_grid2.py finds no eigenvalue near the time domain's +0.127 +0.281i (D 3.5 l 8) on any grid tried up to 48 x 64 or 40 x 96
  (nearest 0.47 to 1.1 away, moving with the grid): t/second_try.log, t/second_shift.log. The mode's e^(-lambda tau) W carries time harmonics up to about 47
  (units 2 om) at x = .127 and 87 at x = .02, and the pencil solves for W / x^l, which weights the center.
- Instead: the full monodromy over one half echo, Chebyshev collocation in x on [-1, 1] folded by parity, no x_min, no dissipation, RK4.
- Bar: its eigenvalue nearest the time domain's is within 0.01 of it on two N, and its rightmost eigenvalue is that one. --mutate=a1 must exit 1.
- Forecast: passes at D 3.4 l 8 (+0.605) and D 3.5 l 8 (+0.127); a few minutes each.

## 2026-12-29 04:07 UTC second method: bar changed after results

The bar written before the monodromy ran (nearest within 0.01 on two N, and rightmost) failed on its "rightmost" half at D 3.5: eigenvalues
far to the right that move with N and delta. New bar, set after seeing this: nearest within 0.01 on each grid, and no eigenvalue shared (0.02)
by two consecutive grids right of the time domain's rate by more than 0.01. Also changed: the points are drawn to the center (x = delta sinh kX),
and the W_x/x coefficient was wrong in the first version ((n-1)a^2 for 1+(n-1)a^2).

## 2026-12-29 04:13 UTC area, finer grid (96 directions, dr about a third, 200 half echoes), about 30 min
Forecast: D 3.4 area moves by less than 30%; D 3.3 and 3.2 by less than 15%; the order 3.4 < 3.3 < 3.2 stays.

## 2026-12-29 05:36 UTC scan C split by D (three processes), its first process stopped at its own CPU budget's reach
Forecast: done by 07:30; no l at D = 3.8, 4 or 5 has Re lambda above 0; most rows stay unconverged.

## 2026-12-29 08:02 UTC scan C scored
Done 07:58, not by 07:30 (missed by 28 min). No rate above 0 at D = 3.8, 4 or 5 (largest -0.41): met. 28 of 33 leading rows unconverged: met.
