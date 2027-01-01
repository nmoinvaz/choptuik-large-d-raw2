# I1326-rpi5-checks2: logs of the runs that mended the documented check commands

Machine: rpi5
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch `wip/i1326-checks2` of choptuik-large-d. The earlier run over all commands is `I1326-rpi5-checks`.

Python 3.14 with multidouble 10.8.0, numpy 2.5.4, scipy 1.18.1, python-flint 0.9.0; one process, one thread, nice 19.
The scripts here were run from a work folder beside the checkout and name its paths (home written as `~`).

| path | what it holds |
|---|---|
| `r1/` | multidouble build (`build_md.sh`, `build_md.log`) and the logs of the note rewording checks |
| `r2/run/` | the rows that failed on an old multidouble, run again: `results.jsonl` (536 rows carried over from `I1326-rpi5-checks`, 49 new) and one log each |
| `r2/point4.py`, `point4.tsv` | where the input of each of the 26 missing-input rows is |
| `r2/` other | bisection of the two `period_*` check failures, `check_numbers.py --selftest` without the time limit |
| `r3/point5.sh`, `run.tsv` | the commands given their arguments, each with its control; `void/` was run on the wrong state file and does not count |
| `r3/list47_status.tsv` | what was done with each of the 47 commands quoted without arguments |
| `r3/point4_run*.sh`, `.tsv` | located inputs tried; the first round (`point4_run.tsv`) used wrong arguments and a stale checkout |
| `r3/ellrs_build.log` | build of the l = 1 block kernel |
| `r4/` | the update of `data/check_commands.csv` and the closing checks (`final.sh`, `final.tsv`) |
| `r5/` | the rows still marked fail, run again at the branch tip; `solution_sheets.py check` alone |
| `forecast.md` | forecasts and scores |


