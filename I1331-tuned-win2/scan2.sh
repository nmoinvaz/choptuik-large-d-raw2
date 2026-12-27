# usage: bash scan2.sh E  (solution 2, h = 1/1024, pair a: 17 values of p from -0.008 to 0.008)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s2_K1024_a_E$1
mkdir -p $D
timeout 14400 $NB $S scan --data=st/s2_K1024.npz --E=$1 --lo=-0.008 --hi=0.008 --n=17 --pair=a --procs=11 --dir=$D > $D/scan.log 2>&1
echo "exit $? $(date -u '+%H:%M:%S')"; grep -v "^{" $D/scan.log | cut -c1-600
