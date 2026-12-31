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
