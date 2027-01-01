# D = 12, the other sign of eps, J = 60, as the runs of out-aim12: sh d12neg.sh MODE
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune.py
name=s2_m${1}_em1e-3
args="border --refs=C:/Users/nathan/Source/out-aim12/refs/refs_J80.npz --J=60 --name=$name --mode=$1 --eps=-1e-3"
nice -n 10 $P -B -W ignore -u $T $args --out=d12neg_f > d12neg_f_$name.log 2>&1 || { echo "$name float failed $(date -u +%H:%M)"; exit 1; }
mid=$($P -I -B -c "import json,sys; print(json.load(open(sys.argv[1]))['lo'])" d12neg_f/$name/border.json | tr -d '\r')
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T $args --out=d12neg --dd --mid=$mid --width=3e-8 --tol=1e-22 > d12neg_$name.log 2>&1
echo "$name exit $? $(date -u +%H:%M)"
