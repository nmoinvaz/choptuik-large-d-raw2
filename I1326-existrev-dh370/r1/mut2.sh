cd /home/nathan/Worktrees/choptuik-large-d/existrev
for m in sign semi; do
  nice -n 10 /home/nathan/Source/venv-1326k/bin/python solver/rt/exrev_tail.py --k 401 --n 460 --dt 0.0102 --mutate=$m > /home/nathan/Source/out-existrev/r1/tail_mut_$m.log 2>&1
  echo "$m exit $?" >> /home/nathan/Source/out-existrev/r1/mut2.log
done
