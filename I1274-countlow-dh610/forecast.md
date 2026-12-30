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
