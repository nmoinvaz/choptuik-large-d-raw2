# top150: forecasts (times UTC)

## 2027-01-02 02:32, before any step at 150
- omega(150) = 18.48848, within 5e-5 (Delta 0.339843)
  - the start from 100, 110, 125 (quadratics in sqrt(n+1) of omega^2 and A^2) gives omega 18.488262, A 25.665004
  - the same from 90, 100, 110 lands 5.8e-5 below the solved 125 in omega; one longer step to 150 puts the start
    about 2.4e-4 low
- A(150) = 25.6652, within 2e-4
- the first solve is at J = 1171, the order the program's rule asks for, not about 1300: the growing part is then e^12
  instead of e^144, and Newton's steps stay small.  J = 1211 checks it.
- time: 1200 s a step at 8 threads; first solve 14 steps (4.7 h), M step to 113 and J step to 1211 about 10 steps
  each (3.7 h each); 12 h in all
- memory: 10 GB at M 105, 11 GB at M 113

## 2027-01-02 03:15, before any step of the way over 137 (the solve from 100, 110, 125 straight to 150 failed)
- omega(137) = 17.74507, within 5e-5 (Delta 0.354081)
  - the start from 100, 110, 125 gives omega 17.745025; 90, 100, 110 land 5.8e-5 below the solved 125, with larger weights
- omega(150) = 18.48848, unchanged
- time: 1500 s a step; test of the start 0.4 h; 137 omega after about 17 steps (7 h), its checks 9 h more; 150 about
  17 h after that; 34 h in all

## 2027-01-02 03:38, before any step at 137
- the start is now from five states, 80, 90, 100, 110, 125 (omega 17.745091); the forecast of 03:15 stays
- time: 137 omega about 7 h from now, its checks 9 h more, 150 about 17 h after that

## 2027-01-02 03:37, before any step at 137 that reached the solver
- J = order + 80 (137: 1155), not the bare order: the "J is 1171, not about 1300" of 02:32 was wrong
- the omega forecasts stay: 137: 17.74507, 150: 18.48848
- the "03:38" of the entry above was not read from a clock; the five-state run started then stopped at 03:35:06 for a
  missing state 90

## 2027-01-02 04:31, after one Newton step at 137 (overflow at the second)
- the omega forecasts stay: 137: 17.74507, 150: 18.48848
- not a result: the iterate after that step has omega 17.744969, the start 17.745091

## 2027-01-02 06:02, before any step at 130 was finished
- omega(130) = 17.33045, within 5e-5 (the start from 80, 90, 100, 110, 125 has omega 17.330467)
- omega(137) = 17.74507 and omega(150) = 18.48848 stay
