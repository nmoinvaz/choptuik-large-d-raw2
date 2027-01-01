cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() { nice -n 10 $P -B -W ignore -u s3b.py "$@" > f10_$4.log 2>&1; echo "$4 exit $?"; }
run 240 1.8 1 g1_J240 &
run 240 1.8 2 g2_J240 &
run 240 1.8 3 g3_J240 &
wait
