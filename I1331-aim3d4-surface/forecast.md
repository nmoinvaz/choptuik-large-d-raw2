# AIM_THREE_D4: strength and aim tuned together, starting near solution 3 at D = 4 (#1331)

[AIM_THREE.md](AIM_THREE.md) found that at D = 12 a start next to solution 3 goes over to solution 1 and does not stay
near solution 2. This note asks the same in four dimensions.

## Forecast

Written at 2027-01-01 17:41 UTC, before any run that starts at solution 3. What had been run: short evolutions of the
stored slices of solutions 1, 2 and 3 to their next zero, to see where their past light cones sit in the frame of
[AIM_TUNE_D4.md](AIM_TUNE_D4.md).

| Forecast | Chance | Reason |
| :-- | --: | :-- |
| a start 10⁻³ from solution 3, tuned, goes to solution 1 in the end | 85 % | solution 1 is the only one with a single growing mode |
| it comes within 0.1 of solution 2 at some zero | 15 % | solution 2 has three growing modes and one tuned number; 0.14 at best at D = 12 |
| at most one zero is within 0.1 of solution 3 | 90 % | its fastest mode grows 4×10⁷ per half period |
| the state and map of solution 3 give the flow program's five rates within 1 % | 60 % | the frame has to be about 4.5 times wider than for solution 1 |
| the known case (solution 1, same frame) parts at 100.15 within 2 % | 80 % | the wider frame coarsens the grid near the center |

The frame. At a zero the program of AIM_TUNE_D4.md cuts to a domain 0.38 of the radius of solution 3's past light cone,
which would throw away most of the data that fix its end point. The runs here cut 4.5 times wider.

18:07 run: refs --sol=3 --w=3 --J=480 (5 processes). Forecast: 10 to 20 min; Delta within 1e-3 and five rates within 1 % (70 %).
18:31 refs --sol=3 --w=3 --J=480 restarted with differences (6 processes). Forecast: 8 to 15 min; Delta within 1e-3 and five rates within 1 % (70 %). The first try (complex step) was stopped at 18:27 after 20 min in its first derivative.
18:49 refs --sol=3 --w=3 --J=480 --modes=32, stop at 1e-4 (the map jumps at the grid's error). Forecast: 13 to 18 min; rates within 1 % (60 %).
19:28 refs --sol=3 --w=3 --J=480 --Jstate=800, no Newton (6 processes). Forecast: 6 to 12 min; pass (85 %). The 18:49 run: rates 3.0895 2.1849 1.6769, Delta of the Newton point 11.341 (fail); evolved-state Delta 11.32462.
19:39 known.lst, 6 float64 borders of starts on and next to solution 1 (6 processes). Forecast: 10 to 20 min. At cut 1.65, J 240 and 320: |p*| < 3e-5 on solution 1, ends hold it >= 5 half periods and part at 100.15 within 2 % (80 %).
19:58 s3run.lst: 28 float64 borders from solution 3 (itself and +-1e-3 of modes 1, 2, 3; J 240 and 320; margins 1.35 and 1.15) and one known-case rerun, 6 processes. Forecast: 40 to 80 min. |p*| of the start on solution 3 below 1e-4 (70 %); every start ends on solution 1 (80 %); closest to solution 2 before it over 0.1 (75 %).
20:10 refs with data to 2.8 cone radii (6 processes). Forecast: 8 to 12 min, same Delta and rates (95 %). The 19:58 batch was stopped at 20:09: its positive perturbations end late/collapse with the ends never parting, the domain closing before the run ends.
20:12 refs with data to 2.8 cone radii (6 processes). Forecast: 8 to 12 min, same Delta and rates (95 %). The 19:58 batch was stopped at 20:09: its positive perturbations end late/collapse with the ends never parting, the domain closing before the run ends.
20:21 s3run.lst: 28 float64 borders from solution 3 (margins 2.5 and 1.75, J 240 and 320) and one known-case rerun, 6 processes. Forecast: 45 to 70 min. No border ends late/collapse at margin 2.5 (60 %); p* at the two margins agree to 5e-3 (60 %).
20:33 w6.lst: the failing starts with cuts twice as wide, 6 processes. Forecast: 8 to 20 min. m1p and m2p give borders whose ends part (60 %).
20:35 w6b.lst: 19 borders, the rest of the set at w = 6, 3 processes beside w6.lst's 3. Forecast: 30 to 60 min. Every border from solution 3 parts and ends on solution 1 (65 %); none passes solution 2 (85 %).
20:44 dd.lst: 3 double-double borders at w = 6, J 240, brackets about the float p, beside w6b.lst's 3 processes. Forecast: 40 to 90 min. Solution 1 held for >= 8 zeros by both ends, parting at 100.15 within 2 % (75 %).
20:54 L2test.lst: one start with the between-zero domain doubled. Forecast: 3 to 8 min; a border whose ends part (60 %).
21:13 j400.lst: the three starts with no parted border at J 320, on J 400, 1 process. Forecast: 15 to 30 min each; two of the three part (55 %).
21:34 w3.lst: the starts with no parted border at w = 6 on J 320, at w = 3, 2 processes. The J 400 run was stopped (20 min for a bracket of 2e-6). Forecast: 20 to 40 min; two of the three part (55 %).
21:55 dd3.lst: double-double at w = 3 on the negative starts (3 processes), 35 to 70 min; they hold solution 1 for >= 5 zeros and part at 100.15 within 5 % (65 %). w45.lst: positive starts at w = 4.5 (1 process), 40 to 60 min; two of three part (55 %).
22:18 dd6.lst: double-double J 320 at w = 6 for mode 1 and 2 plus, to 1e-22, 2 processes: 60 to 110 min; solution 1 held >= 4 zeros, parting within 5 % (65 %). w8.lst: mode 3 plus at w = 8, 1 process: 15 to 30 min; its ends part (40 %).
22:28 k8.lst: the known case at w = 8, J 320, 1 process: 10 to 20 min; holds >= 3 zeros and parts within 5 % (55 %).
22:39 ctrl.lst: horizon test turned: no border (90 %), 5 to 10 min.
22:51 dd8.lst: mode 3 plus in double-double at w = 8, 1 process, 30 to 50 min; holds >= 2 zeros and parts within 5 % (65 %). w3b.lst: J 320 margin 1.35 for the grid comparison, 3 processes, 10 to 20 min; p* within 1e-2 of J 240 (85 %).
23:12 final refs with Delta read from the cone data, 3 processes: 15 to 25 min; pass, same state bit for bit (90 %).
23:13 dd6b.lst: m2p restarted from its bracket with tol 1e-17: 10 to 20 min; holds >= 2 zeros, parting within 5 % (75 %).
23:13 j135.lst: the J 240 margin 1.35 borders again with the present state file (the first set used the earlier one), 10 to 20 min; p* within 1e-2 of J 320 (85 %).
23:44 m3m.lst: the third grid comparison, 1 process, 10 to 15 min; a border that parts, p* within 1e-2 of J 240 (70 %).
00:00 j480.lst: m2 plus and m3 plus on J 480, float64, with the known case at w 6 and 8; 4 processes, 25 to 45 min. Known case parts within 5 % at both widths (75 %). m2 plus within 5 % (45 %), m3 plus (30 %). If a rate stays outside, the miss stands.

Scores, written 00:26.
| forecast | score |
| :-- | :-- |
| 18:07, 18:31 refs | missed: both stopped for a faster method |
| 18:49 refs with Newton | missed: the Newton point failed on Delta |
| 19:28 refs without Newton | met |
| 19:39 known case | met |
| 19:58 first batch | not run out: stopped at 20:09 |
| 20:10, 20:12 refs to 2.8 cone radii | missed: Delta off by 3.4e-3 |
| 20:21 borders at margins 2.5 and 1.75 | missed on late/collapse, met on the margins |
| 20:33 w = 6 | met |
| 20:35 rest at w = 6 | missed on every border parting, met on solution 2 |
| 20:44 double-double at w = 6 | missed |
| 20:54 wider domain between zeros | missed |
| 21:13 J 400 | missed: stopped, too slow |
| 21:34 w = 3 | met |
| 21:55 double-double at w = 3; w = 4.5 | missed for mode 1 minus (stalled); w = 4.5 missed |
| 22:18 double-double J 320; w = 8 | missed (2 zeros, not 4); w = 8 met |
| 22:28 known case at w = 8 | met |
| 22:39 horizon turned | met |
| 22:51 mode 3 plus in double-double; J 320 margin 1.35 | missed (92); missed: J 240 runs had the earlier state file |
| final refs | met |
| dd6b mode 2 plus | missed (93) |
| J 240 margin 1.35 again; mode 3 minus J 320 | met; met |
| 00:00 J 480 | known case met; mode 2 plus met; mode 3 plus missed |
