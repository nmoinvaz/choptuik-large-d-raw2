#!/opt/homebrew/bin/bash
# first tests of cone_run.py: solution 1's data, and solution 2's family a, 60 nodes
cd ~/Source/choptuik-coordinator-kit/n3/nullfix/cone; export OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; P="timeout 55 nice /Users/nathan/venv-314/bin/python -B -u cone_run.py"
$P s1_c_2.txt -1e-3 1e-3 --J=60 --stages=3 --low=.04 --high=.09 > a1.log 2>&1 & $P s2_a_2.txt -1e-3 1e-3 --J=60 --stages=3 --low=.04 --high=.09 > a2.log 2>&1 & wait
for f in a1 a2; do echo "== $f"; grep -vE "Warn|gaps =|warn" $f.log | cut -c1-400; done
