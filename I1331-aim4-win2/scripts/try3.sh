cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
run() { nice -n 10 $P -B -W ignore -u s3.py "$@" > f9_$3.log 2>&1; echo "$3 exit $?"; }
run 160 1.8 w18_J160 &
run 240 1.8 w18_J240 &
wait
