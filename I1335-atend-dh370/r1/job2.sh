#!/bin/bash
# usage: job.sh D l N x_in
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-atend
D=$1; l=$2; N=$3; X=$4
mkdir r1/jl/lock_D${D}_l${l}_N${N} 2>/dev/null || exit 0
if [ -s r1/rates/D${D}_l${l}_N${N}.csv ]; then exit 0; fi
nice -n 10 /home/nathan/Source/venv-1326k/bin/python /home/nathan/Worktrees/choptuik-large-d/atend/solver/newmath/at_ring_end.py rate samp/D${D}_nq320.npz --l=$l --N=$N --x_in=$X --out=r1/rates/D${D}_l${l}_N${N}.csv > r1/jl/D${D}_l${l}_N${N}.log 2>&1
echo "jobdone $D $l $N exit $? $(date -u +%H:%M)" >> r1/jobs.log
