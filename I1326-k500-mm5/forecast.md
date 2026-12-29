# forecasts (times UTC)

## 17:29 floor at solution 75 (M 57, J 661), one Newton step at 4, 6, 6, 8, 8 words, 4 threads
- time: 100 s at 4 words, 200 s at 6, 320 s at 8; 20 min in all
- result: the step at 4 words is above 1e-20; at 6 words it is below 1e-40
- scored 17:48: 97.8 s at 4 words, 184 s at 6, 308 s at 8, 19 min in all. Step 3.65e-18 at 4 words (above 1e-20, as
  said), 5.31e-57 at 6 (below 1e-40, as said), 2.76e-95 at 8.

## 17:48 floor at solutions 50 (M 49, J 445) and 100 (M 73, J 874), 4 threads
- time: 35 s at 50; 500 s at 6 words and 900 s at 8 at solution 100; 25 min in all
- result: a factor of 6.8 per solution from the 10^59.5 measured at 75 gives a step of 1e-36 at 100 with 6 words;
  the task's 2.86 (ln|g| by 1.05) gives 1e-44. The 8-word step from the 6-word state is that size too
- scored 18:10: 30 s at 50; 445 s at 6 words and 775 s at 8 at solution 100. Steps 3.0e-37 and 1.8e-37: the measured 6.0 per
  solution lies between the two forecasts, nearer 6.8.

## 18:41 chain 110, 125 (chain_high.sh, 4 threads unless the load is under 10)
times from the 445 s step at solution 100 times (J M^2 ratio)^1.15 and (words/6)^2; Delta from ladder_inf_beyond.csv
| solution | solve | words | M | J | steps | hours | Delta |
|---|---|---|---|---|---|---|---|
| 110 | leap | 6,4 | 97 | 959 | 12 | 3.2 | 0.390738 |
| 110 | J+20 | 6,4 | 97 | 979 | 9 | 2.4 | same to 1e-6 |
| 110 | M step | 6,4 | 105 | 959 | 9 | 2.9 | same to 1e-5 |
| 125 | leap | 7,4 | 97 | 1088 | 12 | 4.9 | 0.369055 |
| 125 | J+20 | 7,4 | 97 | 1108 | 9 | 3.7 | same to 1e-6 |
| 125 | M step | 7,4 | 105 | 1088 | 9 | 4.4 | same to 1e-5 |
- 18:43 chain stopped after 2 min: t5 asks for two solves per solution, not three.

## 18:50 chain 110, 125, 175 (leap from a wide set, M step, J step; 4 threads unless the load is under 10)
Steps as the old run at 100 took (13 for the leap, 9-10 for the others). s/step: the 445 s (6 words) and 775 s (8) of
solution 100 times (J M^2 ratio)^1.15 and (words/6 or /8)^2. Delta at 175: my omega^2 at 2.07 a solution from 100.
| solution | words | solve | M | steps | hours | Delta |
|---|---|---|---|---|---|---|
| 110 | 6,4 | leap | 97 | 13 | 3.4 | 0.390738 |
| 110 | 6,4 | M | 105 | 9 | 2.9 | same to 1e-5 |
| 110 | 6,4 | J+20 | 97 | 8 | 2.2 | same to 1e-6 |
| 125 | 7,4 | leap | 97 | 13 | 5.3 | 0.369055 |
| 125 | 7,4 | M | 105 | 9 | 4.4 | same to 1e-5 |
| 125 | 7,4 | J+20 | 97 | 8 | 3.3 | same to 1e-6 |
| 175 | 9,4 | leap | 113 | 13 | 18 | 0.317 |
| 175 | 9,4 | M | 121 | 9 | 15 | same to 1e-5 |
| 175 | 9,4 | J+20 | 113 | 8 | 11 | same to 1e-6 |

## 04:36 (29th) score of 110, and 125 from 110's rate
110 took: leap 15 steps 4.44 h (forecast 13, 3.4 h), M 10 steps 2.85 h (9, 2.9 h), J+20 10 steps 2.47 h (8, 2.2 h).
Delta 0.390708678795 against 0.390738 forecast (-2.9e-5).
125 (7,4; 4 threads): 1700 s a step from 110's 1050 s. Leap 15 steps 7.1 h, M 10 steps 5.7 h, J+20 10 steps 4.8 h.
The row is due about 22:00 UTC on the 29th. A solve past 3 times its hours is looked into.

## 12:05 (29th) 125, M 105 again, then J+20 (chain_125.sh), words 7,4, same binary
M 105 was stopped at 12:00:19 after 2 steps of 2.94e+35. The same opening converged in other solves: 110's step in M
(3.14e+26 twice, then 9.8e11, 2.9e-2), its step in J (4.28e+28 twice) and 125's leap (4.52e+49 twice, then 2.8e40).
Forecast: it 0 step 2.94e+35 again, it 2 at most 1e+28, it 3 at most 1e+20, converged in 9 to 11 steps.
If it 2 or it 3 misses, the guess of too few fraction words stands: stop, and run 8,4.
Time: 1300 s a step at 4 threads, so 3.6 h for M 105 and 3.2 h for J+20; less with 8 threads.
- scored 13:02: it 2 step 3.21e+21 (at most 1e28), it 3 4.77e+06 (at most 1e20): both met, so not too few words.
  About 900 s a step at 8 threads.

## Solution 150 (written 2026-12-29 17:39 UTC, before the solve)

- Start guess from the solved states 75, 90, 100, 110, 125 (`ladder_climb.py leap up 150 105 --near=75,90,100,110,125 --more=125`, no solve):
  omega 18.488478, A 25.665159, Delta 0.339843.  Without 75: 0.339842; without 75 and 80: 0.339844.
  The law's stored forecast (ladder_inf_beyond.csv): Delta 0.339943.  The guess lies 1.0e-4 below it; 110 and 125 came out
  2.9e-5 and 5.5e-5 below theirs.
- Words 8,5, 8 threads, bin2/ladder (main 06422216e, sha256 9c2767457a59...).  Leap M 105 J 1296, then M 113 J 1296.  No J step.
- Time: leap about 18 steps of 1500 s, 7.5 h; M 113 about 11 steps of 1700 s, 5.2 h.
- Memory, scaled from 125's 8.41 GB by J and words: 12 GB at M 105, 14 GB at M 113.
- Bars for the leap: step at it 2 at most 1e-5 of the step at it 1, and at it 3 at most 1e-2 of the step at it 2.
  (110 and 125 leaps: 3e-7 and 6e-10 at it 2, 3e-5 and 6e-6 at it 3.)

## Solution 150 again, words 8,6 (written 2026-12-29 21:05 UTC, before the solve)

- The run on 8,5 stopped in step 2: a part reached 4.4e89, and 5 integer words take 2^296 = 1.3e89.  6 take 2^360 = 2.3e108.
- Step 2 ran about 9270 s against 2102 s for step 1, and was not finished.  No pause, sleep or thermal warning is on
  record, and the other session's jobs ran on through it.  The elimination count prints only for a finished step, so the
  cause is not known.  This run records CPU time (run/time150.txt).
- Forecast: step 1 about 1.8e69 again, step 2 passes.  Same start guess, 8 threads, bin2/ladder sha256 012d2e121ec0...
- Time: 0.65 h a step for the leap, 18 steps, 12 h; 0.75 h a step at M 113, 11 steps, 8 h.  A step over 2 h is looked
  into at the end (time150.txt); a projected total over 48 h stops.
- Memory: 13 GB at M 105, 15 GB at M 113.
