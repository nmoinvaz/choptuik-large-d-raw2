cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() {  # margin K J mode eps name sol
    m=$1; shift
    MARGIN=$m nice -n 10 $P -B -W ignore -u wide.py "$@" > f5_$5.log 2>&1
    echo "$5 exit $?"
}
run 1.7 2 160 3 1e-4 g17K2_m3 2 &
run 1.7 3 160 3 1e-4 g17K3_m3 2 &
run 1.7 2 240 3 1e-4 g17K2_J240_m3 2 &
run 1.7 2 160 2 1e-5 g17K2_m2 2 &
run 1.5 2 160 3 1e-4 g15K2_m3 2 &
run 1.7 4 240 3 1e-4 g17K4_J240_m3 2 &
wait
