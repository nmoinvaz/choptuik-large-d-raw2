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
