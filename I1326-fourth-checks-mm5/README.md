# I1326-fourth-checks-mm5: solution 4 at D 4 and 5 checked a second time

Machine: mm5 (Mac mini M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `plain.log`, `mu.log`: solver/rt/review/rt_indep.py on the D 4 state of 128 points (s4walk/fine128b/4.rts of I1326-low4-mm5), as it is and with mu
  off by 1e-6. `other.log`: the same program on the state with other matching points (s4walk/nodes128/4.rts).
- `cones.txt`, `cone_*.log`: that program's step from the light cone to the last matching point, at five states.
- `s4/`: D 5 solved on 128 points with noise levels to 1e-24; hp/data/points_rt_fourth.csv is made from I1326-low4-mm5 and this
  folder. `five.log` is a first solve that stops at 1e-19.
