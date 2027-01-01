# double-double J = 240 from a float64 border found before: sh dd240.sh NAME MODE EPS MID MARGIN CUT
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T border --refs=refs240/refs_J240.npz --J=${7:-240} --name=$1 --sol=2 --mode=$2 --eps=$3 --margin=$5 --cut=$6 --out=r3 --dd --mid=$4 --width=1e-13 --tol=1e-28 > r3_$1.log 2>&1
echo "$1 exit $? $(date -u +%H:%M)"
