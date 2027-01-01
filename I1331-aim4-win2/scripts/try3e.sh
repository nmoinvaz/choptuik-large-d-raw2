cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() { nice -n 10 $P -B -W ignore -u s3c.py "$@" > f11_$4.log 2>&1; echo "$4 exit $?"; }
run 240 1 5 k5h1_J240 &
run 240 2 5 k5h2_J240 &
run 320 1 5 k5h1_J320 &
run 320 2 5 k5h2_J320 &
wait
