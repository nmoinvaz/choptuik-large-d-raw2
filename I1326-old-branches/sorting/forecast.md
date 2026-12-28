# Forecasts (written before each run longer than 10 minutes)

## delta_end.py real (2026-12-28 18:51 UTC)
Run: `delta_end.py real --out OUT` in a scratch copy with hp/data/delta_all.csv at the pinned blob 90aeee3b.
Forecast: 10 to 40 minutes on one process (two sets, 384-bit weighted fits for K 8..36). Result: the same
as raw I1205-dh370/real.json (set A and set B verdict D_s between -16.11 and -15.86, within 1e-6 of the stored numbers).

## nk_probe.py --only=stale (2026-12-28 18:56 UTC)
Run: `nk_probe.py --state=its1.pkl --csv=probe.csv --only=stale first21.npz 30 15 --its=1` against main's nk_cert.py,
START from `conv.py zero first 45 0.04 21`. Forecast: 3 to 10 minutes (the certificate at J 30, M 15), exit 1 with
"--only=stale exits 1 when the residual the run used for R is not that of its final center, as with --its=1".

## nk_cert.py first21.npz 56 29 --M2=95 --rho=39/1024 --Jc=90 --Mc=51 --goal=1e-14 --save=C.json (2026-12-28 18:58 UTC)
(first attempt at 18:58 died at ulimit -v 3.5 GB; second attempt (5.5 GB) also hit the cap at 19:09; third at ulimit -v 7 GB 19:10 UTC)
Forecast: 5 to 15 minutes at 3 threads, exit 0 (the certificate closes), Z about 0.58, Delta = 1.643893745 +- 7e-12
(the review's row "third" of nk_review_runs.csv: Z 0.5792, R 1.53e-12, r 7.29e-12).

## nk_probe.py --only=block (2026-12-28 19:12 UTC), then --mutate=half, swap, dropie
Run: `nk_probe.py --state=p39.pkl --csv=probe.csv --only=block C.json 56 29 --M2=95 --rho=39/1024 --Jc=90 --Mc=51 --goal=1e-14`
(the certificate run is repeated inside, 4 to 5 minutes at 3 threads, then the exact products on boxes with 4 processes).
Forecast: 15 to 45 minutes in all for the first run, exit 0 (every ratio |exact| / bound at most 1); the three mutations
reuse the state file and each take 5 to 20 minutes and exit 1.

## lake build DSS.HookDefect (2026-12-28 19:50 UTC)
Mathlib oleans are cold on disk (first build read at 100 KB/s; killed at 10 min). Forecast: 5 to 25 min once cached.
Result: build exit 0, Axioms1129 prints only propext, Classical.choice, Quot.sound for each of the seven theorems,
MustFail1129 exits 1 with three errors.

## Scores (2026-12-28, second agent)
- nk_cert.py C.json run: forecast 5 to 15 min, exit 0, Z about 0.58. Result: the run of the first agent saved C.json at 19:14
  (log killed by the restart at centre 6, 256 s); the block probe below repeats the certificate and closes. In range for time.
- nk_probe.py --only=block (C.json, J 56, M 29): forecast 15 to 45 min, exit 0. Result: 344 s, exit 0, ratio 0.9994746
  at j 56, mu 1 (the stored table's 0.9994746). Faster than forecast (-60% of the low end).
- mutations half, swap, dropie: forecast 5 to 20 min each, exit 1. Result: 130 s, 128 s, 113 s, each exit 1 (ratios 1.998949, 89773.5, 6556994).
  Faster than forecast.
- delta_end.py real (first agent): forecast "the same as raw I1205-dh370/real.json". Result: NOT the same. Set A has the level D_min 250
  usable (K 12) and set B the levels 74 and 150 usable, where the raw file has them unusable; D_s -15.81 (A), -15.85 (B)
  against -15.86 (A) and "not resolved" (B). The raw run read float(D); this one reads the exact decimal (F472, #1218). The
  forecast was wrong; reported in REPORT.md.

## nk_probe.py --only=fd (2026-12-28 20:35 UTC)
Run: `--state=/tmp/nk/p39.pkl --only=fd` on C.json 56 29 as for block, then `--mutate=dropie` and `--mutate=i2`.
Forecast: 2 to 6 min each (the state is stored; difference quotients only). Plain exit 0 with every quotient below its bar
(the table's difference quotients are 1e-18 to 1e-31); dropie and i2 exit 1.
fd result (20:38 UTC): plain exit 0 in 47 s, dropie exit 1 (3 derivatives fail), i2 exit 1 (2 second derivatives fail): faster
than forecast (-60% of the low end), as forecast in exit codes.
Next (20:40 UTC): --only=d2, --only=box, --only=box --mutate=smallbox. Forecast: 1 to 8 min each, exits 0, 0, 1.
d2 result (20:56 UTC): exit 0 after 1253 s, largest |X'F''[h,k]|/C = 2.463513e-05 at h (2,-1), k (2,1), the stored table's
number to 7 digits. Forecast 1 to 8 min: wrong, 2.6 times the high end (101 pairs of exact products on 4 processes, 2 busy).

## lake build DSS.HookDefect: score (21:20 UTC)
Forecast 5 to 25 min: wrong. After 90 min the build had read about 2 GB of 7 GB of Mathlib oleans (disk 1 to 3 MB/s, shared with the
nk reruns) and I stopped it. The three checks on the Lean files used narrower imports (REPORT.md).
