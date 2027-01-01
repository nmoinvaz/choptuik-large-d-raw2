# chicert forecast, written 2027-01-01 19:41 UTC, before any run

What is run: cone_defect.py verify with the new --ichi OUT.npz on data/exist2_orbit.json, in five parts as the profile run
(a 0-73 split in two, b 73-104, c+d 104-129, e 129-140), at most 5 processes.

1. Certified ichi profile over the float orbit's (cone_majorant, sampled sup, the file l_cert used times 1): between 1.000 and
   1.05 at every part and shell, largest about 1.03 (chi and beta came out 1.039 and 1.029 in `l_cert.py inputs`).
   Certified / (1.1 x float) between 0.91 and 1.0, so the certified profile lies below what l_cert assumed.
2. L with the certified profile, per 80, 280 groups: largest L about 1.0% below 7.970e3 (7.89e3, group 261); product
   4 S^2 K2 eps about 0.495 (between 0.490 and 0.4999). Sensitivity: ics 1.0 vs 1.1 was -1.5 to -1.7% of L.
3. Every group closes at rho 1e-7. At rho 3.162e-6 the same 47 groups fail with the new profile (0-17, 251-279).
   The condition that fails there: r2 < 2 rec in the second run (the tube is too wide for the certified coefficients), not the
   2 rec(chi) |1/chi| < 1/2 condition. I will read which key and step from the logs.
4. Time: verify runs 2567 s (a), 847 (b), 671 (c), 826 (d), 830 (e) serial; with the split on 5 processes about 25 to 30 min
   wall if the machine has the cores (load is shared with other sessions).

# Addendum, written 2027-01-01 23:12 UTC, before the run of rho 3e-7 at 80 steps (finishes about 23:30)

From the 10-step scan over rho (product 0.5748 at 1e-7, 0.5418 at 3e-7): at 80 steps and rho 3e-7 the largest L is
about 3% above 7.944e3 (8.2e3, group 261) and the product about 0.470 (0.46 to 0.48), since the ratio of the products
at 10 steps is 0.943.
