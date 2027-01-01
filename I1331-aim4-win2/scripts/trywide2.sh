cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
rm_unused=
run() {  # K J mode eps name sol
    nice -n 10 $P -B -W ignore -u wide.py "$@" > f4_$5.log 2>&1
    echo "$5 exit $?"
}
run 1 160 3 1e-4 K1_J160_m3 2 &
run 2 160 3 1e-4 K2_J160_m3 2 &
run 1 240 3 1e-4 K1_J240_m3 2 &
run 2 240 3 1e-4 K2_J240_m3 2 &
run 1 160 2 1e-5 K1_J160_m2 2 &
run 2 240 2 1e-5 K2_J240_m2 2 &
run 2 240 2 1e-3 K2_J240_m2e3 2 &
wait
