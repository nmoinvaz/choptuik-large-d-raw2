# I1326-dseries-dh610: the coefficients of the echo period in 1/(D - 2), solutions 1 to 6

Machine: dh610 (s1A to s1D, s2A, s2B, s3A to s6A) and the Windows desktop (s2C, s3C, s4C)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- states/n1.txt to n9.txt: the solutions at D = infinity the runs start from, text states of the ladder solver
  ("M J a", omega, then Y_k and Z_k by harmonic).
- runs/sKX.json: the coefficients w_j of solution K, run X, with M, J and a, by
  `large_d_series.py run states/nK.txt sKX.json --M= --J= --a= --K= --prec=600`. runs/sKX.log: its printed lines.

| run | M | J | orders |
|---|---|---|---|
| s1C | 45 | 200 | 60 |
| s1D | 41 | 170 | 60 |
| s2C, s3C, s4C | 49 | 180 | 45 |
| s2B, s3A, s4A | 21 | 130 | 50 |
| s5A, s6A | 21 | 110 | 50 |

s1A, s1B and s2A are earlier runs at other truncations, which each JSON states. solver/inner_conv/large_d_period.py
turns the coefficients into the period at any D (notes/DERIVED_PERIOD.md).

Added later: `s2D`, `s3D`, `s4D`, second truncations with 45 harmonics and 160 powers (desktop-pc, Windows), and `s5C`, `s6C`, `s7C`, solutions 5 to 7 with 49 harmonics and 180 powers (dh610-fedora).

Added on 30 December: `s5D`, `s6D`, `s7D`, second truncations of solutions 5 to 7 with 45 harmonics and 160 powers (surface-laptop-4, Windows). Against `s5C` to `s7C` they agree to 1e-6 on 41, 31 and 24 orders.

Also `s7E` and `s7F`, solution 7 with 57 and 53 harmonics (205 and 190 powers, 700 bits, dh610): they agree to 1e-7 on all 43 orders. `s7D` was the weak one of the first pair.
