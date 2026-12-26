# I1098-closedform-sprite: search for closed forms of the limits at D = infinity and of the echo-free numbers

- Machine: a Fly sprite (x86-64 Linux, 8 cores), mpmath 1.3.0, python-flint 0.9.0
- Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1098
- Code: solver/newmath/integer_relations.py; results in solver/newmath/integer_relations.csv; note notes/INTEGER_RELATIONS.md

run3 made the stored table and run4 repeats it to the last byte. run1 (ended early, 247 of 273 controls) and run2 are the runs before two
faults in the comparison of the two programs were fixed; both give the same result on the real numbers. calib*: the chance formula against
random numbers. check*: planted relations and the two controls that must fail.
