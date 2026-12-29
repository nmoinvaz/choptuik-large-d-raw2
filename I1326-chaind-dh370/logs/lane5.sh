cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 4500000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
wait-arriba pid 85807
for D in 37 34 31; do
  nice -n 19 $PY solver/inner_conv/mode_finite.py spectrum $O/states3/s3_D${D}_M33_J60_a0.08.txt --J=60 --M=33 --out=$O/probe --frac=0.85 --tag=A60 > $O/logs/probe_D${D}_J60_M33.log 2>&1
  echo "D $D J 60 M 33 exit $? $(date -u +%H:%M:%S)" >> $O/logs/probe.log
  grep -E "known modes: lam|eigenvalues with" $O/logs/probe_D${D}_J60_M33.log >> $O/logs/probe.log
done
