# #1274 countlow forecast (written 2026-12-30 16:23 UTC, before step 2 and step 3 runs)

A growing mode = a zero of det M with Re rate > 0 whose constraint falls with M and that is no gauge vector (kind physical).
Rates sigma are per unit of RT's t. Time is for one process, one thread, nice 10, at the load of this machine.

Result forecasts (written before any step 2 or 3 box):

F1  Solution 1 has exactly one growing mode (real) at every D from 3.8 to the lowest solved state: 85%.
    Alternatives: a second real or a complex pair appears somewhere below D 3.1 (10%); none at some D (5%).
    Reason: counted at D 4 and D 3.003, rate and its constraint smooth in between (F1008).
F2  Solution 1, strip below sigma 0.05: only the gauge zeros 0 and mu (mu is above 0.05 for D above 3.0003, so it is in
    the main box there); nothing growing: 90%.
F3  Solution 1, Im sigma = 1/2 edge (half the echo's frequency, the other parity): no growing zero, only the
    poles and constraint-breaking zeros: 85%.
F4  Solution 2 has 3 growing modes at D 4, 3.73, 3.5, 3.33 and the two lower D: 65%. A pair of real rates meets and goes
    complex at some D in 3.0 to 3.33: 20%. A fourth or fifth appears: 10%. Fewer: 5%.
F5  Solution 3 has 5 growing modes at D 6, 5, 4, 3.5 and the lower one: 50%. Merger of two real rates into a complex pair
    below D 4: 25%. More than 5: 15%. Fewer: 10%.
F6  Closing: every box of a count closes at the higher of its two M with the poles of rt_shoot_poles.py: 70% (the low M
    box at D below 3.1 will show false zeros: 80%).
F7  Largest growing rate of solution 1 stays below 1.7 down to D 3.0003; solution 2's largest below 2.1; solution 3's
    largest below 3.2 (all in sigma).

Timing forecasts (written 2026-12-30 17:50 UTC, after the D 4 pilot; one thread, quick build, load 25 on 20 cores):
T1  Pilot measured: solution 1, D 4, M 16: box 1.1..2.5 42 values 2711 s (65 s per value), box 0.05..1.1 77 values 4302 s
    (56 s per value); both counts match the stored ones (0 and 2).
T2  A value costs about (M/16)^3 times that: M 24 at 190 s, M 32 at 450 s, M 48 at 1500 s, per value on one thread.
    A box of 100 values: M 24 5 h, M 32 12 h. So M 32 boxes are out of reach for more than one or two cases in the cap.
T3  The release build (fat LTO) is no more than 30% faster than the quick one: 60%.

Scores (2026-12-30 20:36 UTC):
T2  D 3.5, M 24, solution 1, box 1.1..2.5: 42 values in 11233 s = 267 s per value, against a forecast of 190 s: 40% more.
    The cost per value goes as (M/16)^3.5 here, not ^3. So an M 24 box of 100 values is 7.4 h, an M 32 value about 650 s.
    The load was 4 other jobs of this session on a machine at load 25.
T3  Release build 6.4% faster: forecast held.

Forecasts written 2026-12-30 20:36 UTC, before the solution 2 and 3 runs:
T4  Solution 2, D 3.73, M 32 (state constraint 6.6e-4): each of the rates 0.655, 1.036 comes out of `--rates` in 5 to 8
    values of about 650 s, so 55 to 90 min each: 60%.
T5  Both rates move by less than 15% from their D 4.13125 values (0.6553, 1.0359): 75%.
T6  The solution 1 box 0.05..1.1 at D 3.5, M 24 ends at 77 values x 267 s = 5.7 h from 17:50, about 23:30 UTC: 60% within 1 h.
T7  The D 3.8 Beyn run (32 points, 12 columns, M 24) ends by 21:30 UTC: 50%.
T8  Solution 2, D 3.73, M 32, Beyn ellipse about 1.1 (a 1.0, b 0.12, 32 points, 12 columns) takes 3.6 h (400 s per point, from
    150 s per point at M 24): 55% within 1 h of that. Written 21:33 UTC.
T9  The ellipse holds 3 real growing rates and the gauge pair; 12 columns are enough there: 55%.
T10 Solution 3, D 6, M 32, Beyn ellipse about 1.0 (a 0.92, b 0.12, 32 points, 12 columns), written 21:45 UTC: 3.6 h like T8;
    the zeros inside are the gauge mu, 5 growing real ones (sigma 0.38 .. 1.65 from F1176's lambda), and no complex growing pair: 50%.
T11 Solution 1, D 3.8, M 24, box 0.05..2.5 + (0.3..0.7)i, the other parity (frequency 1/2 of the echo), written 21:50 UTC:
    about 60 values of 150 s = 2.5 h, so it ends about 00:20 UTC; it counts 0 growing zeros less the poles on Im 1/2 (F3, 85%).

Scores and forecasts at 23:30 UTC:
F6/F1  D 3.5, M 24, solution 1, box 0.05..1.1: 3 zeros less poles (101 values, 20403 s = 202 s per value, ratio 2.0e-6), where D 4 at M 16
    gave 2. The third zero is at Im 1/2 (the box's sum has Im 0.516). Forecast F1 (one growing mode) is untested until its kind is known.
T6  The box ended 23:27 UTC, 101 values rather than 77, against a forecast of 23:30 within 1 h: held, by luck (fewer s per value, more values).
T11a A Beyn ellipse about 0.31 + 0.5i (a = b = 0.2, 24 points, 6 columns) at D 3.5, M 24 finds that third zero; it takes 24 x 200 s = 1.3 h
    (ends 00:50 UTC) and it is a constraint-violating zero (like solution 2's 0.3039 + 0.5i): 70%.

Scores at 01:08 UTC:
T8  Solution 2, D 3.73, M 32 Beyn: 3 h 02 min, against a forecast of 3.6 h: faster by 16%.
T9  Zeros found (by products M v, |M v| / |M' v| 5e-8 at most 3e-7): the gauge mu 0.220801, and real 0.740360, 1.175180,
    1.952402: three growing, real. The singular values did not fall cleanly (11 kept of 12), so the list is not shown complete.
T5  The rates moved from D 4.13125 (0.6553, 1.0359, 1.6845) to 0.7404, 1.1752, 1.9524: +13%, +13%, +16%: not below 15% for the third.
    Forecast T5 failed on the third rate (16%).
T12 refine of those 4 vectors at M 32 (written 01:08): about 25 min per vector, 100 min in all: 50%.

Written 01:45 UTC:
Scores T11  D 3.8 box 0.3..0.7 Im: ended 01:44 (forecast 00:20; 68 values at 205 s, 3.9 h not 2.5 h): 84 min late. Winding 0 with 1 pole
    (0.0782 + i/2) means one zero, at about 0.1273 + 0.4920i (sum 0.0491 - 0.0080i plus the pole): not "no zero". F3 is untested until its kind is known.
T11a held in kind: the D 3.5 zero 0.250452 + 0.514883i has constraint 1.1: it violates it (forecast 70%); the ellipse took 1 h 40, 30 min over.
T13 D 3.5 M 24 real rates by --rates (25 min): 0.1702842 (the gauge mu) and 0.8448797 (lambda 3.1019); the box counted 3: gauge, growing, one violating.
T14 Beyn at D 3.5 about 0.5 (a 0.45, b 0.12, 24 points, 8 columns), about 80 min; and at D 3.8 about 0.1273 + 0.492i (a = b = 0.03, 16 points,
    4 columns), about 45 min: both give vectors whose kinds are gauge, physical, violating: 70%.

Scores at 02:41 UTC:
T14a D 3.8 Beyn about 0.1273 + 0.492i: 55 min against about 45 (+22%); one zero 0.127023 + 0.489141i (shift to the sample 9e-9), 1 of 4 kept sv.
T12 refine of the 4 D 3.73 solution 2 vectors: 59 min, against 100 (-41%). Rates 0.2208011 (gauge), 0.7403598, 1.1751796, 1.9524021 (physical).
    Echo of the state: Delta against RT M 96 within 1.1e-8.

Scores at 03:17 UTC (end of the runs):
F1  Held where counted: one growing zero at D 4, 3.8, 3.5 and 3.003 by winding, and in the stored rows at 29 D down to 3.0000097.
F2  Not tested (the strip below sigma 0.05 was not run).
F3  Held for growing zeros: none at Im 1/2 at D 3.8 or D 3.5. The other-parity boxes hold one violating zero each (D 3.8: 0.127023 + 0.489141i,
    D 3.5: 0.250452 + 0.514883i), where the forecast said only poles and violating zeros: also held.
F4  Solution 2 has 3 growing real zeros at D 3.73125 (Beyn, M 32). The other D were not run.
F5  Solution 3: 5 stored at D 4 (M 64). D 6, 5, 3.5 and lower were not run to a count.
F6  Not as forecast: the D 3.5 box 0.05..1.1 closes (3 zeros) at M 24 only. No box ran at a second M.
F7  Failed for solution 1: the rate is 1.98 at D 3.00036 and 2.55 at D 3.0000097, over 1.7. Held for solution 2 at D 3.73125 (1.952 < 2.1) and for
    solution 3 at D 4 (2.787 < 3.2).
T4  Replaced by the Beyn ellipse (T8); the --rates search wandered at D 3.73.
T7  The D 3.8 Beyn at M 24 ended after 21:30 (forecast 50% by 21:30): not held; it was INCOMPLETE, and the 64-point ring (1 h 21 min) gave the count.
T10 The D 6 solution 3 ellipse was stopped at 03:43 (5 h 55 min, forecast 3.6 h), its columns not ended: failed.
T14 The two Beyn runs gave vectors whose kinds are gauge, physical and violating as forecast; the D 3.5 ellipse (1 h 10) also returned a
    spurious zero at 0.064 (singular values fell 4x only).
