#!/bin/sh
# conv.sh OUT M NODES NPZ...: log-grid states of in/ to OUT/start_<D>.rts on M points
cd /Users/nathan/Source/out-low5 || exit 2
export PYTHONPATH=/Users/nathan/Worktrees/choptuik-large-d/low5/solver/rt:/Users/nathan/Worktrees/choptuik-large-d/low5/solver/inner_conv OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
out=$1 M=$2 nodes=$3
shift 3
bad=0
for f in "$@"; do
  D=$(basename "$f" | sed 's/^p5_D\([0-9.]*\)_.*/\1/')
  nice -n 10 /usr/bin/time -l /Users/nathan/Source/venv-1336dd/bin/python log_to_rt.py "$f" "$out/start_$D.rts" --M="$M" --nodes="$nodes" > "$out/start_$D.log" 2>&1 || bad=1
  echo "D $D: $(grep -E 'Delta [0-9]|harmonics to|FAIL' "$out/start_$D.log" | tr '\n' ' ')"
  grep -E "maximum resident" "$out/start_$D.log"
done
exit $bad
