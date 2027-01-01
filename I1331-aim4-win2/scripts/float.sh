# float64 borders, one process each: sh float.sh
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
run() {  # name J sol mode eps
    nice -n 10 $P -B -W ignore -u $T border --refs=refs240/refs_J240.npz --margin=1 --J=$2 --name=$1 --sol=$3 --mode=$4 --eps=$5 --out=r1 --mid=0 --width=1e-4 > r1_$1.log 2>&1
    echo "$1 exit $?"
}
run s2_m2_e1e-3_J160 160 2 2 1e-3 &
run s2_m3_e1e-3_J160 160 2 3 1e-3 &
run s2_m2_e1e-3_J240 240 2 2 1e-3 &
run s2_m3_e1e-3_J240 240 2 3 1e-3 &
run s1_m1_e1e-3_J160 160 1 1 1e-3 &
run s1_e0_J240 240 1 1 0 &
wait
