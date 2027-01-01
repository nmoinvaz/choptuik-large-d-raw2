cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() {  # margin K J mode eps name sol
    m=$1; shift
    MARGIN=$m OUT=f6 nice -n 10 $P -B -W ignore -u wide.py "$@" > f6_$5.log 2>&1
    echo "$5 exit $?"
}
run 1 1 160 3 -1e-4 n_m3_1e-4 2 &
run 1 1 160 3 -1e-6 n_m3_1e-6 2 &
run 1 1 160 2 -1e-5 n_m2_1e-5 2 &
run 1 1 160 2 -1e-7 n_m2_1e-7 2 &
run 1.5 2 160 3 -1e-4 n15_m3_1e-4 2 &
run 1.5 2 160 2 -1e-5 n15_m2_1e-5 2 &
wait
