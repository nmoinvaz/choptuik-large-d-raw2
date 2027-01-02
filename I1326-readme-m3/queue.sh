# sh queue.sh K... : each solution's start solved with the period moved by +0.1 % and -0.1 %
F=/Users/nathan/Worktrees/choptuik-large-d/readme/solver/newmath/flow_period/target/release/flow_period
export RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1
for k in "$@"; do
  D=$(grep -m1 "^$k," /Users/nathan/Worktrees/choptuik-large-d/readme/paper/family/anc/solution_harmonics.csv | cut -d, -f2)
  for name in up dn; do
    dh=$(python3 -c "print(('' if '$name'=='up' else '-') + format($D/2000, '.12f'))")
    echo "== solution $k $name dh=$dh start $(date -u '+%H:%M:%S')"
    nice -n 10 $F solve start$k.txt sol${k}_$name.txt dh=$dh > solve${k}_$name.log 2>&1
    echo "== solution $k $name exit $? end $(date -u '+%H:%M:%S')"
  done
done
echo queue done
