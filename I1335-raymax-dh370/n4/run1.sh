#!/bin/bash
# equivalence of raymax4 defaults with raymax2 (k=3), then cone starts at shell 3.5 N160 k=6
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
M=/home/nathan/Source/out-raymax; cd /home/nathan/Worktrees/choptuik-large-d/raymax
PY=/home/nathan/Source/venv-1336dd/bin/python
ph=$(awk '{print $2}' $M/s2/logs/bracket_shell_3.5_N160.txt)
nice -n 10 $PY solver/newmath/ring_threshold.py angles --family=shell --n=1.5 --N=160 --pstar=$ph --ks=3 --log=$M/n4/eq.jsonl --bin=$M/n4/cone.sh --work=$M/n4/eqwork --out=$M/n4/eq.csv > $M/n4/eq.log 2>&1
echo "eq run exit $?"
RLO=30 RSPAN=7 PSILO=0.999 KEXIT=250 DSPAWN=0.25 nice -n 10 $PY solver/newmath/ring_threshold.py angles --family=shell --n=1.5 --N=160 --pstar=$ph --ks=6 --log=$M/n4/c_shell_3.5.jsonl --bin=$M/n4/cone.sh --work=$M/n4/cwork --out=$M/n4/c_shell_3.5.csv > $M/n4/c_shell_3.5.log 2>&1
echo "cone run exit $?"
