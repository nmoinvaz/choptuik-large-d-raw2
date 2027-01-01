# I1335-ringturn-dh170: center-rate tracks of solutions 4, 5 and 6 at the ends of their last ring pairs, and logs of the ring_turn.py runs

Machine: dh170-fedora (x86-64 Linux). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

Code: `solver/newmath/ring_turn.py` of branch `wip/i1335-ringturn` (its tip is named in notes/RING_TURN.md). Python: venv with scipy
1.18.1, numpy 2.5.4, sympy 1.14.0, one thread per process.

## track/

`flow_period track STATE` prints s, phi_X at the center, g1 and q^2 over exactly one half period of a flow state. `flow_period`
is byte-identical to the release build of `solver/newmath/flow_period` in the worktree of commit bf98bb1b0. `.trk` is the
output, `.err` what the program wrote to stderr.

| file | state (choptuik-large-d-raw2) |
|---|---|
| s4_3.93.trk | `I1326-five_low-dh370/sol/st_4_3.93_G1.txt` |
| s5_3.9405.trk | `I1326-five_low-dh370/sol/st_5_3.9405_G1.txt` |
| s6_3.936.trk | `I1326-six_low-dh170/acc2/sol/s6_3.936_G1.txt` |
| s4_4_G1.trk | `I1326-five_low-dh370/sol/s4_4_G1.txt` (solution 4 at D = 4, the control against `center_rate.csv`) |

    flow_period track STATE > track/NAME.trk 2> track/NAME.err

## logs/

Logs of the runs that wrote `ring_turn_est_s4.csv`, `ring_turn_est_s5.csv`, `ring_turn_est_s6.csv` and `ring_turn_parts.csv` in
`solver/newmath/` (commands in the docstring of `ring_turn.py`), from the tables of `I1326-five_low-dh370/met` and
`I1326-six_low-dh170/rings`:

    ring_turn.py est --raw2=RAW2 --sol=N --csv=ring_turn_est_sN.csv
    ring_turn.py parts --raw2=RAW2 --track=track --csv=ring_turn_parts.csv

`est_s5_low.log` is an earlier scan of the same function over the lower D of solution 5 (3.87 to 3.5), which `est` now includes
down to 3.7; the tables at D 3.6 and 3.5 have no K = 0 curve.
