Forecast for the pair-count task, written 2026-12-31 06:13 UTC, before any run.

Read so far: the notes, the ray programs, the ray logs and swings.txt of I1335-lightpage. No new computation.

## Premise checks against data already stored

1. Bar of step 2, "tends to the whole number like the square root of the distance to the end". For an
   area-preserving map the trace of a saddle-node pair leaves 2 like sqrt(D_end - D), and the rotation angle is
   arccos(trace/2), about sqrt(2 - trace). So the rotation number should go like (D_end - D)^(1/4).
   Stored traces of solution 1: 0.8643 at D 3.459863 and 1.529 at D 3.462207 give 0.179 and 0.111 turns
   above a whole number. The ratio is 1.61; the quarter power gives 1.57, the square root 2.45.
   So the square-root half of the bar should FAIL as written, with the idea itself unharmed.
2. Same numbers: at the last stored D of solution 1 the rotation number is 0.11 from the whole number, so
   "within 0.05 at the last D" also fails for the stored states. It needs D within about 2e-5 of the end.

## The four numbers

At the four kinds of end (last pair; second pair of solution 2; second pair of solution 3; third pair of
solution 3) the rotation number of the pair goes to exactly 0, 1, 1, 2. Why: the unstable ring of a pair has a
real positive multiplier, so its rotation number is a whole number at every D; which whole number is fixed by the
resonance it comes from. The stable ring approaches it from above, as (D_end - D)^(1/4).

## From averaged to real (step 3)

Two candidates for the missing component:
- A (second-order averaging): D_end(s) - D_end(0) grows like s^2.
- B (resonant drive, the m-th harmonic pushes the m-th further pair): grows like s^(2/3) at small s, shift of n
  delta = 3 (kappa F^2 / 4)^(1/3) / nu_drive, merged rings at distance (F / 2 kappa)^(1/3) from the averaged ring.

Forecast: B wins at small s for the further pairs (power 2/3 within 0.05). The last pairs (no resonant harmonic)
move like s^2.

Size at s = 1: the last-pair ring of solution 2 has trace -23 at D 3.33, so the pulsing is strong. I expect B's
leading order within a factor of 2 of the misses, and within 20 % at no more than two of the three ends.

## Second-order averaging (step 4)

The bracket of the pulsing with its time integral is a high-frequency expansion. Its small parameter is the
natural frequency over the drive frequency, which is n, and n is 1 or more at the further ends. Forecast: it does
not bring the three misses below 0.05, at second order or at fourth.

## Which average (step 5)

The rays' Hamiltonian is xi pi + sqrt(pi^2 + (rho / (mu xi))^2), in the states' time t. So the first-order average
is the mean of that square root, not of any one power of rho. Near the ring it is close to the power mean of rho
with exponent 1 + xi^2, so close to the plain mean and far from rho^-2. With it the misses are larger than 0.29,
0.45, 0.17: about 0.36, 0.55, 0.3.

## Choice made before the runs

Step 3 uses the plain mean of rho at s = 0, so that the mean of rho_s does not move with s. With the rho^-2 mean a
term linear in s would be mixed into the power. The rho^-2 family and the mean of the Hamiltonian are run beside it.

## Step 6, the blind prediction for solution 4 (written 2026-12-31 07:01 UTC, before any search for its rings below D 5)

Already known from notes/LIGHT_RAYS_HIGHER.md, read at the start: no ring was found at any scanned D from 5 to 16. No ring of solution 4 below D 5 has
been looked for by anyone, as far as that note says.

The rule (ring_resonance.py predict, r4/ring_resonance_predict.csv): averaged ring of the mean Hamiltonian; a further pair m exists where
n - m > 3 (kappa F^2 / 4)^(1/3); the last pair ends at the fold of the averaged background, moved by second-order averaging.

Prediction:

* At D 3.9 solution 4 has ONE pair: n = 0.955 is below 1, so no further pair can exist there.
* At D 3.8 it also has one pair (n - 1 = 0.255, below delta = 0.87).
* Its last pair ends at D 4.04 (second order; static fold 4.02). So a ring pair exists at D 3.9 and 4.0 and none at D 4.1.

What I expect of that number, apart from the rule: the same rule misses the last ends of solutions 1, 2, 3 by -0.0001, +0.003, +0.044, growing with the
solution, so the true end of solution 4 is likely lower than 4.04, between 3.9 and 4.0.

## Long runs still going (written 2026-12-31 07:57 UTC, while they run; no time forecast was written before the earlier ones)

* normal (documented single command, started 07:57): done by 08:15, the same numbers as the split runs r11, exit 1 possible from the checks of the
  highest weight at s 0.01 for one pair.
* resonant (reproduction, started about 07:55): done by 08:45, table the same byte for byte.

## Scores of the forecasts above (the runs are done)

| forecast | outcome |
|---|---|
| square-root half of the step 2 bar fails, quarter power | held: powers 0.252 to 0.258 |
| within 0.05 at the last stored D fails | held: 0.17 to 0.37 above |
| the four numbers are exactly 0, 1, 1, 2, from above | held |
| resonant drive wins at small s with power 2/3, last pairs move like s^2 | held: 0.660 to 0.662 and 2.000 to 2.001 |
| leading drive within a factor 2, within 20 % at no more than two of three | held: +21 to +32 %, within 20 % at none |
| averaging at second or fourth order does not bring the misses below 0.05 | held: smallest miss 0.34 |
| proper average has larger misses, about 0.36, 0.55, 0.3 | held: 0.376, 0.558, 0.359 |
| solution 4 has one pair at D 3.9 and none at 4.1 | held as far as tested |
| solution 4 has a pair at D 4.0; last end 4.04 | FAILED: the pair ends at 3.927 |
| true end of solution 4's last pair between 3.9 and 4.0 (the aside) | held |

## Solution 4 below D 3.9: first prediction, by extrapolation (written 2026-12-31 08:12 UTC, before any search below D 3.8)

At this time raw2 I1326-s4low-win2 holds no state below D 3.9 (only the D 4 control), so the averaged ring cannot be read there. n of solution 4 is
extrapolated from its states at 3.8 and 3.9 (n = 1.255, 0.955) with the run of n for solutions 2 and 3 (ring_resonance_curve.csv): about 1.9 at D 3.6,
2.6 at 3.4, 3.4 at 3.2. The end of pair m is where n = m + delta, with delta taken as about 0.7, 0.55, 0.36 for m = 1, 2, 3 (the leading formula at D 3.8
gives 0.87 for m = 1 and has run 20 to 30 % high). Its other parts I have not extrapolated. I have not read that folder's own prediction.

| pair | ends at D |
|---|---|
| whole number 1 | 3.65 |
| whole number 2 | 3.42 |
| whole number 3 | 3.21 |
| last (found already, not a prediction) | 3.927 |

So the number of pairs is 1 at D 3.8, 2 at 3.6 and 3.5, 3 at 3.4 and 3.3, 4 at 3.2 (that one by a margin of 0.01 only, so not to be relied on).
Each D is good to perhaps 0.05: a judgment, not a computed bar.

## Test of the extra pairs just above D = 3 (written 2026-12-31 09:10 UTC, states fetched and sampled, nothing computed on them)

Solutions 2 and 3 (ends known: 3.0482, and 3.0188 with 3.0060 below):

* Sharpest test: the rotation number of the extra pair's rings, on the full equations, is a whole number where they meet: 2 for solution 2 and
  3 for solution 3. If it is another number, or not whole, the rule that these are the next resonances is wrong.
* n of the averaged ring (mean of the Hamiltonian) at the known end is above 2 (solution 2) and 3 (solution 3), by delta of order 0.3 or less,
  delta from harmonic 2 and 3.
* The predicted end n - m = delta falls within 0.03 of the true one for both. For solution 3, the offset of 0.015 that the extrapolation showed is reduced but perhaps not removed.
* Solution 3 at D 3.0060: n - 3 does not fall below 0 there; the lower end comes from delta growing toward D = 3 faster than n. Low confidence.

Scores of the two run forecasts: normal ended 08:35 (forecast 08:15), all checks passed (the failure it allowed for did not happen). resonant ended 09:13
(forecast 08:45), table the same byte for byte.

## Solution 4 below D 3.9, from its states (written 2026-12-31 09:19 UTC, before any search below D 3.8; replaces the extrapolated one)

States at D 3.6, 3.7 (raw2 I1326-s4low-win2) and 3.8, 3.9. Below 3.6 the averaged n and the shifts are extrapolated, linearly in ln(D - 2), a form
chosen because it did best on solution 3 from its states at 3.6 and 3.7 (worst miss 0.22, on n 0.06 at D 3.2): r16/s4_fore.txt, r16/s4_extrap.txt.
The next orders of the drive do not converge at full strength, so the second column adds instead the amount by which the leading formula came out low
on solutions 2 and 3 (0.048, 0.036, 0.044; mean 0.043). The guesses 3.58, 3.36, 3.21 given to me are listed to be scored beside it.

| further pair | ends at D, leading drive | ends at D, predicted | the other guess |
|---|---|---|---|
| m = 1 | 3.597 (read from states) | 3.64 | 3.58 |
| m = 2 | 3.37 (extrapolated) | 3.41 | 3.36 |
| m = 3 | 3.16 to 3.20 (extrapolated) | 3.22 | 3.21 |

Number of pairs, counting the last one (ends 3.927, already found): 3.8: 1. 3.6: 2. 3.5: 2. 3.4: 3 (by 0.01 only). 3.3: 3. 3.2: 4 (by 0.02 only).

### Score for m = 1 (2026-12-31 09:22 UTC)

The pair ends at D 3.6496 on the full equations (rotation number 1.0000): r16/s4_m1.log. Predicted 3.64 (miss -0.010); the other guess 3.58 (-0.070);
the leading drive alone 3.597. Both its rings were followed down to D 3.6 (traces -5.68 and +21.65): r16/s4_m1_rings.log. So two pairs at D 3.6, as
forecast. m = 2 and m = 3 need states below 3.6.

## Solution 1: a second pair of light rings near D = 3 (written 2026-12-31 09:31 UTC, before any search on solution 1 below D 3.0475)

Input: the averaged ring of 16 stored states from D 3.0000057 to 3.0475 (r16/s1_counts.log): n (mean of the Hamiltonian) is 3.72 at 3.0000057, 2.02 at
3.00085, 1.69 at 3.005, 1.56 at 3.01, 1.41 at 3.022, 1.24 at 3.0475. It is above 1 at every one. The rule used is not "n above 1": on solutions 2 and
3 full pulsing lowers the ring's rotation number well below n, and the extra pair exists only while the full number stays above the whole number.

* Solution 1 has a second pair, its unstable ray with rotation number exactly 1, from an upper end between D 3.015 and 3.030 (central value 3.022,
  where n - 1 = delta) downward. It is there at D 3.01 and 3.005.
* It is not there at D 3.035 and above (at 3.0475 only two rings are on record).
* Below D 3.001 the formula also allows a pair with the whole number 2 (n - 2 above delta_2 is not computed here): low confidence, no forecast.

### Scores, the extra pairs near D = 3 (2026-12-31 10:43 UTC)

| forecast | outcome |
|---|---|
| rotation numbers 2 (solution 2) and 3 (solution 3) where the rays meet | held: 2.00000 and 3.00000, both ends of solution 3 |
| n - m at the known end is delta of order 0.3 or less | FAILED: 0.46 and 0.73 (delta 0.40 and 0.49) |
| the predicted end n - m = delta within 0.03 of the true one | solution 2 held (+0.011); solution 3 FAILED, narrowly (+0.0301) |
| solution 3 at 3.0060: n - 3 does not fall below 0 | held (n 4.07 there) |
| solution 1 has a second pair, whole number 1, upper end 3.015 to 3.030 (central 3.022) | held, at the top of the range: 3.029643 |
| it is there at D 3.01 and 3.005, not at 3.035 and above | held: found down to 3.00175; none at 3.0475; the end is below 3.035 |

The extrapolation of solution 4 to D 3.5 (n 2.154 to 2.161, n - 2 - delta -0.435 to -0.428) against the state that came later: 2.1585 and -0.446.

### Score for m = 2 (2026-12-31 11:17 UTC)

The pair ends at D 3.386926 (rotation number 2.00000), 0.013 below the lowest state (3.4). Predicted 3.41 (miss -0.023); the other guess 3.36 (+0.027);
the leading drive alone 3.37. Forecast of three pairs at D 3.4 (by 0.01): FAILED, there are two (the last one and m = 1). m = 3 has no states yet.

## Light in the static solution and turns against the wait (2026-12-31 11:51 UTC, before any state is read for it)

Seen already, so not forecasts: stored stable-ring turns of the last pair at D 3.2 are 1.32, 3.32, 5.57 (solutions 1 to 3); waits
2.17 and 4.88 (solutions 2, 3).

1. On paper: the ray flow x' = x + y/W, y' = W/x - Q_x/(2W) rests at every x when Q = C x^2/(1 - x^2). So light circles at every
   radius of a static patch, at sqrt(C) radians per unit of ln r, trace exactly 2. No stable or unstable ring comes from the patch,
   and C (the lapse against the similarity time) is not fixed by the static solution.
2. In a solution with a long wait the states will show such a patch only roughly: C(x) = Q (1 - x^2)/x^2 along the ring's track
   during the wait will not be constant to better than 10 %.
3. Turns against wait, turns = rate x wait + constant at one D: the slopes (2-1), (3-2), (4-3) agree within 25 % and not within 5 %.
4. Solution 4, last pair, D 3.6: stable ring 3.59 turns, unstable 3.67 (from the line through solutions 2 and 3).
   D 3.4: stable ring turns(3) + [turns(3) - turns(2)] x (6.92 - 4.56)/(4.56 - 2.13) = 3.516 + 1.43 x 0.97 = 4.90.
5. The ring pairs at low D do not follow from the turns: they follow from the librations n of the averaged ring, and a static
   patch gives no libration at all. So n comes from the flips and the departures from the static profile.

### Scores, light in the static solution and turns against the wait (2026-12-31 12:23 UTC)

| forecast | outcome |
|---|---|
| 1. every x of a static patch closes, trace 2, C free | held (ring_static.py derive). Wording: the rate sqrt(C) is per unit of -ln(-t), not of ln r |
| 2. C along a ray is not constant to 10 % | held (sqrt C 13.5 to 29.1 on solution 4's stable ray at D 3.4) |
| 3. slopes agree within 25 %, not within 5 % | five of eight rows; one above 25 %, two below 5 % |
| 4. solution 4: D 3.6 stable 3.59, unstable 3.67; D 3.4 stable 4.90 | 3.656, 3.765, 4.914 |
| 5. pairs do not follow from the turns; librations from flips and departures | not decided; the exact flip gives no libration |

A first draft of the note said a closed ray drops by 2 pi mu of ln r per half echo, so the wait did not enter. Wrong: 2 pi mu is
the rays' coordinate half period; the areal radius drops by Delta/2 everywhere. Caught before the commit.

For a later test: solution 5 at D 3.4, stable ray, about 6.2 turns per half echo (fit 0.558 x wait + 1.017 with a wait extrapolated
by 2.36 from solution 4's).

## Solution 4, the further pair m = 3, on the new states (written 2026-12-31 16:25 UTC, states copied, nothing computed on them)

States: raw2 I1326-s4low-win2/walk M192/3.2, 3.25, 3.3 and M160/3.225 (the other-node check of 3.2 still runs).

| forecast of the end of m = 3 | D |
|---|---|
| mine, pushed 09:19 UTC (leading drive plus 0.043) | 3.22 |
| the other, given to me before that | 3.21 |

What the full metric must then show at each state, fixed before any search:

| D | pair m = 3 if the end is 3.22 | if it is 3.21 |
|---|---|---|
| 3.3 | none | none |
| 3.25 | none | none |
| 3.225 | none | none |
| 3.2 | one | one |

The leading drive alone gave 3.16 to 3.20; with the shift of m = 2 (-0.023) the end would be near 3.20, and at that the pair is marginal at 3.2.
Score: the end within 0.03 of 3.22.

### Score, solution 4 m = 3 (2026-12-31 17:12 UTC)

| forecast | outcome |
|---|---|
| the end at D 3.22, within 0.03 (mine) | held: 3.202814, rotation number 3.00000; miss -0.017 |
| the other forecast, 3.21 | miss -0.007, the closer of the two |
| no pair at D 3.3, 3.25, 3.225; one at 3.2 | held (ring_resonance.py census) |
| leading drive alone 3.16 to 3.20 (extrapolated) | just below: the end is 3.203 |

The first run of `further` passed its check "two rings just below the end" with one ring that was not the pair's (rotation 2.5, the
period-doubled ring of m = 2). The check now asks for one ring of rotation 3 with trace above 2 and one in (3, 3.5].
