# I1326-flipcheck-mac: separate checks of the exact solution behind the reversal, and the scripts that found its formula

Machine: Mac laptop (M5). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`exact_check.py` checks the reversal by the conformal formula of the Ricci tensor at any n, `family_check.py` the family from the full metric at n = 2 and 3. They share no
code with `solver/newmath/reversal.py`. `flip_formula.py` and `turns_step.py` are the first comparison with the states.
