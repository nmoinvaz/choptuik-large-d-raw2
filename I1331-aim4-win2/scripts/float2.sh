# float64 borders with the frame as committed, one process each
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
run() {  # name J sol mode eps
    nice -n 10 $P -B -W ignore -u $T border --refs=refs240/refs_J240.npz --margin=1 --J=$2 --name=$1 --sol=$3 --mode=$4 --eps=$5 --out=f7 --mid=0 --width=1e-6 > f7_$1.log 2>&1
    echo "$1 exit $?"
}
run p_m2_J160 160 2 2 1e-5 &
run n_m2_J160 160 2 2 -1e-5 &
run p_m3_J160 160 2 3 1e-4 &
run n_m3_J160 160 2 3 -1e-4 &
run p_m2e3_J160 160 2 2 1e-3 &
run n_m2e3_J160 160 2 2 -1e-3 &
run n_m3_J240 240 2 3 -1e-4 &
wait
