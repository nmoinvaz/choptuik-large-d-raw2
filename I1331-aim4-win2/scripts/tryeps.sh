cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
run() {  # name mode eps
    nice -n 10 $P -B -W ignore -u $T border --refs=refs240/refs_J240.npz --margin=1 --J=160 --name=$1 --sol=2 --mode=$2 --eps=$3 --out=f2 --mid=0 --width=1e-6 > f2_$1.log 2>&1
    echo "$1 exit $?"
}
run m2_1e-5 2 1e-5 &
run m2_1e-6 2 1e-6 &
run m2_1e-7 2 1e-7 &
run m3_1e-4 3 1e-4 &
run m3_1e-5 3 1e-5 &
run m3_1e-6 3 1e-6 &
wait
