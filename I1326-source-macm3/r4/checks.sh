#!/bin/sh
cd /Users/nathan/Worktrees/choptuik-large-d/source/solver/inner_conv || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
py=/Users/nathan/Source/venv-1328s4/bin/python
out=/Users/nathan/Source/out-source/r4
run() {
    name=$1
    shift
    nice -n 10 $py source_inner.py "$@" > $out/$name.log 2>&1
    echo "$name exit $?" >> $out/exits.log
}
# three lanes, one thread each
(run check_plain --check; run check_flow --check --mutate=flow; run check_center --check --mutate=center; run check_turn --check --mutate=turn) &
(run check_phase --check --mutate=phase; run check_noshift --check --mutate=noshift; run check_odd --check --mutate=odd) &
(run check_nologs --check --mutate=nologs; run check_exponent --check --mutate=exponent; run check_quad --check --mutate=quad; run check_figure --check --mutate=figure) &
wait
echo done >> $out/exits.log
