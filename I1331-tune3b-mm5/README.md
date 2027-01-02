# I1331-tune3b-mm5: solution 2 in a D = 4 collapse with one, two and three tuned numbers from the same data

Machine: mm5 (M5 Pro). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1331

- `run/`: the tuned numbers of each run (`NAME.json`), its curve (`NAME.curve.csv`), and the left vectors of both solutions (`s1/`, `s2/`). It is complete
  by itself: the runs of `I1331-tune3-mm5` that the note still uses are here too.
- `gauss/`: the parts of the Gaussian's table, `data/tune_three_gauss.csv`.
- `logs/`: the solver's output, every reading.
- `scripts/`: the wrappers that started the runs, and `probe_step_attempt.diff`, a change to the response's step size that did not work. `WORK` stands for the
  local work folder and `REPO` for the code checkout.
- `forecast.md`: forecasts and scores.

Note and program: `notes/TUNE_THREE.md`, `solver/newmath/tune_three.py`. Input: `I1331-cascade_dd-dh610`.
