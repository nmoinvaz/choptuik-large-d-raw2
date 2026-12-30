# I1335-oldpuzzle-review-dh170: second run of the matched-cone program for the two-lobed rate

Machine: dh170-fedora (Linux, 8 threads)
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1335

solver/newmath/cone_match.py and cubic_amplitude_test.py run again from the study's inputs (I1335-oldpuzzle-mm5). rc.txt: each part with its exit code, FAIL lines and tracebacks. The
parts check_cone, check_coupling, check_planted, check_parity, seeds_coupling and plant_sign are controls and must exit 1. csv/: the tables; the seeds agree to 1e-8 and the
rates to 1e-7 with the study's. plant_sign exited 1 without a FAIL line; the program prints one now.
