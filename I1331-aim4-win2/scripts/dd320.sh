# double-double J = 320 on the wide domain: sh dd320.sh NAME MODE EPS MID MARGIN CUT WIDTH
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
mkdir -p r6
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T border --refs=refs240/refs_J240.npz --J=320 --name=$1 --sol=2 --mode=$2 --eps=$3 --margin=$5 --cut=$6 --out=r6 --dd --mid=$4 --width=$7 --tol=1e-28 > r6_$1.log 2>&1
echo "$1 exit $? $(date -u +%H:%M)"
