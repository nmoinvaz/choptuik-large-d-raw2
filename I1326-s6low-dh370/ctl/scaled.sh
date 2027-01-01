#!/bin/bash
# usage: scaled.sh NAME SCALE [--mutate=ref]   (3 threads, stage a noise ladder)
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:$PATH OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 RAYON_NUM_THREADS=3
cd ~/Source/out-s6low/ctl; mkdir -p $1
W=/home/nathan/Worktrees/choptuik-large-d/s6low/solver/rt
echo "rt_control.py scaled ../r4/7.2A/out.rts $1/out.rts --scale=$2 $3" > $1/cmd
nice -n 10 /home/nathan/Source/venv-1326k/bin/python $W/rt_control.py scaled ../r4/7.2A/out.rts $1/out.rts --exe=$W/shoot/target/release/rtshoot --ref=9.24660811208216508 --scale=$2 --noise=1e-12,1e-16,1e-19 --tol=3e-5 $3 > $1/log 2>&1
echo "exit $? $(date -u +%H:%M)" > $1/done
