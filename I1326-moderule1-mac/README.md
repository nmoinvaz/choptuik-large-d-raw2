# I1326-moderule1-mac: rates of a test field on solution 1 at D = infinity as the echo of the metric is put back

https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`family_1.csv` and its log `f1.log` are made by

    python3 solver/newmath/mode_rule.py family state_1.txt --solution=1 --J=60 --M=13 --s=0,0.05,...,1 --floor=-1.5 --tol=0.02 --out=family_1.csv

`state_1.txt` is the stored ladder state of solution 1. The files of solutions 2 to 6 are in `I1326-moderule-win2/family`.
The pair near 1.66 +- 0.07i at s = 0 meets the real axis and ends on 2 and 1 at s = 1.
