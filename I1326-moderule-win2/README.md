# I1326-moderule-win2: runs behind notes/MODE_COUNT_RULE.md, the rule for the number of growing pairs at D = infinity

Machine: desktop-pc (Windows 11), Python 3.14, python-flint 0.9.0, numpy 2.5.4, one BLAS thread per process. Issue:
https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code: solver/newmath/mode_rule.py (branch wip/i1326-moderule). The states are those of I1326-tones-dh170/states.

- `forecast.md`: the forecast written before the runs, and its score.
- `family/`: the rates of the test field as the echo of c is put back, one CSV and log per run.  `_loose` runs let the two truncations differ by more
  (their logs and `change` column say by how much).  `family_8` is not resolved near s = 1.
- `controls/`: the checks and their negative controls, with exit codes in `controls.txt` and `controls_later.txt`.
- `prototypes/`: the scripts the tracked subcommands were written from, with this machine's paths.  Every number of the note comes from the tracked scripts.
