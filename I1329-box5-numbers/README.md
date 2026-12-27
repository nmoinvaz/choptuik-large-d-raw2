# I1329-box5-numbers: the stored numbers of the fifth box for the Lean certificate

Machine: a Fly sprite (x86-64 Linux, AMD EPYC)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1329

- `full_main.log`, `keep5/`, `nodes5.npz`: `nk_box_numbers.py` for box 5 from the box's stored samples (61 nodes, four processes, 55 min) and the kept rows.
- `mutate_rho.log`, `mutate_te.log`: its two controls (exit 1). `extra45*.log`, `check45*.log`: the distance of the centers of boxes 4 and 5 and the check of the numbers, with controls.
- `lake_build*.log`, `Axioms_*.out`, `MustFail_*.out`: the Lean build of the changed files, the axioms and the statements that must fail.
- `gen_box_numbers_*.log`, `checks_lean*.log`, `mutations_lean*.log`, `covstatic_*.txt`, `check_leancurv.out`: the checks of the generated files. `check_leancurv.py` fails before and after this work, in `prog_curv` only.

The samples of box 5 are in `I361-box5-win2` of this repository.
