# the double-double half of dd.sh, from the float64 border already in f8: sh dd2.sh NAME J SOL MODE EPS
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
mode=$4; [ "$5" = 0 ] && mode=1
args="border --refs=refs240/refs_J240.npz --margin=1 --J=$2 --name=$1 --sol=$3 --mode=$mode --eps=$5"
mid=$($P -I -B -c "import json,sys; print(json.load(open(sys.argv[1]))['lo'])" f8/$1/border.json)
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T $args --out=r3 --dd --mid=$mid --width=1e-14 --tol=1e-28 > r3_$1.log 2>&1
echo "$1 exit $? $(date -u +%H:%M)"
