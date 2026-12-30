# I1326-derrates-dh610: growth rates as series in 1/(D - 2), from infinite D, and their resummation

Machine: dh610-fedora (Linux x86-64, python-flint 0.9.0, numpy 2.5.4, scipy 1.18.1, mpmath 1.3.0).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: `solver/inner_conv/large_d_rates.py` of branch `wip/i1326-derrates` of choptuik-large-d. Inputs: the D = infinity states n1.txt .. n9.txt of
`I1326-dseries-dh610/states/` of this repository.

- `forecast.md`: what was expected, written before the runs it concerns.
- `r1/`, `r2/`, ...: one folder per round of runs (a folder of an earlier round that is marked void in its own README is not used).

Runs (`large_d_rates.py run STATE OUT.json --targets=... --M --J --a --K --prec`, one JSON and one log each; JSON `lam` holds each target's coefficients l_j as [re, im] strings):

- `r4/rB`: solution 1 front, M 21, J 100, a 0.1, 700 bits, 101 orders.
- `r5/rA`: solution 1, M 25, J 120, a 0.12, 700 bits; targets lambda_0 = 2 (front), 1 and 0 (the two exact modes), 101 orders.
- `r8/s2A`, `r8/s2B`: solution 2's pair (lambda_0 = 2.2070 + 1.1874i), M 17 / J 100 and M 21 / J 130, 500 bits, 51 orders; `r8/s2Bf`: its front (lambda_0 = 2), M 21, J 130.
- `r9/s3B`, `r9/s4B`: pairs of solutions 3 and 4, M 21, J 130, 500 bits, 51 orders.
- Round r1 (an early test with a cancellation bug) is void and not stored.
- `r11/s3f`, `r11/s4f`: fronts of solutions 3 and 4, M 21, J 130, 51 orders. `r11/s5pf`, `s6pf`, `s7pf`, `s8pf`, `s9pf`: pair and front together, M 21, 500 bits, 51 orders. The front's lambda_0 is exactly 2, so its error at order 0 gauges the harmonic truncation: 3.7e-6 (solution 5), 1.5e-5 (6), 1.8e-5 (7), 5e-5 (8), 1e-4 (9). These runs are too coarse for solutions 5 to 9 and are kept as the record of that; their series lose their steady ratio of successive coefficients from order about 45 (5), 20 (6), 15 (7) and 10 (8, 9).
- `r12/s5qf` (solution 5, M 25, J 130, a 0.0241885), `s6qf` (6, M 31, J 110, a 0.0209854), `s7qf` (7, M 31, J 110, a 0.0185729), `s4qpf` (4, M 31, J 130, a 0.0286764): pair and front together, 500 bits, 51 orders. Front error at order 0: 1.5e-8 (5), 3.6e-9 (6), 1.2e-8 (7), 2e-13 (4). `s8qpf` (8, M 25, J 100, a 0.0166838) and `s9qpf` (9, M 25, J 100, a 0.0151603): the states of solutions 8 and 9 exist at M 25 only; their front errors are 5e-6 and 1.5e-5, too coarse for a meeting. Solution 4's meeting is 32.2622 at M 31 and 32.2611 at M 21 (solved 32.2759): the truncation moves it by 0.001 of the 0.014 miss.
- `scan/`: logs of the number-of-terms scans (`terms*.log`, `w*.log`, `x*.log`), the meetings (`meet*.log`, `xmeet*.log`), the gamma tests (`gtest*.log`) and the checks (`check*.log`).

`direct/`: solutions 2 and 3 solved next to the derived meetings (D 19.226, 19.232 and 25.702): the states (`ladder`, double-double, M 33, J 200) and their growth rates (`mode_finite.py spectrum`, json and log). `large_d_rates.py direct` reads the json files.
