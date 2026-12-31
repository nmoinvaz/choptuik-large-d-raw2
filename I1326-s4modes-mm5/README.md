# I1326-s4modes-mm5: the growing modes of solution 4 at D 4

Machine: a Mac mini (Apple M5 Pro). Issues: https://github.com/nmoinvaz/choptuik-large-d/issues/1326 and
https://github.com/nmoinvaz/choptuik-large-d/issues/1331. Notes: notes/SECOND_SOLUTION.md section 7.

- `forecast.md`: what was expected, written before the first determinant.
- `s4_M64.rts`, `s4_M96.rts`: the solved state on 128 points (folder I1326-low4-mm5) cut to 64 and 96 points.
- `scan.sh`, `scan64_{a,b,c}.log`: the sign of det M at the real rates 0.25 to 4.55 in steps of 0.05. `scan64_f.log`:
  0.605 to 0.645 in steps of 0.005.
- `start.py`, `v_{a,b,c}.bin`: starting rates between the changes of sign and random vectors. `refine.sh`,
  `r_{a,b,c}.bin`, `refine_{a,b,c}.log`: five Newton steps from each.
- Vector 0 of `a` started at rate 0.6255 and went over to the second zero. `start0.py`, `first.sh`, `v_f*.bin`,
  `r_f*.bin`, `refine_f*.log`: three other random vectors from the same rate, eight steps. None reached the first zero.
- `pin.sh`, `pin.py`, `scan64_g*.log`, `pin.log`, `v_g*.bin`, `r_g*.bin`, `refine_g*.log`: the first zero from nine
  determinants at 0.6302 to 0.6310, then Newton from two random vectors at that rate. `pin.py LOG OUT --plant` must give
  a planted zero back.
- `start96.py`, `fine96.sh`, `v_{p,q}96.bin`, `r_{p,q}96.bin`, `refine_{p,q}96.log`: two of the zeros on 96 points.
- `kinds_*.txt`: `rt_shoot_modes.py kinds`, the linearized constraint and the angle to the gauge vectors.
- `pick.py`, `a2.bin`, `a2.log`: vectors 1 and 2 of `r_a.bin`, without vector 0, which had not settled.
- `first96.py`, `first96.sh`, `v_g96.bin`, `r_g96.bin`, `refine_g96.log`: the first zero on 96 points.
