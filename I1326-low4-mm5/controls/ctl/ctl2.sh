#!/bin/sh
# ctl.sh NAME [rt_control.py scaled options]: the scaled control on the D 5.5 solve
cd /Users/nathan/Source/out-low4 || exit 2
export RAYON_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
n=$1; shift
nice -n 10 /Users/nathan/Source/venv-1326k/bin/python /Users/nathan/Worktrees/choptuik-large-d/low4/solver/rt/rt_control.py scaled s/5.5.rts ctl/$n.rts --exe=./rtf.sh --ref=9.74078094271028 --noise=1e-12,1e-19 --tol=1e-7 "$@" > ctl/$n.log 2>&1
echo "exit $?" >> ctl/$n.log
