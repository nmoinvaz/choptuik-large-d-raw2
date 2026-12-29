# I1326-tones-dh170: runs behind notes/MODE_TONES.md, the growth dots as tones of the averaged background

Machine: dh170 (Fedora, Intel, 8 threads), Python 3.14, python-flint 0.9.0. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: solver/newmath/mode_tones.py and mode_copies.py.

- `states/`: the D = infinity states n2 to n12, n15, n20_m81 the tables were made from (first line M J a, second omega).
- `tab/`: `mode_tones.py table` per solution (tK.csv, tK.log with the state's sha256), the joined table and the steps.
- `run/`: averaged and corrected tones of solutions 6, 10, 12, 15 and 20, the front tone of solutions 3, 6 and 10, small scratch scripts.
- `lead/`: the tones with the background of the exact curve alone (solutions 6, 10, 20, 50) and their controls.
- `chk/`: `mode_tones.py check` with its five controls.
- `forecast.md`: the forecasts written before the runs, and their scores.
