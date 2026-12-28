# I1332-horizon-reruns: runs to the Cauchy horizon at 32 dimensions, each from starts with two or more numbers of harmonics

Machine: macmini-m5-pro (`reruns-m5/`), macbook-air-m3 (`reruns-m3/`), dh370-fedora (`reruns-dh370/`); 2026-12-27 and 28
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1332

Solutions 4 to 11, D 54 to 98. A name `sN_DD_hH_M` is solution N at D from a start with H harmonics on M points.

- `csv/`: the result of one run, as made by `solver/cauchy/outer_patch.py --csv`. `cone/`: the data on the light cone it starts from.
- `states/`: the start, solved again with H harmonics from the stored state named in the job list, compressed with xz.
- `log/`: the solve of the start and the run. `jobs*.txt`: the job lists; `work*.py` runs one job, `pad.py` adds harmonics; `done.txt`: the return code and time of each job.
- `wrong9/`: runs of solution 9 that had started from a state of solution 10. They are in no table.
- `s5_D79.0366_h97_116` ended without a result: its last step was 1.1e-30 against the bound of 1e-30, and rounding then took over. The starts with 65 and 81 harmonics agree there.
