#!/bin/bash
# shell D 3.8 N 320 angle runs k = 8 .. 1 in parallel (5 at once), after case.sh's p* bisection; same command as case.sh runs, one k each
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
S=/home/nathan/Source/out-raymax/s2
BIN=/home/nathan/Source/out-raymax/nc/null_collapse_raymax2
cd /home/nathan/Worktrees/choptuik-large-d/raymax
PY=/home/nathan/Source/venv-1336dd/bin/python
tag=shell_3.8_N320; n=$(python3 -c "print(3.8-2)")
read pl ph < $S/logs/bracket_$tag.txt
mkdir -p $S/par38
runk() {
  k=$1
  mkdir -p $S/par38/work_$k
  nice -n 10 $PY solver/newmath/ring_threshold.py angles --family=shell --n=$n --N=320 --pstar=$ph --ks=$k --log=$S/par38/a_$k.jsonl --bin=$BIN --work=$S/par38/work_$k --out=$S/par38/a_$k.csv > $S/par38/a_$k.log 2>&1
  echo "$tag par k=$k exit $?" >> $S/done.txt
}
export -f runk; export S BIN PY ph tag n
printf '%s\n' 8 7 6 5 4 3 2 1 | xargs -P 5 -I{} bash -c 'runk {}'
for k in 1 2 3 4 5 6 7 8; do cat $S/par38/a_$k.jsonl; done > $S/logs/angles_$tag.jsonl
for k in 1 2 3 4 5 6 7 8; do cat $S/par38/a_$k.log; done > $S/logs/angles_$tag.log
echo "$tag angles exit 0 (parallel, par38.sh)" >> $S/done.txt
nice -n 10 $PY solver/newmath/ring_threshold.py pring --family=shell --n=$n --N=320 --lo=0.02 --hi=$ph --tol=1e-6 --log=$S/logs/pring_$tag.jsonl --bin=$BIN --work=$S/work_$tag > $S/logs/pring_$tag.log 2>&1
echo "$tag pring exit $?" >> $S/done.txt
