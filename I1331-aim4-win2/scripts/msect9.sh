# double-double J = 320, the bisection side by side: sh msect.sh NAME MODE EPS CUT PROCS DEPTH LO HI
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib
D:/choptuik-lowd28/venv/Scripts/python.exe -B -W ignore -u msect.py D:/Worktrees/choptuik-large-d/aim4/solver/matter \
    --refs=refs240/refs_J240.npz --name=$1 --out=r9 --J=320 --sol=2 --mode=$2 --eps=$3 --margin=1.75 --cut=$4 --dd --cache=r6/cache \
    --tol=1e-31 --procs=$5 --depth=$6 --lo=$7 --hi=$8 --until=$(date -u -d '2027-01-02 04:30' +%s) >> r9_$1.log 2>&1
echo "$1 exit $? $(date -u +%H:%M)" >> r9_$1.log
