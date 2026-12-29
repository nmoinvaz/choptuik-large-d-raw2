export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; ulimit -t 9000
cd /Users/nathan/Worktrees/choptuik-large-d/ringwave; B=~/Source/out-ringwave/in/bg; O=~/Source/out-ringwave/scan; P=~/Source/venv-1326k/bin/python
nice -n 10 $P solver/newmath/ring_waves.py scan $B --Ds=$1 --ls=$2 --csv=$O/scan_C_D$1.csv; echo "exit $?"
