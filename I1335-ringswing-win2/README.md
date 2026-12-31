# I1335-ringswing-win2: what decides the number of pairs of light rings (small oscillations of light and the pulsing of gravity)

Machine: win2 (desktop-pc, Windows)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

- `forecast.md`: the forecast, pushed before any run, and its score.
- Input states: `I1335-lightpage/states/`. Code: `solver/newmath/ring_resonance.py` of choptuik-large-d, branch `wip/i1335-ringswing`.
- Solution 4's states: `I1326-low4-mm5/s4walk` and `I1326-s4modes-mm5` of this repository (19 states, D 3.8 to 6).
- `logs/r1` to `logs/r16`: the runs in the order made (r9 and r16 are the byte comparisons with the tracked tables). Void: the first count run
  in r1 (a ring of another pair was followed) and `r4/s4rings` (a script that searched nothing). `r7`: higher orders of the last pairs, stopped
  before orders 5 and 6 finished.
- `tools/`: the shell scripts that ran them and a few one-off checks.

## Extra pairs near D = 3, and solution 4 below D 3.9

- `low_states.txt`: each input state of these runs and where it is stored. The states themselves are not copied here.
- `logs/r17` to `logs/r20`: the damped ring search of `ring_map.py pairs` on solution 1's states (r20: all 16 together, the tracked table).
- `logs/r22`, `r25`, `r26`: solution 4's further pairs (`further`). r25 asked for rings above the end of m = 2 and failed for that reason.
- `logs/r19`, `r21`, `r23`, `r24`: the command `low`. r19 could not reach the ends below D 3.02, r21 was stopped (the script held two copies
  of the command), r23 asked for rotation numbers of rays that leave its domain; r24 is the tracked table.

## Light in the static solution, turns against the wait

- `logs/r28`: the derivation checks and their controls. `logs/r31`: the rays of the last pair of solutions 1 to 4 (ring_static.csv),
  the turns table and the controls. `logs/r32`: the rerun from main. Runs r29 and r30 were stopped unfinished (bad starting rays).

## Solution 4's third further pair

- `logs/s4_m3/`: `further` for m = 1, 2, 3 with their controls, the ring search at the four new states (`s4_search.log`), the second integrator
  (`closed_3.2*.log`), the census and its control, the end with one state left out (`m3_no*.log`). `first_two_rings_check.log`: the first run,
  whose check took a ring of another pair.
- `logs/s4_m3/states.txt`: the samples used and the blobs of the new states in `I1326-s4low-win2/walk`.
