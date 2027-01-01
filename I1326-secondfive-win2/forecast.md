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
