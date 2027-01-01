# I1331-tune3-mm5: reaching solution 2 in a D = 4 collapse by tuning three numbers

Machine: mm5 (M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

- `run/`: the tuned numbers of each run (`NAME.json`), its curve (`NAME.curve.csv`), and the left vectors of both solutions (`s1/`, `s2/`).
- `logs/`: the solver's output, every reading. `ga*.log` are the Gaussian attempts.
- `scripts/`: the wrappers that started the runs. `WORK` stands for the local work folder.
- `forecast.md`: forecasts and scores.

Note and program: `notes/TUNE_THREE.md`, `solver/newmath/tune_three.py`. Input: `I1331-cascade_dd-dh610`.
