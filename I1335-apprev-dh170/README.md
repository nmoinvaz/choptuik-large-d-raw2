# I1335-apprev-dh170: independent check of the appendix "Test fields at infinite dimension" (sympy script, logs, review)

Machine: dh170-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Reviewed: `paper/math/main.tex` at 9df0c88b9 (branch `merge/mathpaper`), worktree `wip/i1335-apprev`.

- `apprev_check.py`: parts A to F, independent of `mode_shift_check.py`, `mode_tensor.py` and `mode_vector.py`. Part E reads
  `solver/inner_conv/data/mode_tensor.csv` and `mode_vector.csv` from the worktree.
- `r1/`: logs and exit codes, 2027-01-01 07:37 to 07:38 UTC.
- `REPORT.md`: findings and verdict.

Commands (from this folder, venv `venv-1326s5`, python-flint not needed, sympy 1.14.0, mpmath 1.3.0, numpy 2.5.4):

    OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 nice -n 10 python apprev_check.py all
    python apprev_check.py all --mutate=half     # also sign, coef, rate, nu, plus: each exits 1
