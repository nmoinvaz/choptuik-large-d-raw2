#!/bin/bash
# FAMILY D N: the p_ring bisection of one case again, from p = 0.02 (a first try started from the last p below p* of the scan)
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
fam=$1; D=$2; N=$3
n=$(python3 -c "print($D-2)")
S=/home/nathan/Source/out-raymax/s2
BIN=/home/nathan/Source/out-raymax/nc/null_collapse_raymax2
cd /home/nathan/Worktrees/choptuik-large-d/raymax
tag=${fam}_${D}_N${N}
read pl ph < $S/logs/bracket_$tag.txt
mv $S/logs/pring_$tag.jsonl $S/logs/pring_$tag.jsonl.void1 2>/dev/null
nice -n 10 /home/nathan/Source/venv-1336dd/bin/python solver/newmath/ring_threshold.py pring --family=$fam --n=$n --N=$N --lo=0.02 --hi=$ph --tol=1e-6 --log=$S/logs/pring_$tag.jsonl --bin=$BIN --work=$S/work_$tag > $S/logs/pring_$tag.log 2>&1
echo "$tag pring2 exit $?" >> $S/done.txt
