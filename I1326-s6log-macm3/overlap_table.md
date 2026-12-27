Overlap with v1, the smallest right singular vector of R J (D 12, M 41, N 64, at the series seed).

| case | direction | overlap | angle, deg | control median | control max | least control angle |
|---|---|---|---|---|---|---|
| solution 6 | (a) d/dtheta | 0.2220 | 77.2 | 0.0349 | 0.1508 | 81.3 |
| solution 6 | (b) d/dD, D 11.5, 12.5 | 0.8849 | 27.8 | 0.2150 | 0.5697 | 55.3 |
| solution 6 | (b) d/dD, D 11, 13 | 0.8846 | 27.8 | 0.2151 | 0.5692 | 55.3 |
| solution 6 | (a) and (b) together | 0.9049 | 25.2 | 0.2207 | 0.5714 | 55.2 |
| solution 6 | (c) irregular, within 0.05 | 0.0239 | 88.6 | 0.1077 | 0.2437 | 75.9 |
| solution 6 | (c) irregular, outside 0.05 | 0.9660 | 15.0 | 0.5146 | 0.8038 | 36.5 |
| solution 4 | (a) d/dtheta | 0.2423 | 76.0 | 0.0394 | 0.1894 | 79.1 |
| solution 4 | (b) d/dD, D 11, 12, 12.5 | 0.6517 | 49.3 | 0.2497 | 0.6569 | 48.9 |
| solution 4 | (b) d/dD, D 11, 13 | 0.6521 | 49.3 | 0.2499 | 0.6566 | 49.0 |
| solution 4 | (a) and (b) together | 0.6937 | 46.1 | 0.2568 | 0.6586 | 48.8 |
| solution 4 | (c) irregular, within 0.05 | 0.0301 | 88.3 | 0.1486 | 0.3526 | 69.4 |
| solution 4 | (c) irregular, outside 0.05 | 0.9735 | 13.2 | 0.5062 | 0.8305 | 33.9 |

The time shift t, phase row left out: its image, and its mismatch with the shift of the residual.

| case | max gam | R J t over t | same, random field | mismatch over R J t | check | y cos(theta) at the center over max of y |
|---|---|---|---|---|---|---|
| solution 6 | 7.3e-02 | 4.4e-08 | 2.5e-01 | 4.4e-03 | ok | 1.00 |
| solution 4 | 5.0e-02 | 2.4e-08 | 2.0e-01 | 1.9e-04 | ok | 1.00 |

The other way round: the share of the direction's length inside the span of the five smallest vectors.

| case | direction | length inside |
|---|---|---|
| solution 6 | random field, median and max | 0.3317, 0.6490 |
| solution 6 | the state x | 0.8686 |
| solution 6 | d/dtheta | 0.9759 |
| solution 6 | d/dD, D 11.5, 12.5 | 0.9799 |
| solution 6 | largest change of the state between the D states, over its norm | 0.13 |
| solution 4 | random field, median and max | 0.3725, 0.7663 |
| solution 4 | the state x | 0.8758 |
| solution 4 | d/dtheta | 0.9539 |
| solution 4 | d/dD, D 11, 12, 12.5 | 0.9714 |
| solution 4 | largest change of the state between the D states, over its norm | 0.12 |

The span of (c), outside 0.05, on other fields: whether that overlap singles v1 out.

| case | field | overlap |
|---|---|---|
| solution 6 | v1 | 0.9660 |
| solution 6 | the state x | 0.9767 |
| solution 6 | d/dtheta | 0.9776 |
| solution 6 | d/dD, D 11.5, 12.5 | 0.9359 |
| solution 4 | v1 | 0.9735 |
| solution 4 | the state x | 0.9627 |
| solution 4 | d/dtheta | 0.9679 |
| solution 4 | d/dD, D 11, 12, 12.5 | 0.8866 |

checks: pass
