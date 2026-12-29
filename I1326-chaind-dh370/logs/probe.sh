cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 3500000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
S=$O/states3/s3_D28_M33_J60_a0.08.txt
for jm in "40 33" "60 21" "50 27"; do set -- $jm
  nice -n 19 $PY solver/inner_conv/mode_finite.py spectrum $S --J=$1 --M=$2 --out=$O/probe --frac=0.85 --tag=P_J$1_M$2 > $O/logs/probe_J$1_M$2.log 2>&1
  echo "J $1 M $2 exit $? $(date -u +%H:%M:%S)" >> $O/logs/probe.log
  grep -E "known modes: lam|eigenvalues with" $O/logs/probe_J$1_M$2.log >> $O/logs/probe.log
done
