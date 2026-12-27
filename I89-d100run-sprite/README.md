# I89-d100run-sprite: independent check of the run at D = 100 in the weighted norm

Machine: a cloud machine (x86-64 Linux, 8 GB) for the check, a Mac (arm64) for the second run of its commands.
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89

`solver/inner_conv/review_d100_run.py` reads the raw folder `I89-d100-block`. The note is `proof/A_far_d100_run_review.md`.

- `REPORT.md`, `forecast.md`: the report, and the forecast written before the runs.
- `cols.log`, `bounds.log`, `lower.json`: the block's norms from the check's own columns (the 1.9 GB of columns are not kept).
- `mut_*.err`: the planted faults on the cloud machine; each run exits 1.
- `join.log`, `cone.log`, `period.log`, `planted.log`, `fields.log` and `*_--mutate*.log`: the same commands on the Mac.
