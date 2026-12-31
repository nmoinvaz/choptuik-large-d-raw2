# Two lobes, solution 1, D 10 to 60: written 04:24 UTC 30 Dec 2026, before any converged rate in the gap
Known: rate x (D - 2) = -3.538 at D 10 (complex pair, Im 0.443 omega), -3.587 at 60.0056 and -3.577 at 67.74 (class B, real), -3.536 at 200, -3.522 at 10000; -2.742 at 8, -1.650 at 6. Class A: -6.12 at 60, -5.72 at 67.74.
If the two sides are one curve, rate = -3.55/(D - 2) to about 3 %: -0.241 at 16.76, -0.126 at 30.07, -0.104 at 36.07, -0.0934 at 40.02.
But the two sides are not the same kind: real at 60, swinging at 10. A real rate can only start to swing by meeting another real rate of its class, so somewhere between there must be a meeting, or another shape takes over as the slowest.
Runs: mm5 out-gap1060 (scalar_waves.py of wip/i1335-scalarw 0cd4d0b48; states from raw1). Must first give -0.4423 at D 10 and -0.0618 at 60.
proof/A_all_modes_scalar_grid.md says no state exists between D 10 and 30: wrong, raw1 has hp states at 11.06, 16.76 and cont states at every whole D from 11 to 50.

# Result, 04:35 UTC 30 Dec (mode_scalar_grid.py by shift-invert, gap_follow.py; states hp/data/states; grids Nx 22, 26, 30, M 12)
- l = 1 rate off 1 by 5e-5 (D 11), 3e-4 (13), 2e-3 (15), 7e-4 (17), 5e-3 (19), 1.0e-2 (21), 3e-2 (23); Nx 30 is worse than 26 from D 13 up: rounding (float64), so D 20-55 needs double-double.
- Blue (odd class, real, class B of the series): -0.5405 (12), -0.4339 (13), -0.3715 (14), -0.3265 (15), -0.2732 (17), -0.2335 (19); x (D-2): -5.4, -4.8, -4.5, -4.2, -4.1, -3.97, against -3.61 at 55. Its partner -0.7305 (12), -0.803 (13): gap squared goes to 0 near D 11.7, then a pair -0.657 +- 0.155i (11), which is rank 2 at 10, 8, 6, 5.
- Orange (swinging, rank 1 at D 10): -0.436 +- 0.996i (11), -0.432 +- 0.910i, -0.431 +- 0.840i, -0.436 +- 0.784i, -0.452 +- 0.741i (15), -0.430 +- 0.614i (17): the rate stays near -0.43, the swing falls. Unconverged beyond: the swing reaches 0 near D 24 (Nx 22) or 31-33 (Nx 26); then two real ones in the even class, the class of purple (A).
- The two cross in rate near D 13: below it orange is the slowest, above it blue.
- My forecast -0.241 at 16.76 against blue -0.273 at 17.02 (-0.236 forecast there): 14 % off; -3.55/(D-2) is right in kind, not to 3 %. The match of orange at D 10 (-3.538) was chance.
