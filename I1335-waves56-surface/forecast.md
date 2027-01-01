## F1 (written 09:38 UTC): flow solve of solution 4 at D 4.2, G2, from the stored state: converges (residual under 1e-17) in 3 to 5 Newton steps, 10 to 25 min on 4 threads; period equal to the stored Delta to 1e-6.
## F2 (written 09:51 UTC): known case from the flow state, solution 4, D 4.2, l 16, damping 1000, dxi 0.0075: +0.3541 + 0.2009i within 1e-3; about 45 min on one thread.
F1 scored: right; converged in 4 min, period equal to the stored one to 1e-12.
F2 scored: right; +0.354099 + 0.200886i, difference 3.8e-5, 28 min.
## F3 (written 12:12 UTC): G2 solves of s5 D 4.55 (predicted from the walk), s6 D 4.65 and 4.7 (from walk states) converge to under 1e-17, 5 to 20 min each on one thread; periods of the s6 ones within 1e-5 of the walk's.
F3 scored: wrong; a G2 Newton step took 13 to 16 min on one thread, the three solves were stopped. Walk states (20/24/18) are used instead: at D 4.7 the walk state has residual 2.1e-8 on the G2 grid and its period moves 2e-8 in one step.
## F4 (written 13:02 UTC, before any wave on s5 or s6): ring formula, solver/newmath/waves_higher_forecast56.csv. l=16 waves (damping 1000, both grids) end within 0.05 in D of 4.5195 (s5) and 4.6658 (s6); I expect within 0.01, as on s4. Rate positive at s5 D 4.5 and s6 D 4.65, negative at s5 D 4.55 and s6 D 4.7.
## F5 (written 14:01 UTC): s5 D 4.5 waves give a bunch of modes at +0.12 to +0.20 that move with the grid, above the ring's +0.04. I expect them to be grid modes: they fall or move under damping 3000, half step and dxi 0.006, and s5 D 4.2 l 16 gives the ring's +0.54 + frequency within 0.03.
F5 note (14:29 UTC): waves at s5 D4.5 and s6 D4.65 cluster at +0.15..0.5 with energy at the cone, wandering for 7 iterations; not the ring mode. l=32 and extra l=8 runs dropped.
## F6 (written 14:52 UTC): s5 D 4.2 and 4.3 l 16 show a mode within 0.03 of the ring's rate and frequency (+0.544 0.061i; +0.408 0.092i), the same on both grids at D 4.2.
## F7 (written 15:18 UTC): damping 10^4 keeps solution 4's ring mode at D 4.2 within 0.01 of +0.354; s5 D 4.2 keeps a mode near +0.44 or shows one near the ring's +0.544.
## F8 (written 15:28 UTC): s5 D 4.3 l 16 on two grids agrees within 0.01 and lies within 0.05 of the ring's +0.408; s6 D 4.2 shows a mode near +0.61 above its grid modes.
## F9 (written 15:48 UTC): damping 10^4, s5 l 16: D 4.3 keeps the mode within 0.01 of +0.381 + 0.132i; D 4.4 shows it at +0.30 within 0.05, frequency 0.13 within 0.03.
F8/F6 note (15:48 UTC): s6 D 4.2 sample fails its checks (between nodes 7.7e-3); not run.
## F10 (written 15:51 UTC): s5 D 4.2 l 8: ring formula +0.676; the l 16 gap of -0.10 suggests the converged leading mode is at +0.50 +- 0.08 (if the gap goes as 1/l it is near +0.47).
## F11 (written 16:13 UTC): s5 D 4.2 l 12 lands on the line through l 8 and 16, +0.537 within 0.015 (ring formula +0.610); s4 D 4.2 l 8 agrees with its ring formula within 0.02 (control of the formula at low l).
F11 scored (16:25 UTC): s5 l 12 +0.5357, right; s4 l 8 +0.563 against its ring's +0.568, right.

Scores (16:44 UTC):
F4: no wave run brackets an end, so the 0.05 bar was not tested. The signs it named for D 4.55 and 4.7 did not appear: every run there has a positive leading rate (they move with the grid).
F5: wrong on D 4.2 (the leading rate is +0.44, not the ring's +0.54). At D 4.5 the modes moved with damping 3000 and step 0.006, as written; the half-step run was stopped unfinished.
F6: wrong; D 4.2 and 4.3 show no mode within 0.03 of the ring's rate and frequency. Its two frequencies (0.061, 0.092) were also folded wrongly; the ring formula's are 0.297 and 0.278.
F7: right; solution 4 +0.353 against +0.354; s5 D 4.2 kept +0.436.
F8: wrong; the two grids at D 4.3 differ by 0.039 (+0.381, +0.420). Both are within 0.03 of +0.408. s6 D 4.2 was not run.
F9: right; D 4.3 +0.389 + 0.152i (rate within 0.01), D 4.4 +0.259 + 0.142i.
F10: wrong; l 8 gave +0.627, above the range 0.42 to 0.58.
