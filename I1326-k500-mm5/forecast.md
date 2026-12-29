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
