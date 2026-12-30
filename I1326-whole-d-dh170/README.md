# I1326-whole-d-dh170: the second echoing solution at D = 4, 5, 6 and 7 by the shooting solver

Machine: dh170-fedora (Linux, 8 threads)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

wholeD3.sh puts the five stored states nearest in D on one grid (M 64, eight nodes), extrapolates a start with `rtshoot predict` and solves at M 64 and 96. at/D<D>.log: the logs, whose
SOLVED lines are the rows of solver/rt/data/rt_values.csv. at/s2_D<D>_M<M>.rts: the solved states. log.txt, log4.txt and walk4: an earlier walk from D 4.13, which stopped at D 4.084 on its
bound for the top harmonics and was given up. The neighbors come from the walks of the second solution (D 3.73 to 5.93) and from states at D 6.78 to 7.5.
