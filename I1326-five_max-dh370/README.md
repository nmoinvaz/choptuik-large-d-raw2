# I1326-five_max-dh370: solution 5 at D 3.5 by n0, the drift of the period, and the D-walk attempts of solutions 4 and 5 below 3.5

Machine: dh370-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326 (branch wip/i1326-five_max).

- `logs/`, `sol/`: every solve of this task, one log and one state per tag `s<solution>_<D>_<grid>`; `done_five_max.txt` lists their exits.
  `drift_*.log` are `flow_period drift` on the states named.
- `acc35/`: the six solves of solution 5 at D 3.5 that `flow_period.py table acc35 --write --keep` read (n0 32, 38 and 40).
- `n0study35/logs/`: the thirteen solves that `flow_period.py n0 n0study35 --write` read (n0 20, 26, 32, 38, 40).
- `forecast.md`: written before any solve. `notes_running.txt`: the notes kept during the run. `run.sh`, `walk.sh`: the scripts that started the solves.
- `build_five_max.log`: the build of the flow program with the drift command.
- Files named `pr_*` are predicted starts (`flow_period predict`), `in_*` the inputs of the first solves.
