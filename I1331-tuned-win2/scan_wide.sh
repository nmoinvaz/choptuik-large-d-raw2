# usage: bash scan_wide.sh K E LO HI TAG  (solution 2, pair a: 17 values of p from LO to HI)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=$5
mkdir -p $D
timeout 3600 $NB $S scan --data=st/s2_K$1.npz --E=$2 --lo=$3 --hi=$4 --n=17 --pair=a --procs=11 --dir=$D > $D/scan.log 2>&1
echo "exit $? $(date -u '+%H:%M:%S')"; grep -v "^{" $D/scan.log | cut -c1-600
