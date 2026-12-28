# I1332-horizwave-sprite: the wave on the Cauchy horizon split into parts, by linear replays on the solution's own mass

Machine: choptuik-sprite1 (x86-64 Linux, 8 cores). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332. Made by
`solver/cauchy/horizon_wave.py` of the main repository; notes/HORIZON_WAVE.md there reads the results.

| folder or file | what |
|---|---|
| `rows/`, `rows_h/` | one CSV row per run of `horizon_wave.py run`; `horizon_wave.py table` joins them into `solver/cauchy/data/horizon_wave.csv` |
| `rows/profile_s1.csv` | solution 1 step by step: mean, least and largest g, 2<p^2>, K, the sizes of the first harmonics of p and m |
| `rows_mb8/`, `rows_mb16/` | replays on 8 and 16 points in the echo's time: too few, not used (they miss by up to a factor 160) |
| `logs/`, `driver*.log` | the logs of the runs and of the batches |
| `cases*.txt`, `driver*.sh`, `runcase.sh`, `mklist.py`, `show*.py` | the job lists and scripts |
| `check_*.log`, `check_exits.txt` | the checks and their controls |
| `forecast.md`, `start.txt` | the pass bar, written before the runs, and the start time |
