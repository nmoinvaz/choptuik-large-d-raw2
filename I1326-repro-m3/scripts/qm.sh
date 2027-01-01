#!/bin/sh
# solution 2 on finer grids, then the functions against the file
R=/Users/nathan/Source/out-repro/run; E=/Users/nathan/Source/out-repro/in/expert
export OPENBLAS_NUM_THREADS=4 OMP_NUM_THREADS=4
for N in 176 200; do
  sh $R/run.sh s2_N$N 2 $N --csv
  cd /Users/nathan/Worktrees/choptuik-large-d/repro
  nice -n 10 /Users/nathan/Source/venv-repro/bin/python -u -B solver/newmath/restart_harmonics.py compare 2 --solver=$E --start=$R/s2_N$N.npz --csv > $R/compare2_N$N.log 2>&1
  echo "compare2_N$N exit $?" >> $R/done.txt
done
echo qm2 done >> $R/done.txt
