cd /Users/nathan/Worktrees/choptuik-large-d/source/solver/inner_conv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
run() {
    nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python source_inner.py --check $1 > /Users/nathan/Source/out-source/r2/check_$2.log 2>&1
    echo "$2 exit $?" >> /Users/nathan/Source/out-source/r2/exits.log
}
run "" plain & run --mutate=center center & run --mutate=noshift noshift & wait
run --mutate=odd odd & run --mutate=nologs nologs & run --mutate=exponent exponent & wait
run --mutate=figure figure
echo done >> /Users/nathan/Source/out-source/r2/exits.log
