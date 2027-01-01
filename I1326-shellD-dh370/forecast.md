# Forecast written 2027-01-01 12:26 UTC, before any table of this task is built or read

Task: the shell of the reversal at other D (notes/REVERSAL_FORMULA.md section 5; flip_shell.py). Coordinator: within 2 % in r/R for
solutions 4 and up at D 3.5 to 5.4; power (s+1)/(s-1) far inside; failure above D about 5.4 near the core.

My forecast
1. Stage 1: solution 5 at D 4 from the flow metric reproduces flip_shell.csv X within 1e-3 in ln X at the same clock for the rays
   that both list (the two programs evolve the same state differently; the largest miss is in the core).
2. At D 4 the largest distance of solutions 4, 5, 6 is 0.016 to 0.018 already, close to the 0.02 bar. So at other D the bar is crossed in
   about a third of the 16 states even where the coordinator expects a pass: I expect solution 4 at D 3.5 to 5.4 at 0.015 to 0.03, with the
   largest distance always at the innermost ray (1.5 core sizes), never in the middle. Median distance below 0.006 for every state at D <= 5.
3. Failure above D 5.4: the innermost rays first. At D 6 the largest distance is 0.03 (solution 5) and at D 7 0.06 (solution 6); the median
   stays below 0.01 at D 6 and below 0.02 at D 7. The shell is then ahead of the exact path (X smaller than the curve) because the least
   2m/r^(D-3) of the state on the cone sits below 1/n^2 (F024: -4e-3 at D 6, -1e-2 at D 7), not above it.
4. The power far inside: fitted on the rays below X 0.1 it is within 5 % of (s+1)/(s-1) for D <= 5 (4.44, 3.00) and within 15 % at D 6, 7.
5. Delay between the reversal on the cone and the peak of 2m/r in the core: at D 4 2.405 2.735 3.054 3.368 for solutions 3 to 6, the peak comes
   1.27 to 1.28 after the shell reaches that radius. Forecast: that lag is nearly a function of D alone (within 1 % between solutions at one D),
   and it follows 1.275 sqrt(2/(D-2)) within 15 %: 1.47 at D 3.5, 0.80 at D 7.
6. Time: one table about 1 to 2 min; 24 tables about an hour on 4 threads.
