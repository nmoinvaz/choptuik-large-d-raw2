# Forecast, written 2026-12-30 before any bisection or angle run

## What was already run (disclosed)

Eight pilot runs of the private null_collapse build, Gaussian p exp(-r^2), n = 2 (D 4), N 80, theta 0.3, bh 0.9, disp 0.001,
umax 30. p = 0.1, 0.3, 0.6, 1.0, 1.1: dispersed; p = 1.2, 1.5, 2.0: black hole; p = 3.0: undecided. So p* is in (1.1, 1.2) for
this family, and the largest M of the initial data was 0.81 at p = 1.0 and 0.9923 at p = 1.1. The Gaussian forecast below uses
those. The shell and the D 5 forecasts use no run, only the initial-data estimate max r^2 phi_r^2.

Held-still scan of solution 1 (r2/held.csv) was running when this was written; I had read the D 4 file only (48.4 % open, largest
M_0 1.22, C_max in the echo 0.2664).

## Definitions

- Ring indicator on the null cone, held still: M = (n - 1)(1 - g)/(2 g) + r^2 phi_r^2. A ring exists where M >= 1.
- p_ring: smallest p at which max over the run of M >= 1 (stop at the first u). p*: smallest p that forms a black hole (1 - g >= 0.9).
- Compared quantity: 1 - p_ring/p*.

## Forecasts

| case | p* | p_ring | 1 - p_ring/p* | why |
|---|---|---|---|---|
| gauss, n = 2 (D 4), phi = p exp(-r^2) | 1.15 (1.12 to 1.19) | 1.11 (1.05 to 1.15) | 0.03 (0 to 0.08) | ring is in the initial data; max r^2 phi_r^2 = 0.541 p^2 plus the (1 - g)/(2 g) term gives M = 1 near p = 1.1 |
| shell, n = 2, phi = p [exp(-(r-2)^2) + exp(-(r+2)^2)] | 0.9 (0.6 to 1.3) | 0.4 (0.3 to 0.6) | 0.5 (0.2 to 0.7) | r^2 phi_r^2 reaches 5.4 p^2 on the ingoing flank, so M = 1 at p about 0.43; half the energy goes outward, so collapse needs more |
| gauss, n = 3 (D 5), phi = p exp(-r^2) | 1.6 (1.2 to 2.5) | 1.1 (0.8 to 1.6) | 0.3 (0.1 to 0.6) | coefficient (n - 1)/2 = 1 doubles the compactness term, so the ring comes sooner than at D 4 |

Reading: where solution 1 has held-still rings (D 4 by trend), p_ring < p*, so the idea is a good estimate and not exact. The
Gaussian will look best because its ring is in the initial data and sits close to p*. A large 1 - p_ring/p* for the shell means the
cone-slice criterion fires for data that disperses (it counts outgoing energy in g).

## Largest turning angle as p -> p*

At D 4 the largest angle a ray turns before it leaves stays below about 4 pi as p -> p* (it levels off), since solution 1 has no closed
ring at D 4 (RING_END.md: none above D 3.4627). At D 5 it levels off too. It would grow without bound only below D 3.4627.

## Time and memory

- one run at N 160: 40 s (N 80: 10 s), peak 10 MB; two processes at most, 2 GB limit is not at risk
- bisection of p* to 1e-10: about 35 runs, 25 min per case; p_ring with --stopm: 5 to 25 min per case
- three cases p* + p_ring on two slots: about 1.5 h; angle runs (9 per case, rays on): 2 to 5 min each, about 1.5 h
- finish by 14:16 UTC cap with margin

## Added 2026-12-30 07:26 UTC, before the D 3.4 run at N 320 (tune gauss1.4 320 1.4995 1.52975 1e-9, 1 process)

- At N 160 p* is 1.498750 (bracket 1.4e-10); at N 320 two runs at 1.498 and 1.4987 and one at 1.4995 are dispersed with 2 zeros, so p* moved up by more than 5e-4.
- Forecast p* at N 320: 1.505 (range 1.4996 to 1.52). Time: 40 to 70 min, about 28 runs of 1.5 to 3 min.
- Forecast Delta per echo from the dispersed side at N 320: 3.41, 3.375, 3.367 (the third within 1 % of 3.36625). Bar: the second within 1 % of 3.36625 and the third within 3 %.

## Added 2026-12-30 07:39 UTC, before the final held-still table (34 states, three slicings, 1 process)

- Forecast: 25 to 40 min (about 40 s per state), every check passes, rows identical to the tables of r2, r3b and r7 (they are the same code and states).

## Added 2026-12-30 07:53 UTC, before the convergence controls of p* (gauss D 4, tol 1e-7)

- N 80: 15 runs, about 3 min total. p* within 3e-6 of the N 160 value 1.190828318 (a shift of order 1e-8 per doubling from N 160 to N 320 suggests a larger one from 80 to 160).
- cfl 0.25 at N 160: 17 runs, about 40 min. p* within 1e-7 of the N 160 value.

## Added 2026-12-30 08:24 UTC, before the pctl control (N 640, two runs)

- Forecast: 20 to 60 min. The black-hole side is black_hole and the dispersed side dispersed (exit 0); `--mutate=N` (N 320) exits 1 because the note puts the change elsewhere there.
- Scores of the convergence controls above: N 80 bracket 1.19082840 to 1.19082848 (forecast within 3e-6 of the N 160 value: hit, the shift is 7e-8). cfl 0.25 bracket 1.19082825 to 1.19082832 (forecast within 1e-7: hit, same bracket as N 320).

- Outcome: the pctl run at 08:30 UTC FAILED on the black-hole side (verdict dispersed). Cause: my control used dispersal fraction 0.1, the note's bracket was made at 0.001 (NEAR_SECOND_NULL.md, bump a tune). The control was wrong, not the build; its log is kept as r10/pctl_disp0.1_VOID.log. Rerun at 0.001 below.

## Added 2026-12-30 08:32 UTC, D 3.4 (n 1.4) at N 320 with this program's own rule (disp 0.001)

- Tune result at disp 0.1 (r6/nn320): p* 1.50021207 (bracket width 9e-10), Delta per echo 3.4226, 3.3837 (+1.67 %, +0.52 % of 3.366251788), the third 2.8247 is the truncated last interval (dispersal ends the run). The forecast bar (second within 1 %) is met; the third bar (within 3 %) is not, because of the truncation, not the grid. N 160 to N 320 moved p* by +0.098 %, so p* at D 3.4 is not converged in N: the angle test below is a statement about the N 320 program.
- Pilot of the two ends under disp 0.001: p 1.4995 and 1.5004, one at a time, capped at 30 min each. Forecast: 1.5004 black hole in under 2 min; 1.4995 dispersed in 3 to 15 min. If they disagree, the disp 0.001 rule moves p* (a lull) and I use the bracket it gives.
- Outcome of the pilot: 1.5004 black hole in 40.6 s (mbh 0.18), 1.4995 dispersed in 174.3 s; both as forecast. Next: pstar at n 1.4, N 320, bracket (1.4995, 1.5004), tol 1e-8: about 16 runs, forecast 25 to 45 min, p* within 2e-4 of 1.50021207 (the disp 0.1 value).
- Outcome of the pctl rerun (08:45 UTC): the first rerun at disp 0.001 but with p rounded to 10 digits still failed (verdict dispersed); with p at 17 digits (0.23159883770858869 and 0.23160243168559874, the near_null.csv values) it passed. The verdict of this run at N 640 flips with a change of 7e-12 in p, so the control must carry all digits. The binary is the one of the null-cone worktrees (same sha256 acf111ed...).

## Added 2026-12-30 08:50 UTC, p_ring at D 3.4 (n 1.4), N 320, gauss, tol 1e-8, one process beside the p* bisection

- Ring is in the initial data as at D 4 (max r^2 phi_r^2 = 0.541 p^2 reaches 1 near p 1.36, and the compactness term (n-1)(1-g)/(2g) adds some, smaller than at D 4 since n-1 = 0.4 against 1).
- Forecast: p_ring 1.15 (1.05 to 1.25), 1 - p_ring/p* 0.23 (0.17 to 0.30). Runs below p_ring go to the end (up to 4 min), above it stop at the first M >= 1 (seconds): about 28 runs, 30 to 60 min. Bracket start (0.3, 1.4995).

## Added 2026-12-30 09:50 UTC, angles at D 3.4 (n 1.4), N 320, k = 1 to 6, one process (p* bisection still on the other)

- Scores so far: p* at D 3.4 under disp 0.001 is in (1.5002120514, 1.5002120789) at 09:48 (forecast within 2e-4 of 1.50021207: hit, within 2e-8). p_ring at D 3.4: (1.19611821, 1.19611822) (forecast 1.15, 1.05 to 1.25: hit); 1 - p_ring/p* = 0.2027 (forecast 0.23, 0.17 to 0.30: hit). The first start of pring used the build without --stopm (usage error, no run done), voided.
- The angle runs use p* = 1.50021207885742, the black-hole end of the bracket at 09:50; the final bracket's width is 1.8e-8 relative, below 10^-k for k <= 6.
- Forecast: at k = 1 about 1.2 pi, at k = 3 about 2.2 pi (above 2 pi, the D 4 gauss value is 1.84 pi), at k = 6 about 2.6 pi. The growth per decade stops at 2 to 3 echoes because the grid loses the cone near the center (Delta of the third echo is off by 16 %), so the plateau seen at N 320 says nothing about unbounded growth. Time: 5 to 15 min per run, 1 to 1.5 h for six.

## Added 2026-12-30 13:25 UTC (network was down 09:52 to 13:19; runs had ended), scoring of the D 3.4 angle runs and the next ones

- Outcome, angles at D 3.4 N 320, p = p*(1 - 10^-k), p* 1.50021207885742: max angle / pi = 1.379, 2.388, 3.392, 4.310, 5.243, 6.064 for k = 1 to 6. The forecast (1.2, 2.2 at k 3, 2.6 at k 6, plateau from the grid) missed: the angle rises by 0.8 to 1.0 pi per decade with no plateau through k = 6.
- p* at D 3.4 (disp 0.001, N 320, tol 1e-8): bracket (1.50021206512451, 1.50021207885742), 16 runs. p_ring bracket (1.19611821284518, 1.19611822178215).
- Next: (a) angles k = 7, 8, 9 at N 320 (p below the bracket's lower end, so dispersed): forecast the rise continues, k = 9 at 7 to 9 pi, 5 to 8 min per run. (b) angles k = 1 to 6 at N 160 (p* 1.49874995427672 from the disp 0.1 tune; the 'run disperses' check fires if the disp 0.001 rule moves it): forecast the same rise per decade within 30 % (the angle counts echoes, and N 160 has 2 to 3 echoes), 4 to 8 min per run.

## Added 2026-12-30 13:40 UTC, scoring and a check that the D 4 plateau is not a resolution plateau

- N 160 at D 3.4 (k 1 to 9): 1.380, 2.388, 3.392, 4.311, 5.234, 5.954, 6.202, 6.238, 6.241 pi. N 320 (k 1 to 8): 1.379, 2.388, 3.392, 4.310, 5.243, 6.064, 6.461, 6.529 pi. Forecast (a) "k = 9 at 7 to 9 pi": N 320 k = 8 is 6.53 pi, pending k = 9, probably a miss; forecast (b) same rise within 30 %: hit (agreement to 0.3 % up to k = 4). The rise of about 1 pi per decade stops near k 6 to 7, at a level that rises with N (6.24 pi at N 160, 6.53+ at N 320).
- Check: gauss D 4 at N 320, k = 4, 5, 6, p* = 1.19082832336426 (the top of the N 320 bracket, 6.4e-8 wide, below 10^-k for k <= 6). Forecast: 1.875, 1.879, 1.880 pi within 1 % of the N 160 values (a physical level-off, not a resolution one). 5 to 10 min each.

## Added 2026-12-30 13:55 UTC, scoring of the D 4 check and the whole task

- gauss D 4 at N 320, k 4, 5, 6: 1.8750, 1.8792, 1.8796 pi against N 160 1.8749, 1.8792, 1.8796. Forecast within 1 %: hit (within 0.01 %).
- Main forecast (task text): p_ring < p* where solution 1 has held-still rings. Held: gauss D 4 (7.3 %), shell D 4 (0.49 %), gauss D 3.4 (20 %); no gap at D 5, where the stored solution has no held-still ring. Size forecasts: see notes/RING_THRESHOLD.md section 5 and the earlier sections of this file.
- Misses: shell p* (0.296 against 0.9), D 5 p* (1.0099 against 1.6), D 3.4 angle plateau (rise to 6.5 pi, not 2.6 pi), the pctl control first two runs, the pring start with the wrong binary.
