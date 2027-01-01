# I1326-exist2: can the existence of solution 2 at D = 4 be proved with computer assistance: the runs

Machines: a laptop (Apple M5) and an i7-7700 desktop (Linux). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Note: notes/SECOND_EXISTENCE_D4.md of the main repository, programs solver/rt/cone_*.py and solver/rt/rt_road.py.

| files | what |
|---|---|
| `s1_n80_h3.npz`, `s1_n100_h2.npz`, `s2_n80_h3.npz`, `s2_n100_h2.npz` | orbits of the light-ray flow, solutions 1 and 2, degree 80 and 100 (cone_rts.py) |
| `close_s1.log`, `close_s2.log` | multipliers, S and K2 on polynomials (cone_closing.py) |
| `res2.log`, `res3.log`, `S140.log` | the comparison flow and the map at two resolutions; S with 140 groups |
| `pilots.log`, `ratio1.npz`, `ratio2.npz`, `ratio2b.npz` | the timed pilot and its error bounds by column (cone_pilot.py) |
| `lin.log`, `mut2.log` | the map with those bounds (cone_linear.py --ratio) |
| `map2_200.npz` | the map of degree 200 that the Newton steps of the many-digit orbit use |
| `orbit2_a.json`, `orbit2_b160.json`, `orbit2_c200.json`, `orbit2_d.json`, `polish_*.log` | the orbit at 128, 160, 200 and 256 bits with the closing errors |
| `orbit2_e.json` | the same as `orbit2_d.json` with degree 400 and order 52 from window 105 on (solver/rt/data/exist2_orbit.json); with degree 320 everywhere window 114 missed the bar 1e-26 (1.4e-26) |
| `verify_a.log` to `verify_e.log`, `defect_*.csv`, `prof_*.npz` | the check in ball arithmetic of windows 1 to 73, 74 to 104, 105 to 118, 119 to 129, 130 to 140, and the bounds of the coefficient functions |
| `e127.log`, `e139.log` | trials on single windows |
| `mut.log` | the controls of the check, and window 1 again on the second machine |
| `check128.log` | the residual at points of window 128 by other formulas (cone_defect_check.py) |
| `tail.log`, `tail_controls.log`, `tail_x86.log`, `tailf.log`, `tailf2.log` | the bound of the part above a degree (cone_tail.py): certified, its controls, again on the second machine, and with float profiles |
| `ball.log` | the ball around the orbit (cone_ball.py) |
| `S280.log` | S with 280 groups |

Start states: I1326-quiet-mm5/s1_D4_M48.rts and s2_D4_M96.rts.
