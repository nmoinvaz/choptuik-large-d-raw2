cd /home/nathan/Worktrees/choptuik-large-d/existrev
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
for m in none sign semi; do
  nice -n 10 /home/nathan/Source/venv-1326k/bin/python solver/rt/exrev_tail.py --k 401 --n 460 --dt 0.0051 --mutate=$m > /home/nathan/Source/out-existrev/r1/tail5_$m.log 2>&1
  echo "$m exit $?" >> /home/nathan/Source/out-existrev/r1/mut5.log
done
