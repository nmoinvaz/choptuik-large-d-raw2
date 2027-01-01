#!/bin/bash
# known.sh: the start of solution 2, mode 2, eps 1e-3 on J 80 again, float64 border then double-double
cd /c/Users/nathan/Source/out-aim3 || exit 1
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONUTF8=1
P=/c/Users/nathan/Source/venv-i1326u/Scripts/python.exe
A=/c/Users/nathan/Worktrees/choptuik-large-d/aim3/solver/matter/aim_tune.py
O="--refs=in/refs12/refs_J80.npz --J=80 --out=known --sol=2 --mode=2 --eps=1e-3"
mkdir -p known
nice -n 10 $P -B $A border $O --name=s2_m2_e1e-3_f64 --width=0.003 > known/f64.log 2>&1
echo "f64 exit $? $(date -u +%H:%M)"
MID=$($P -c "import json;print(json.load(open('known/s2_m2_e1e-3_f64/border.json'))['lo'])")
nice -n 10 $P -B $A border $O --name=s2_m2_e1e-3_J80 --dd --mid=$MID --width=3e-8 --tol=1e-22 > known/dd.log 2>&1
echo "dd exit $? $(date -u +%H:%M)"
