cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() { nice -n 10 $P -B -W ignore -u s3b.py "$@" > f10_$4.log 2>&1; echo "$4 exit $?"; }
run 240 1.8 1 h1_J240 &
run 320 1.8 1 h1_J320 &
wait
