# Forecast (written before the first run longer than 10 minutes)

date -u 2026-12-27 15:10

1. l = 1 translation: lam = 1 to 1e-6 or better at D = 200, 1114, 10000 with J = 30, M = 13 (D = 1114 gave 1 + 2e-9 in a pilot).
2. l = 2 rightmost lam of the first solution: real, negative, small. At D = 1114 the pilot gave -0.0028693; lam (D - 2) between -3.1 and -3.3 at D = 1114, tending to -3.03 or a nearby value as D grows. Not growing at any D.
3. l = 3, 4, 6: rightmost lam near 2 - l (-1, -2, -4), slightly below at finite D. No growing mode.
4. Spurious eigenvalues at -2, -4, -6, ... with Hamiltonian constraint violations of order 1 (seen in the flat pilot); they are rejected by the constraint test.
5. Table: 40 cases at 3 sizes, about 20 to 40 minutes on 3 processes.
table restarted 16:34, one process, expected ~80 min (4 min per case)
NOTE: the wall clock jumped to 2026-12-28 00:20 at about 17:04 by the process ages (table started 16:33, age 30m25s); times after that are read from process ages

## Score
1. Right: lam - 1 = +9e-11, -8e-11, -9e-11 at D = 200, 1114, 10000 (J = 38, M = 15).
2. Right: lam (D - 2) = -3.19 at D = 1114, c2 = -3.0325 from the fit. Nothing grows.
3. Right: -1.0006, -2.0009, -4.0015 at D = 10000, below 2 - l.
4. Right: the false eigenvalues have constraint residuals 8e-2 to 1.
5. Wrong: one process at a time took about 50 minutes for the table (four at once killed the sprite at 16:15, about 40 minutes lost).
