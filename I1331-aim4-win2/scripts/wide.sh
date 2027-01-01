# data to 1.75 light cones and cuts twice as wide: float64 border, then double-double from it: sh wide.sh NAME J MODE EPS
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
args="border --refs=refs240/refs_J240.npz --margin=$5 --cut=1.1 --J=$2 --name=$1 --sol=2 --mode=$3 --eps=$4"
nice -n 10 $P -B -W ignore -u $T $args --out=f13 --mid=0 --width=1e-3 > f13_$1.log 2>&1 || { echo "$1 float failed $(date -u +%H:%M)"; exit 1; }
mid=$($P -I -B -c "import json,sys; print(json.load(open(sys.argv[1]))['lo'])" f13/$1/border.json)
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T $args --out=r3 --dd --mid=$mid --width=1e-12 --tol=1e-28 > r3_$1.log 2>&1
echo "$1 exit $? $(date -u +%H:%M)"
