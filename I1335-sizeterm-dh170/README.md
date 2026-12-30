# I1335-sizeterm-dh170: output of the cubic-term (size term) computation for the l = 2 out-of-round mode

Machine: dh170-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/newmath/size_term.py` on branch `wip/i1335-sizeterm` of choptuik-large-d. Logs, tables and states of its runs go
here, one subfolder per round of runs.

r1: collocation convergence at J = 6 (N = 56 to 96), void for the table, kept as a log (an earlier build of the operator
call; the same rows are in r3). r2: `size_term.py check` and its four controls, with exit codes in `exits.log`. r3: rates of
cone_match and of the collocation (`rates.log`). `forecast.md`: written before any order-2 solve.
