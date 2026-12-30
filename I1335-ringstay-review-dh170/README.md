# I1335-ringstay-review-dh170: second run of the light-stay forecast and its controls

Machine: dh170-fedora (Linux, 8 threads)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

The programs of solver/newmath/ring_stay.py and ring_stay_tables.sh, run again from the study's own inputs (I1335-ringstay-dh170, I1335-ringend-dh170).
rc.txt: each part with its exit code, its number of FAIL lines and of tracebacks. The planted cases with a wrong start, cubic term or degree and the scores
with a 12 % scaled forecast must exit 1. changed.txt is `git status` after the tables were made again: empty, so every table came out byte for byte the same.
fc1.csv, fc2.csv: the forecasts; rays1.csv, rays2.csv: the rays followed again; score*.log: the comparison.
