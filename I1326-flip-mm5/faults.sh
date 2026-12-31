#!/bin/bash
# every planted fault of reversal.py on the final table; run from the worktree root, logs into $1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=/Users/nathan/Source/venv-1326k/bin/python
D=($(cat /Users/nathan/Source/out-flip/dirs.head.txt))
run() { name=$1; shift; nice -n 10 $P solver/newmath/reversal.py "$@" > $OUT/$name.log 2>&1; echo "$name exit $?: $(grep -v '^/Users' $OUT/$name.log | tail -1 | cut -c1-150)"; }
OUT=$1
for m in s_n s_n2 reverse; do run limit_$m limit --mutate=$m; done
for m in s_n s_n2 swap; do run inside_$m inside "${D[@]}" --mutate=$m; done
for m in eq s_n; do run cone_$m cone "${D[@]}" --mutate=$m; done
run counts_s_n counts --mutate=s_n
run collapse_planted collapse --mutate=planted; run collapse_planted_k collapse --mutate=planted_k
run agree_M agree "${D[@]}" --mutate=M
for m in planted planted_off; do run center_$m center "${D[@]}" --mutate=$m; done
for m in planted shift sign; do run midwait_$m midwait "${D[@]}" --mutate=$m; done
run plot_move plot --check --mutate=move
run planted_s_n planted --mutate=s_n; run planted_offset planted --mutate=offset
for m in s_n law coef; do run exact_$m exact --mutate=$m; done
for m in s_n const frw brady horizon; do run family_$m family --mutate=$m; done
echo FAULTS-DONE
