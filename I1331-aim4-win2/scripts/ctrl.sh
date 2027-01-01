# controls from the start n_m2e3: sh ctrl.sh NAME EXTRA...
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=D:/choptuik-lowd28/venv/Scripts/python.exe
T=D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py
name=$1; shift
args="border --refs=refs240/refs_J240.npz --margin=1 --J=160 --name=$name --sol=2 --mode=2 --eps=-1e-3 $*"
nice -n 10 $P -B -W ignore -u $T $args --out=f8 --mid=-1.1475181563e-05 --width=1e-9 > f8_$name.log 2>&1 || { echo "$name float: exit 1 $(date -u +%H:%M)"; exit 1; }
mid=$($P -I -B -c "import json,sys; print(json.load(open(sys.argv[1]))['lo'])" f8/$name/border.json)
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 $P -B -W ignore -u $T $args --out=r3 --dd --mid=$mid --width=1e-13 --tol=1e-28 > r3_$name.log 2>&1
echo "$name exit $? $(date -u +%H:%M)"
