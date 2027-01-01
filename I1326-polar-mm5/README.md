# I1326-polar-mm5: a second program for the periods at D = 4 in polar slices, solutions 1 to 3 (#1326)

Machine: macmini-m5-pro. 2027-01-01.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Program: `solver/newmath/polar_period/` of `wip/i1326-second5`. The note is `notes/POLAR_PERIOD.md` there. Starting fields
come from the flow solution files of folder `I1326-flow-low-mm5`.

- `r4/`: the runs of the table `polar_period.csv` (logs, states, start files, drift and control logs).
  `python3 runs.py --exe ./polar --flow DIR --work r4 --solution N`, then `table.py collect r4`.
  `s3_M320_plus.log` is solution 3 from a start moved by +0.1 %: stopped unconverged at 11.3337952.
- `r1/`: first exploration, with earlier builds. The note's numbers on the linear system come from `scratch/lin_s2.log`,
  `scratch/lin_s3.log` (`scratch/lin.sh`), `scratch/fd_s3.log` and `s3w_448.log`.
- `forecast.md`: each long run's forecast and score.

Operator files (`*.ops`) are left out; `ops.py` writes them.
