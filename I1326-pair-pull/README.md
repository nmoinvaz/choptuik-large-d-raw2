# I1326-pair-pull: growth-rate spectra of solutions 5 to 9 at finite D behind the pull between the two lowest rates

Machine: macmini-m5-pro, dh170, a Windows desktop (float64, solver/inner_conv/mode_finite.py)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `s5/`, `s6/`, `s789/`: the spectra (JSON), the input of `solver/newmath/pair_pull.py rates`. The runs whose exact rates 0 and 1 are far off are kept; the program leaves them out and says so.
- `forecast6.md`: the forecasts as they were stored, with their times, and the scores.
- `pullrule2.py`, `score2.py` and the other scripts: the scratch versions named in `forecast6.md`. Their paths are not portable.
- `terms/`: the test field of `solver/newmath/mode_tones_finite.py` for solutions 2 and 3 with its terms switched off one at a time.
