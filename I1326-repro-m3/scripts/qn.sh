#!/bin/sh
# solution 2 again with the double-double residual
R=/Users/nathan/Source/out-repro/run; E=/Users/nathan/Source/out-repro/in/expert
export OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4
for N in 152 176 200; do
  sh $R/run.sh s2_N${N}_dd 2 $N --residual=dd --start=$R/s2_N$N.npz --csv
  cd /Users/nathan/Worktrees/choptuik-large-d/repro
  nice -n 10 /Users/nathan/Source/venv-repro/bin/python -u -B solver/newmath/restart_harmonics.py compare 2 --solver=$E --start=$R/s2_N${N}_dd.npz --csv > $R/compare2_N${N}_dd.log 2>&1
  echo "compare2_N${N}_dd exit $?" >> $R/done.txt
done
echo qn done >> $R/done.txt
