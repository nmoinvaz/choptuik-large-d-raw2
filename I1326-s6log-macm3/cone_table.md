| solution | D | M | N | Re p | E_N, harmonic 1 | E_N, top harmonic | log10 N^p | result |
|---|---|---|---|---|---|---|---|---|
| 4 | 12 | 57 | 84 | 12.33 | 6e-15 | 3e-01 | 23.7 | works |
| 4 | 8 | 65 | 124 | 9.51 | 2e-13 | 4e-01 | 19.9 | works |
| 4 | 7.5 | 73 | 148 | 9.12 | 1e-13 | 4e-01 | 19.8 | works |
| 5 | 10 | 57 | 112 | 13.01 | 2e-16 | 2e-01 | 26.7 | works |
| 6 | 11 | 65 | 88 | 15.75 | 5e-17 | 3e-01 | 30.6 | fails |
| 6 | 20 | 57 | 112 | 21.53 | 3e-25 | 3e-02 | 44.1 | fails |
| 6 | 31 | 49 | 112 | 27.93 | 2e-31 | 6e-03 | 57.2 | fails |
| 6 | 20 | 29 | 36 | 21.53 | 4e-13 | - | 33.5 | fails: converged to 3.830, table 3.082 |
| 6 | 20 | 29 | 40 | 21.53 | 3e-14 | - | 34.5 | fails: converged to 3.390, table 3.082 |
| 6 | 20 | 29 | 44 | 21.53 | 2e-15 | - | 35.4 | fails: converged to 3.022, table 3.082 |
| 6 | 12 | 41 | 48 | 16.44 | 8e-13 | - | 27.6 | fails: converged to 4.364, table 4.839 |
| 6 | 12 | 41 | 56 | 16.44 | 4e-14 | - | 28.7 | fails: converged to 4.288, table 4.839 |
| 6 | 12 | 41 | 64 | 16.44 | 3e-15 | - | 29.7 | fails: not converged |
| 6 | 12 | 41 | 88 | 16.44 | 1e-17 | - | 32.0 | fails: not converged |
| 6 | 11 | 41 | 48 | 15.75 | 3e-12 | - | 26.5 | fails: not converged |
| 6 | 11 | 41 | 56 | 15.75 | 2e-13 | - | 27.5 | fails: not converged |
| 6 | 11 | 41 | 64 | 15.75 | 1e-14 | - | 28.4 | fails: converged to 4.192, table 5.317 |
| 6 | 11 | 41 | 88 | 15.75 | 5e-17 | - | 30.6 | fails: converged to 4.192, table 5.317 |

E_N below a threshold fails: largest working 15.7, smallest failing 11.6 in log10: does NOT separate

N^p above a threshold fails: largest working 26.7, smallest failing 26.5 in log10: does NOT separate
