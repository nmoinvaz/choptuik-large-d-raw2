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
