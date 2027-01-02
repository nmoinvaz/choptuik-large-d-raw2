## 10. Solutions 1 to 6 at D = 4 without a hole

**Forecast**, written 2027-01-01 18:12 UTC before the runs.

- Solution 5 on grid B, started from grid A's two ends: both within 1e-9 of 18.688166427901 and of each other.
- The same route on solution 4 ends within 1e-9 of its direct grid B value, and fails with the source term turned.
- Solution 3, both moved starts on both grids: within 1e-9 of 11.32497234544.
- Solution 6: the drift on grid A is 1e23 to 1e24 (solutions 1 to 5 give 2.4e4, 1.0e8, 8.8e10 on an earlier grid,
  1.1e15 and 3.2e19, about 6e3 a step). Double-double still carries the period: its rounding, about 1e-30, over a
  weakest singular value near 1e-17 is far below 1e-9. Whether the solve gets there in the time is the open part.
  Grid A will be 1e-8 to 1e-7 off and grid B within 1e-9.

## 19:31 UTC
- scored: solution 4 by grid A's ends: 15.0115190519001 from the upper end, the direct value: met. Source turned: -2.1e-3: fails as it should.
- solution 6, grid A, moved starts, beside other jobs (about 5 cores free for three runs): 1 to 3 h each, drift 1e23 to 1e24; I give even odds that both reach the floor or settle in the cap.

## 21:02 UTC
- solution 6, grid A: about 1000 s a step beside other jobs. s4 and s5 took 11 to 21 steps, so I expect both lanes by about 00:30 UTC and grid B from their ends (7 steps of 1500 s) by about 03:30, inside the cap (04:11) with little spare.

## 21:35 UTC
- both solution 6 lanes lost about 40 minutes: a resume bug (fixed) and a stop for low memory on the machine. Grid A now by about 01:30; grid B from its ends may not finish inside the cap (04:11). I give it one chance in three.

## 22:31 UTC
- scored: solution 6 from moved starts on grid A: not met. The lower lane crawls (trust radius 1e-5, ratio 0.999); stopped.
- added, not in the rule: solution 6 grid A from the stored start. I expect a floor or a settled state in 5 to 10 steps, within 1e-7 of 22.3917254830072.

## 22:34 UTC
- scored: the upper lane of solution 6 failed with a block of 64 as with 41: a missed direction is not the cause.
- the drift forecast of 1e23 to 1e24 is not scored by the moved lanes (1e13 to 1e19 at states 4e-5 from the period). The stored start will.

## 00:31 UTC
- scored: solution 6 from the stored start on grid A: not met. It failed at step 12, 9.7e-7 from the period.
- one variant, with its reason: if directions just above the weak threshold 1e-7 are solved too badly by the float64 matrix, the strong corrections stall and no radius passes. Then --tau=1e-5 converges from the stored start. I give it one chance in four.
