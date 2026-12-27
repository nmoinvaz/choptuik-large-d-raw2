First Newton step from the series seed (uend 1.3, M 41).

| case | residual Y | residual Z | residual cone | step max | step norm | full Newton |
|---|---|---|---|---|---|---|
| s4_D12_N48 | 5.6e-09 | 2.8e-07 | 7.0e-06 | 9.28e-04 | 3.93e-03 | period 3.8813212999, +5.3e-05 off |
| s4_D12_N64 | 5.8e-09 | 2.8e-07 | 7.0e-06 | 1.15e-04 | 9.93e-04 | period 3.8811168070, -6.9e-09 off |
| s5_D10_N64 | 6.6e-07 | 1.3e-05 | 6.0e-06 | 1.86e+00 | 1.10e+01 | fails: step 5.5 after 8, +16% off |
| s6_D12_N64 | 4.7e-07 | 8.7e-06 | 7.4e-06 | 6.88e+00 | 4.39e+01 | not run |
| s6_D11_N64 | 1.2e-06 | 2.5e-05 | 6.7e-06 | 1.60e+00 | 1.03e+01 | not run |

Where the first step sits: share of its squared norm.

| case | U<=0.5 | 0.5<U<0.95 | |U-1|<=0.05 | U>1.05 | m=1 | m=3..9 | m=11..21 | m>=23 |
|---|---|---|---|---|---|---|---|---|
| s4_D12_N48 | 0.9906 | 0.0053 | 0.0004 | 0.0031 | 0.7001 | 0.2977 | 0.0017 | 0.0000 |
| s4_D12_N64 | 0.8824 | 0.0682 | 0.0126 | 0.0353 | 0.5619 | 0.4350 | 0.0017 | 0.0000 |
| s5_D10_N64 | 0.9937 | 0.0036 | 0.0005 | 0.0017 | 0.6141 | 0.3505 | 0.0347 | 0.0002 |
| s6_D12_N64 | 0.9851 | 0.0086 | 0.0011 | 0.0045 | 0.6562 | 0.3094 | 0.0337 | 0.0001 |
| s6_D11_N64 | 0.9910 | 0.0052 | 0.0007 | 0.0025 | 0.6101 | 0.3477 | 0.0413 | 0.0003 |

Step norm over state norm, by region.

| case | U<=0.5 | 0.5<U<0.95 | |U-1|<=0.05 | U>1.05 |
|---|---|---|---|---|
| s4_D12_N64_svd | 1.1e-05 | 2.7e-05 | 2.7e-05 | 2.7e-05 |
| s6_D12_N64_svd | 5.7e-01 | 6.8e-01 | 6.5e-01 | 6.3e-01 |

Smallest singular values of R J at the start (R the row scaling of the solver's factors).

| case | largest | s1 | s2 | s3 | s4 | s5 | check miss |
|---|---|---|---|---|---|---|---|
| s4_D12_N64_svd | 7.33 | 3.6e-23 | 8.3e-23 | 6.4e-20 | 8.1e-20 | 3.7e-17 | 1e-08 |
| s6_D12_N64_svd | 6.93 | 1.7e-28 | 1.3e-24 | 5.6e-24 | 6.6e-24 | 5.6e-20 | 6e-04 |

The scaled residual along the smallest left vector, and what it makes of the step.

| case | scaled residual norm | component along u1 | component / s1 | step along v1 | step norm | share of step in five smallest |
|---|---|---|---|---|---|---|
| s4_D12_N64_svd | 1.4e-05 | 2.6e-27 | 7.09e-05 | 7.09e-05 | 9.93e-04 | 0.902 |
| s6_D12_N64_svd | 8.4e-06 | 7.7e-27 | 4.39e+01 | 4.39e+01 | 4.39e+01 | 1.000 |

Five damped steps of 0.1.

| case | start period | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|---|
| s6_D12_N64 period | 4.8392 | 5.1697 | 5.2961 | 5.2211 | 5.3205 | 5.2789 |
| s6_D12_N64 step max |  | 6.88 | 7.10 | 1.30 | 4.44 | 1.37 |
| s6_D12_N64 residual before the step |  | 8.7e-06 | 9.6e-02 | 5.8e-01 | 5.5e-01 | 4.6e-01 |
| s6_D11_N64 period | 5.3168 | 5.2295 | 5.1475 | 5.0705 | 4.9984 | 4.9382 |
| s6_D11_N64 step max |  | 1.60 | 1.59 | 1.55 | 1.49 | 1.27 |
| s6_D11_N64 residual before the step |  | 2.5e-05 | 4.7e-03 | 8.3e-03 | 1.1e-02 | 1.4e-02 |

Ratios of the singular values.

| ratio | 1 | 2 | 3 | 4 | 5 |
|---|---|---|---|---|---|
| solution 4 / solution 6 | 2.1e+05 | 6.5e+01 | 1.1e+04 | 1.2e+04 | 6.5e+02 |
| s2 / s1, solution 4 and solution 6 | 2.3e+00 | 7.4e+03 | | | |
