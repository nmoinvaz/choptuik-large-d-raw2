# I1326-s4low-win2: the fourth echoing solution below D 3.9, rtshoot on 128 to 224 harmonics

Machine: win2 (desktop-pc, Windows 11, Core Ultra 7 265K)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-s4low of choptuik-large-d (`solver/rt/rt_s4_low.py`, `solver/rt/rt_low.py`, program `solver/rt/shoot` built
`--release --features large-sizes` with `-C target-cpu=native`, which adds 160 and 224 harmonics).

- `walk/`: the walk: `M<M>/<D>.rts` and `.log`, the second settings in `nodes<M>/`, one line a solve in `walk.jsonl`.
- `controls/`: D 4 solved again from the states at D 4.1 and above, the start scaled by 1.05 and near 1, the refused state.
- `logs/`: the output of each run.
- `indep/`: `rt_indep.py` on the states at D 3.8 (160 harmonics, also with `--mutate=mu`), 3.4, 3.25 and 3.2 (192).
- A log ending `_stopped`, `_diverged`, `_stalled` or `_unfinished` is a run that did not solve. `walk/M160/3.2_unfinished.rts`
  is the state that ran out of Jacobians and started the two solves on 192.
- `walk/M160/3.15` comes from a run with `--pass=1e-3` made beside the stalled one, and was copied in with its record.

The starting states are those of `I1326-low4-mm5/s4walk` in this repository.
