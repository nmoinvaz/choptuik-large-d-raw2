# I1326-secondfive-win2: family_referee.py solve on solutions 3 to 6 at D = 4, with starts carried from one grid to another

Machine: desktop-pc (win2).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Program: `solver/newmath/family_referee.py solve`, branch `wip/i1326-secondfive`.
Starting states: the files flow_period saved (folders I1326-flow-low-mm5, I1326-flow-mm5 and I1326-flow6-mm5), and for the
carried starts the grid A ends in I1326-secondsix-win2 (`--from`).

- `runs5/`: one record (`.json`) and one final state (`.state.npz`) per solve.
- `runs_tau/`: the solve of solution 6 from the stored state with `--tau=1e-5 --block=64`, stopped after 5 steps.
- `logs/`: what each command printed, its command line first.
- `stopped/`: records of runs that an earlier rule of the iteration led astray, kept as they ended.
