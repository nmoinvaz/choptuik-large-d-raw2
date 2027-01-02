# Forecasts, random starts (#1326)

## 2027-01-01 16:51 UTC, before any run from a random start

Pilot known at this point (not a forecast): on the search grid all six known solutions at D = 4 return from h moved by 0.1 %, in 2 to 60 s.

1. D = 4: the six known solutions and no other with h up to 12. Odds 0.9. Solution 7 is expected near h = 13.05, outside the
   range of the starts, so I do not expect it (odds of seeing it 0.02).
2. Of the random starts at D = 4, 10 to 40 % converge to a known solution or a repeat of one. Solution 1 is found most often,
   solution 6 least (under 1 %).
3. D = 12, solution 3 left out of the blends: solution 3 is found, in 1 to 10 % of the starts. Odds 0.9.
4. Same sign after a full period: only the known solutions at twice their half period. Odds 0.9.
5. Time: 20 to 60 s a start on one thread; at 8 processes 2000 to 8000 starts in 5 hours.

## 2027-01-01 18:28 UTC, before the main run at D = 4

The settings changed after pilots on seeds 0 to 31 (shooting pieces of 0.2, Levenberg-Marquardt on a coarser grid before
Newton), so the main run takes seeds from 1000. Pilot p5 (seeds 0 to 31, 8 processes): 32 starts in 276 s, 2 known.

6. Main run D = 4, seeds from 1000, until 21:10 UTC: 900 to 1300 starts. Known solutions in 2 to 8 % of them; solution 1
   most often, solutions 4 to 6 fewer than 3 times each. No solution besides the six (odds 0.9). About a third of the starts
   end in the zero solution, about half stuck.

## 2027-01-01 21:12 UTC, scores of the main run at D = 4 (search_d4.log)

6. 1540 starts (forecast 900 to 1300: low). Solution 1 or an odd repeat of it in 34 (2.2 %, inside 2 to 8 %). Solutions 2
   to 6 in none (forecast: fewer than 3 each for 4 to 6; 2 and 3 were expected and did not come). No other solution (held).
   Zero 542 (35 %, held), stuck 745 (48 %, held).
   Forecast 2 (10 to 40 % converge to a known one) was far too high.

## 2027-01-01 21:12 UTC, before the D = 12 runs

7. Walk D 8 to 12 on the search grid: all six half periods at D = 12 within 1e-4 of half the given periods. Odds 0.8.
   About 20 minutes on 2 processes.
8. D = 12, solution 3 left out of the blends, 6 processes until 22:35 UTC: 500 to 900 starts. Solution 1 in 1 to 8 % of
   them. Solution 3 at least once: odds 0.4; if found, in under 1 %.

## 2027-01-01 21:13 UTC, before the basin run

9. basin (54 starts from each solution's own field at D 4, h x 1, 1.03, 1.1, change 1, 5, 15 %, 300 s each, 2 processes,
   about 40 minutes): solutions 1 and 2 are reached in more than half of their 9 starts, solutions 4 to 6 in fewer than 3
   of 9, none at h x 1.1.

## 2027-01-01 21:36 UTC, restart
The D = 12 run and the walk/basin job were stopped by the job runner at about 21:35 UTC for low memory on the machine (my solver
processes hold under 130 MB each). Restarted from their saved rows; forecasts 8 and 9 stand. D = 12 seeds extended to 1000:9000.

## 2027-01-01 21:37 UTC, a second draw (amplitude matched), before its first run
Seen: at D = 12 the solutions' largest fields are 0.36 to 0.96 and the stored D 4 to 8 fields 0.56 to 7.9, and 71 % of 500
plain starts could not be evolved. The stored fields' largest value is near proportional to h (0.7 to 0.9 h at D 4, 0.4 to 0.5 h
at D 8). The second draw multiplies each member's field by h over the member's h; nothing else changes.

10. D = 12 with this draw, solution 3 left out, 3 processes until 22:15 UTC: fewer than 20 % dead at the start; solution 1 in
    2 to 15 %; solution 3 at least once, odds 0.5. The plain draw to 22:15: solution 3 not found (odds 0.9).

## 2027-01-01 22:17 UTC, scores of the D = 12 runs
8. Plain draw to 22:15 (shortened from 22:35): 926 starts (forecast 500 to 900: low), 665 dead at the start, nothing converged.
   Solution 1 forecast 1 to 8 %: did not come. Solution 3: not found.
10. Amplitude-matched draw: 1287 starts, 81 % dead at the start (forecast under 20 %: wrong; under h = 2 it is 0 to 25 %),
    nothing converged. Solution 1 and solution 3: not found. The D = 12 known case fails with both draws.

## 2027-01-01 22:20 UTC, the coarse stage is the fault, before the runs without it
Seen: from D = 12 solutions moved by 0.1 % in h the search chain fails, Newton alone and Levenberg-Marquardt on the search grid
converge. The coarse stage converges on its own grid, and the residual after the return to the search grid is 1.75.

11. D = 4 stalled trial starts without the coarse stage (8 of them, 600 s): solutions 5 and 6 at h x 1 converge. About 5 min.
12. D = 12 without the coarse stage, both draws: solution 1 in 1 to 10 %, solution 3 at least once, odds 0.5.
13. D = 4 again without it: solutions 2 to 4 found at least once, odds 0.5; no seventh (odds 0.9).

## 2027-01-01 22:31 UTC, score of 11, and before the same-sign check
11. Wrong: solutions 5 and 6 at h x 1 stalled without the coarse stage too (6 at residual 9e-7, h 11.174 against 11.196).
    Solution 2 at h x 1.1 converged now, solutions 3 and 4 did not.
14. Same sign, each solution over twice its half period, h moved 0.1 %, 900 s, 2 processes: solutions 1 to 4 come back with
    twice their h; 5 and 6 probably not. About 30 to 60 minutes.

## 2027-01-01 22:50 UTC, score of 14, and before the last two searches
14. Held: 7 of 12 starts return; solutions 1 to 3 both ways, 4 one way, 5 and 6 none.

15. (revises 13) D = 4 without the coarse stage (d4-fine, seeds from 1000, 4 processes, to 00:10 UTC): 200 to 400 starts;
    solution 1 most often; solution 2 at least once, odds 0.7; solution 3 or 4 at least once, odds 0.2; no seventh (odds 0.95).
16. Same sign (d4-plus-fine, 4 processes, to 00:10 UTC): 200 to 400 starts; only doubled known ones; solution 1 doubled in
    0 to 3 % of them; nothing else (odds 0.9).

## 2027-01-01 22:57 UTC, score of 12
12. D = 12 without the coarse stage: 135 plain and 290 amplitude-matched starts, nothing converged. Solution 1 and solution 3:
    not found (forecast wrong for solution 1, the 50 % for solution 3 came out no). The known case fails in all four runs
    (926, 1287, 135, 290 starts).

## 2027-01-01 23:55 UTC
The two last searches (d4-fine, d4-plus-fine) were stopped from starting new seeds here, before their 00:10 end, to leave time
for the confirmations.

## 2027-01-02 00:00 UTC, scores of 15 and 16
15. d4-fine: 134 starts (forecast 200 to 400: low, 21 ran into the 300 s limit). Solution 1 in 3 (held: most often). Solution 2
    not found (forecast 0.7: wrong). No 3, 4 or seventh (held).
16. d4-plus-fine: 143 starts (forecast low end missed). Solution 1 doubled once (0.7 %, held), solution 2 doubled once,
    nothing else (held).

## 2027-01-02 00:00 UTC, before confirm, near, known and basin without the coarse stage (about 30 minutes)
17. confirm: every picked state holds on both finer grids (6 states, 12 starts).
18. near D = 12: the coarse chain fails for all four, Newton and Levenberg-Marquardt on the search grid converge for all four.
19. known D 4 without the coarse stage: 11 or 12 of 12. basin at 1 % without it: solutions 1 to 4 in 2 or 3 of 3,
    solutions 5 and 6 in none.

## 2027-01-02 00:10 UTC, scores of 18 and 19 (basin still running)
18. Coarse chain fails all four (held). Newton converges all four (held). Search grid chain: 1, 2, 3 converge, 5 stalls
    (wrong for 5).
19. known without the coarse stage: 8 of 12, not 11 or 12 (wrong): 5 and 6 stall from both sides.

## 2027-01-02 00:26 UTC, before the D = 12 runs with 30 terms on the coarse grid
Seen: from walked D = 12 solutions 1 and 3 the coarse stage converges with lmk=30 and stalls with lmk=20, and with the points
of the search grid and lmk=20.
20. near: all of solutions 1, 2, 3, 5 converge through k30, or all but 5.
21. d12-k30 and d12-amp-k30 (4 processes each, tmax 200 s, to 00:55 UTC, seeds from 1000): 1200 to 2500 starts; solution 1
    at least once, odds 0.5; solution 3, odds 0.15.

## 2027-01-02 00:58 UTC, scores of 17, 20 and 21
17. confirm: held, 10 of 10 starts on 5 states (forecast 6 states: the plain solution 1 was picked once for d4 and d4-fine).
21. d12-k30 438 and d12-amp-k30 1448 starts (forecast 1200 to 2500 together: held). Nothing converged: solution 1 (0.5) and
    solution 3 (0.15) not found.

## 2027-01-02 00:59 UTC, before known with 30 terms on the coarse grid
22. D = 4, h moved 0.1 %, 500 s a solve, 8 processes, about 10 minutes: 11 or 12 of 12 return.

## 2027-01-02 01:04 UTC, score of 22
22. Held: 11 of 12 return with 30 terms; solution 6 from h x 1.001 stalls, its period off by 3.4e-5.
