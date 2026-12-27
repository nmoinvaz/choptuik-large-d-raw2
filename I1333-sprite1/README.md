# I1333-sprite1: logs and tables of the branch test and the equation check for winding modes

Machine: a cloud machine (x86-64 Linux, 8 cores, python-flint 0.9.0, FLINT 3.6.0), 2026-12-27, branch `wip/i1333-winding` of choptuik-large-d.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1333

- `pairs/`: logs and CSV parts of `solver/newmath/no_echo_pairs.py` (p_*: first pass at K = 80; h_*: larger K at D 5, 4.5 and 4; r_*: reruns; the table in the repository is made from `final/`).
- `final/`: the runs of the final script with `--K=auto --target=-4`, one process for each of four lists of D; `f_*.csv` are the parts that `--merge` joins into `solver/newmath/no_echo_pairs.csv`.
- `edge_*.log`, `exponent_12_1.log`: `no_echo_pairs.py --edge` and `--exponent`; `mut_shift_12.log`: the control `--mutate=shift` (exit 1).
- `colloc_6_1.*`, `colloc_pairs.*`: `no_echo_colloc.py` at D 6, r_1, and its eigenvalues with Re > -3.2 (the script `colloc_pairs.py` is a scratch caller of `no_echo_colloc.modes`).
- `scratch/`: the exploration scripts and logs written while the resolution limit was being worked out (not in the repository).
- `forecast.md`: forecasts written before the runs, and their scoring.
- `winding_equations/`: `run.log` (exit 0) and `mutate_{kappa,wave,compat,tau,eta}.log` (exit 1 each) of `solver/newmath/winding_equations.py`.
- `bracket_test.log`, `bracket_nocross.log`: the `--bracket` mode on the pair of r_1 from D 12 to 16, level -2.6 (exit 0) and level 0 (exit 1); `mut_shift_12.log`, `mut_shift_12_final.log`: `--mutate=shift`, first and final script (exit 1).
- `summary.md`, `follow.txt`: `--summary` and `--follow` of the final table.
- `scratch/prec_check.*`: the pair of r_1 at D 12 at 400 and 900 bits: equal to all printed digits.
