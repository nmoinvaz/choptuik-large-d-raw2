#!/bin/bash
# usage: wavejob.sh D l N ringD
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /home/nathan/Source/out-atend
D=$1; l=$2; N=$3; R=$4
nice -n 10 /home/nathan/Source/venv-1326k/bin/python /home/nathan/Worktrees/choptuik-large-d/atend/solver/newmath/at_ring_end.py wave samp/D${D}_nq320.npz --l=$l --N=$N --ring=samp/D${R}_nq320.npz --out=r1/wave_D${D}_l${l}.csv > r1/jl/wave_D${D}_l${l}.log 2>&1
echo "wavedone $D $l exit $? $(date -u +%H:%M)" >> r1/jobs.log
