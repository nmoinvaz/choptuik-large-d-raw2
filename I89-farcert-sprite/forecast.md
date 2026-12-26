# Forecast (written 2026-12-26 18:25 UTC, before any certified run)

Small center c70_57_70_100 first (J 70, M 57, 117 harmonics in the state), then c90_73_90_100.
Fields are enclosed by a fixed-point contraction in a weighted l1 algebra (weight submultiplicative), arrays in 128-bit
fixed point (fmpz_poly Kronecker, as nk_fixed.py), grid maxima by acb_mat products. Times are guesses.

| step / constant | time (small / large center) | memory | expected result |
|---|---|---|---|
| K, J0 90 and 45, n <= N (balls, tail by integral), proof for n > N | 5 min | < 0.3 GB | sharp ~ 89.9 (J0 90), ~ 44.9 (J0 45); proved bound within 5 % of computed sup |
| fields E, c, Z, P of the center (contraction, box 151 x L 120..170) | 10 min / 25 min | 1 to 2 GB | remainder < 1e-9 in the weighted norm, else a larger box |
| T (grid maximum, acb_mat), 5 fields, j = 0 and J+1 share T | 5 min / 15 min | 1 GB | within 1 % of float64 T; mc ~ 1.24, mY ~ 8.1 at J0 70 |
| M_s, Lemma C far bound | seconds | tiny | 0.68 (J0 70, small center, float64 0.681) |
| near bound and D1 sigma scan, 6 to 8 strip weights | 10 to 30 min | 1 GB | sigma best 0.15 to 0.35 |
| D2 Schur sums, nu1 91 and 147 | 20 to 60 min, may not finish | 2 GB | sqrtCR 0.22 (nu1 91) |
| Z2 majorant, K Z2 at S -> 0 and 0.01 | seconds | tiny | ~ 7.5e3 and 3.0e4 (J0 90, float64 M 13 center; will differ here) |
| controls (7) | 2 min each | small | each exit 1 |

Risk: the contraction at a strip weight sigma > 0.3 may fail (nothing to certify there); the tails of the
fields in the harmonic may need L > 170 (then the stated bound is the one at the largest L that closed).

## Score (written 2026-12-26 19:25 UTC, from the logs in ~/outfarcert)

| step / constant | forecast | actual |
|---|---|---|
| K, J0 90 / 70 / 45 | 5 min, < 0.3 GB; sharp ~ 89.9 / ~ 44.9, proved within 5 % | 10 s each, < 0.3 GB; sup 89.96 / 70.05 / 45.17, proved 92.19 / 71.78 / 46.27 (+2.5 %, +2.5 %, +2.4 %). Hit on the number, 30 times faster. |
| fields (contraction) | 10 min / 25 min, 1 to 2 GB, remainder < 1e-9 | 7.4 min (J 70, N 151, L 130) / 13.4 min (J 90, N 200, L 160), about 0.5 GB; remainders 1.7e-12 / 1.2e-15 (better than forecast); q 0.715 at weight (1.02, 0.2) |
| T, M_s (6 arrays x 5 strips) | 5 to 15 min, 1 GB | about 1 min per center in float64 matrix products (Ng 4096), < 1 GB |
| Lemma C, D1 sigma scan | 10 to 30 min | seconds (formulas in arb); the scan stops at sigma 0.19, not at the 0.3 to 0.5 I had hoped (forecast of the best sigma 0.15 to 0.35: wrong, the contraction constant caps it) |
| D2 (nu1 91 and 147) | 20 to 60 min, may not finish | 28 min per nu1 at J 70, 38 to 40 min at J 90 (one process per nu1), run twice (the second run, on the final code, gave the same decimals); sqrt(CR) 0.162 (J 70), 0.217 (J 90) |
| Z2 | seconds | seconds; K Z2 6.4e3 / 2.6e4 (J0 70) against my forecast 7.5e3 / 3.0e4 |
| controls | 2 min each | `check` (unmutated) 5 s; the mutated runs were declined by the permission check |
