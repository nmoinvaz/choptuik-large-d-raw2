# Forecast written 2027-01-01 13:2x UTC, before any solve of this task

Task: solutions 4 and 5 toward D = 3 (#1326). Data read: hp/data/solutions_all_D.csv, best solved rows of solutions 1 to 4.

Read from the stored periods (Pchip through the best rows): the largest period is at D 3.760 (solution 1, 3.4668), 3.197 (solution 2,
9.122) and 3.067 (solution 3, 14.978; its rows are sparse there, 3.0017, 3.067, 3.120). D - 3 at the maxima: 0.760, 0.197, 0.067,
ratios 0.26 and 0.34. Steps between neighbors at fixed D (solved rows):

| D | s12 | s23 | s34 | s34/s23 |
|---|---|---|---|---|
| 3.15 | 6.143 | 5.702 | 5.463 | 0.958 |
| 3.30 | 5.782 | 5.147 | 4.973 | 0.966 |
| 3.50 | 5.305 | 4.572 | 4.483 | 0.981 |
| 3.80 | 4.653 | 3.936 | 3.962 | 1.007 |

My forecast
1. Maximum of solution 4: D = 3.04 (between 3.02 and 3.07), period 20.8 (20.6 to 21.0). Two readings agree: (a) D - 3 of the maxima
   falls by 0.26 then 0.34, next ratio 0.4 to 0.45, so 0.067 x 0.42 = 0.028, D 3.03; (b) the period of solution 4 is that of solution 3
   plus s34, and s34 falls about 3.6 per unit D near 3.15, so the maximum is where the slope of solution 3 is +3.6, which from solution
   3's fall (14.98 at 3.067 to 14.20 at 3.0017) is at D 3.057. The coordinator's "below 3.03" is the low end of my range.
2. Solution 5: maximum at D 3.01 to 3.02 (D - 3 = 0.012 to 0.02); it is still rising at D 3.3, so stage 3 to 3.3 does not see it.
3. Stage 1, D 3.5 of solution 5: the spread of 7.3e-6 between G1 and G2 is the grid error of the middle domains (nf) and falls with nf = 22 to 26
   by at least 10x; the pole strength 1.031 falls inside 1 +- 0.03 on the finer grid. If the spread does not fall with nf the second solution of
   one grid (the flat direction) is the cause, and then it is a discrete doubling and not grid error. I expect the former (70 %).
4. Stage 2: the flow program gives solution 4 at D 3.3, 3.2, 3.15 within 3e-7, 1e-7 and 3e-7 of the stored periods, the stored errors at 3.2
   and 3.25 being 7e-11, 7e-9 and at 3.15 9e-8, so the comparison is held by the flow grid difference, not by the stored error.
5. Stage 3: solution 4 goes down to D 3.08 on the 20 pieces; below it one solve takes 30 to 60 minutes. Solution 5 to 3.3 needs 20 solves.
6. Stage 4: the ratio of neighboring steps at fixed D, s45/s34, is 0.94 to 0.96 at D 3.3 to 3.5 (s34/s23 0.966 to 0.981, falling with D, and
   s23/s12 falls with D too); the step of h from PERIOD_CLOSURE.md section 1 (the conjecture; section 5 of that note is Reproduce) misses
   the solved step by 2 to 3 % at D 3.4 to 3.5 as in its table.
7. Time: stage 1 two hours, stage 2 one hour, stage 3 four to six hours. The build of the flow program on the merged main takes 10 minutes.

## Correction of item 6, written 2027-01-01 13:4x UTC, before stage 4 (the branch's old base lacked the merged notes)
In the merged notes section 5 of PERIOD_CLOSURE.md is the step conjecture (one constant c = 0.228947, one step for every solution from
3 on), and solver/newmath/period_step.py holds it. The task's section number is right. My item 6 stands in its ratio, and the rule itself
misses 3 to 4 by -0.37 % at D 3.5, -1.29 % at 3.4, -4.44 % at 3.2 (period_step.csv).
Forecast: the rule misses the step 4 to 5 more than the step 3 to 4 at each D, because the miss grows with the solution's number below
D 3.5 (the note says the ratio falls with it). At D 3.5 from the walk (22.3347 - 17.7830 = 4.5517) the miss is -1.9 %; at D 3.3 it is -5 % or
more, at D 3.15 -8 % or more (solution 5 not reached there: the extrapolation is what I forecast). The solved 4 to 5 step keeps rising
toward D 3 without a maximum above D 3.15.
