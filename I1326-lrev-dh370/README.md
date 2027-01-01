# I1326-lrev-dh370: logs of an independent review of the enclosure of L of solution 2 at D = 4

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Branch wip/i1326-lrev (program `solver/rt/l_review.py`, note `notes/SECOND_EXISTENCE_L_review.md`), from wip/i1326-lcert at 61ead14ca.
Inputs were read from the raw-data folders I1326-exist2, I1326-lcert-dh370 (r4) and not copied here.

- `hand.md`: what has to be shown, written before reading the note under review (2027-01-01 19:55 UTC).
- `forecast.md`: forecast before the runs, the addendum, and the scoring.
- `ctl.sh`: runs a command and appends it, its last 3 lines and its exit code to `ev/controls.txt`.
- `ev/controls.sh`, `ev/controls.txt`: the controls on the committed program (9 exit 0, 9 exit 1). `ev/controls_early.txt` holds
  the first runs of the same mutations on earlier versions of the program, kept unedited; `ev/chain_groups.txt` the chain test
  on seven groups and two seeds.
- `log/g<group>_n<N>_p<per>.log` and `.json`: `run` at N nodes and `per` steps per part (groups 261 and 135).
- `log/conv_261.txt`, `log/conv_135.txt`: the extrapolations of `conv`.
- `log/lower_<group>.log` and `.json`: the power-iteration lower bound. `log/sets_base.txt`, `log/chain_261.txt`: outputs of `sets` and `chain`.
- `log/rec261_n500.npz`: the recorded differences of run 1 (group 261, N 500, 10 steps), input of `ball`.
