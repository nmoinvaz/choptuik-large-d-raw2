#!/bin/sh
# data checks and controls on the final script; each line of done.txt is a name and its exit code
R=/Users/nathan/Source/out-repro/run; I=/Users/nathan/Source/out-repro/in; O=$R/final2
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
cd /Users/nathan/Worktrees/choptuik-large-d/repro
run() { name=$1; shift; nice -n 10 /Users/nathan/Source/venv-repro/bin/python -u solver/newmath/restart_harmonics.py "$@" --solver=$I/expert --data=$I/solution_harmonics.csv > $O/$name.log 2>&1; echo "$name exit $?" >> $O/done.txt; }
for k in 1 2 3 4; do run data$k data $k; done
run data_sign data 2 --mutate=sign
run data_swap data 3 --mutate=swap
run solve_sign solve 2 --N=104 --mutate=sign
run solve_swap solve 3 --N=104 --mutate=swap
run solve_exp solve 3 --N=152 --residual=dd --start=$R/round2/s3_N152.npz --mutate=exp
run compare_sign compare 3 --start=$R/s3_N256_from224.npz --mutate=sign
for s in 2_N128 2_N152 3_N152 3_N200 3_N224; do run compare$s compare ${s%_*} --start=$R/s$s.npz; done
run compare3_N256 compare 3 --start=$R/s3_N256_from224.npz
