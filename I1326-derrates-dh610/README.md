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
