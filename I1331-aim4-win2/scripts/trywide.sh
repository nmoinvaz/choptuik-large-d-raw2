cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() {  # K J mode eps name sol
    nice -n 10 $P -B -W ignore -u wide.py "$@" > f3_$5.log 2>&1
    echo "$5 exit $?"
}
run 2 160 3 1e-4 K2_J160_m3 2 &
run 2 240 3 1e-4 K2_J240_m3 2 &
run 2 240 2 1e-5 K2_J240_m2 2 &
run 3 240 3 1e-4 K3_J240_m3 2 &
run 2 160 1 0 K2_J160_s1 1 &
run 2 240 1 0 K2_J240_s1 1 &
wait
