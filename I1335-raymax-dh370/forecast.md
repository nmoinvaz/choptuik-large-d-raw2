# Forecast of the raymax task (#1335), written 2026-12-30 16:14 UTC

## Step 1 runs: `turns_collapse.py echo` on 16 samples of solution 1

Before the runs. Basis: `light_rays_turns.csv` (turns at x = 0.995, 7 refinement levels; times 2 gives units of pi) and a power law
(D - D_end)^(-1/2) between D 3.5 and 3.8 (a guess of the shape, not a derived one; D_end = 3.462678).

| D | most turning / pi, forecast (range) | note |
|---|---|---|
| 3.425, 3.45 | 12 half echoes: 24 (18 to 30); 48 half echoes: 90 (60 to 120) | rings: grows with the time followed, no bound |
| 3.475 | 14 (9 to 20) | above the end by 0.0123 |
| 3.5 | 8.2 (7.8 to 8.6) | the table value 4.1037 turns |
| 3.55 | 5.8 (4.8 to 7) | |
| 3.6 | 4.8 (4.0 to 5.8) | |
| 3.7 | 3.9 (3.3 to 4.5) | |
| 3.8 | 3.46 (3.4 to 3.5) | 1.7313 turns |
| 4 | 2.74 (2.70 to 2.78) | 1.3699 turns; the run on D 4 gave 2.7398 at 16:14 |
| 5 | 1.60 (1.58 to 1.62) | 0.7987 turns |

Two samplings of one D agree within 1 % (bar) where the value is below 10 pi. The random starts (x 0.01 to 0.995) never exceed the
cone starts. Time: 2.3 min per sample at D 4 on a loaded machine; 16 samples on 5 processes: 15 to 25 min; the rings at 48 half
echoes 4 times longer. Memory: 60 MB per process.

## Reading forecast for the collapse of step 2 (not run yet)

The collapse program's rays start at 0.1 to 3 feature scales and end at 30 feature scales, and the stored table's rays start at the
cone x = 0.995. The collapse level at D 4 (1.88 pi, 2.07 pi) is below the 2.74 pi of the solution, so I forecast that the two do not
agree within 5 % unless the starts are matched, and that matched starts give a number within 15 % of the collapse level.

## Step 1 result (2026-12-30 17:05 UTC; files r3/echo_*.csv, merged in turns_collapse_echo.csv)

Counting. A ray is followed with the Hamiltonian flow h = x pi + alpha sqrt(pi^2/a^2 + 1/x^2) of the stored solution (conformal
metric, Runge-Kutta 4, 100 steps per half echo) from its start to the first step with x >= 1 (the light cone) or to 12 half echoes.
The turning is the sum of the signed angles of the position about the center over the steps, in units of pi (a straight line is 1,
flat space gives 0.99996 at most, control exit 0; counting every step twice gives 2.0 and exits 1). Only the part inside the cone
counts. Starts: x = 0.995 at 481 aims (pi - exp(q), q from ln 1e-6 to ln(pi/2)) times 24 phases of two echoes, then six more levels
of 61 aims x 12 phases each, zoomed around the largest; plus 2000 random starts at x 0.01 to 0.995 in any direction and phase.
Quoted: the largest of the cone starts. Two samplings per D: another state or another number of nodes in x^2 (nq).

| D | most turning / pi, sampling A | sampling B | gap | largest random start | my forecast |
|---|---|---|---|---|---|
| 3.4 (rings) | >= 14.40 at 12 half echoes | not sampled twice | | 25.2 | |
| 3.425 (rings) | >= 13.95 at 12 half echoes | >= 13.95 | +0.02 % | 24.5 | 24 (18 to 30): missed, the follow time limits it |
| 3.475 | 11.524 | 11.524 | 0.000 % | 10.16 | 14 (9 to 20) |
| 3.5 | 8.232 | 8.232 | 0.000 % | 7.54 | 8.2 (7.8 to 8.6) |
| 3.55 | 6.123 | 6.123 | 0.000 % | 5.91 | 5.8 (4.8 to 7) |
| 3.6 | 5.146 | 5.146 | 0.000 % | 4.96 | 4.8 (4.0 to 5.8) |
| 3.7 | 4.081 | 4.081 | 0.000 % | 4.01 | 3.9 (3.3 to 4.5) |
| 3.8 | 3.463 | 3.463 | 0.000 % | 3.34 | 3.46 (3.4 to 3.5) |
| 4 | 2.740 | 2.740 | 0.000 % | 2.69 | 2.74 (2.70 to 2.78) |
| 5 | 1.597 | 1.597 | 0.000 % | 1.56 | 1.60 (1.58 to 1.62) |

The two samplings agree because they find the same sharp maximum. What each +/- is: the spread over the search grid is 0.1 %
(D 3.5: 8.207 with 121 first-level aims, 8.224 with 241, 8.232 with 481; the stored table of light_rays_turns.csv has the first,
which `--naim=121` reproduces). The ray integrator is the same in all of them, so a shared error of the flow would not show.
The 12-half-echo ray at D 3.4 and 3.425 is still inside the cone at the end: those two numbers are lower bounds that grow with the
follow time, and the random starts are already above them.
Not yet: the start set of the collapse program (0.1 to 3 feature scales, see step 3).

## Step 1 addition (2026-12-30 18:45 UTC)

At D 3.425 with 48 half echoes the cone-start ray is still inside at the end: turning >= 87.60 pi (r3, not converged). The lower
bound grows without a limit that this follow time shows, as the rings predict.

## Step 2/3 forecast (written 18:45 UTC, after the first N 160 runs of D 3.5 to 3.8 were read; the later cases are not yet read)

What the first runs showed (shell 3.5/3.6/3.8, gauss 3.5/3.6/3.8 at N 160, `s2/logs`): the largest turning of any ray rises with
closeness, then stays flat from about 10^-5 on. Per spawn group, the flat part comes from the early groups (the first swing),
and the late groups climb with depth to about 3 to 3.6 pi at D 3.5, then fall to about 1 pi where the grid no longer resolves.
Matched start set in solution 1 (`turns_collapse.py matched`, D 3.5): a spike in phase, 5.18 pi at one of 98 phases, about 2.07 pi
elsewhere. The collapse takes 14 groups per echo at 0.25 in tau, so it hits the spike or not by chance.

Forecast, scored later:
- Collapse levels (coarse sampling: 12 radii x 120 directions, 0.25 per group) stay below step 1's number at every D: 35 to 60 %
  of it at D 3.5, closer at D 3.8 (60 to 80 %). They do not agree within 5 %.
- Finer sampling (960 directions, 0.05 per group) lifts the late-group maximum at D 3.5 to 4.5 to 6 pi.
- The number of echoes shown at D 3.5 within double precision is 3 (4.6 decades each) and at D 3.8 four; the climb is flat after
  the first swing's value is passed at about 3 echoes. D 3.475 lies beyond double precision: forecast only.
- p_ring / p*: gauss bump has a ring in the initial data above p about 1.15, so 1 - p_ring/p* is 5 to 20 % at D 3.5 to 3.8;
  shell below 1 %.

## Scoring (written 2026-12-31 02:30 UTC, after the runs; numbers from solver/newmath/turns_collapse_*.csv)

| Forecast | Outcome |
|---|---|
| Step 1 values in range | 8 of 9 in range; D 3.425 missed (the follow time limits it: 13.95 pi at 12 half echoes, 87.60 at 48) |
| Collapse levels stay below step 1, 35 to 60 % at D 3.5, closer at 3.8 (60 to 80 %), no agreement within 5 % | Right: echoing part 36 to 59 % of step 1, any ray 37 to 75 % (bump 37 to 69 %, shell 56 to 75 %), rising with D; agree within 5 % in 0 of 14 (D 3.44 has no step 1 number) |
| Matched starts give a number within 15 % of the collapse level | 9 of 12 cases: the echoing part is 80 to 98 % of the matched maximum; outside 15 % at D 3.7 (both families) and the shell at D 3.475 |
| Finer sampling lifts the late maximum at D 3.5 to 4.5 to 6 pi | Wrong: dense run (57 groups) gave a collapse max of 3.18 pi |
| Echoes shown at D 3.5 within double precision: 3 | Wrong: 2.05 at k 8 |
| D 3.475 beyond double precision | Right (still rising at k 8) |
| Bump p_ring/p* 5 to 20 % | Right: 10.7 to 19.1 % |
| Shell p_ring/p* below 1 % | Wrong: 3.7 to 13 % at D 3.44 to 3.8; 0.49 % at D 4 only |
