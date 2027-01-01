# Forecasts (aim3)

## Science forecast, written 2027-01-01 10:42 UTC, before any run from solution 3

From the task, and I agree with both numbers:
- A start next to solution 3 goes to solution 1 in the end for every start: 85 %.  Reason: solution 1 is the only one with a single
  growing mode, and one number is tuned.
- It passes solution 2 for less than one half period: 70 %.  Reason: solution 2 has three growing modes and one tuned number
  removes one of them.
Mine, added:
- No start comes within 0.1 of solution 2 (the distance of aim_tune.py's aligned()) at any zero: 60 %.  Reason: the growth
  from eps 1e-2 leaves no room for a stay near a solution that sits at distance 0.6 from solution 1.
- Near solution 3 itself: 0 to 1 zeros at eps 1e-2, 1 to 2 at 1e-3.  Reason: its fastest factor per half echo is larger than
  solution 2's 59.
- On solution 1: 8 to 15 half echoes on J = 80, as from solution 2.

## K1, known case from solution 2 on this machine (mode 2, eps 1e-3, J 80), written 10:42 UTC

Float64 border, then double-double from it +-3e-8 to 1e-22, 1 process.  Time: 45 to 60 min on this loaded machine.
Result: p* = -3.333347e-4 to the 7 digits of the note's table.

## Score so far, 11:20 UTC
Reference state: Delta off by 2.3e-9 (J 80); fastest factor per half echo 193 (forecast above 59: yes); second 90 to 111,
not determined better.

## B1, borders from solution 3, J 60 then J 80, written 11:20 UTC, before any run from solution 3
Starts: mode 1 and mode 2 at eps 1e-2 and 1e-3, and eps 0.  Float64 border, then double-double from it +-3e-8 to 1e-22,
4 processes beside the known case.  Time: J 60 45 to 60 min for all five; J 80 90 to 120 min.
Result: every start with a border ends on solution 1 (ends share 8 or more half echoes on it).  No start comes within 0.1 of
solution 2.  Solution 3 itself is seen at 0 to 2 zeros.  p* of eps 0 under 1e-4.  Mode 1 at 1e-2 may fail as solution 1's
did (a black hole at once, if the continued mode is large at the light cone): 30 %.

## r3: J 60 borders with the series' start, margin 1.1 (written 12:59 UTC, before the runs)

Time: float64 5 min a start, double-double 1 h; five starts at once, then the four at 1e-2: done by 15:15.
Result: p* within 0.01 of 0 for e0 and the 1e-3 starts. Solution 3 itself is held for 2 to 4 zeros, then solution 1 is reached
(85 %). Solution 2 is passed within 0.1 at one zero or not at all (60 % not at all for the 1e-3 starts).

## c1: J 60 and J 80 borders, series start, margin 1.4, mode degree 6 (written 13:29 UTC, before the double-double runs)

Margins 1.2 and 1.4 give the same float64 p* (borders_f64.txt). Time: five J 60 double-double runs of 1.5 h (to 15:00), then
five on J 80 of 2.5 h (to 17:30). Result: every one of the five reaches solution 1 (85 %); the start on solution 3 holds
it for 2 zeros; no start stays within 0.1 of solution 2 for more than one zero (70 %).
