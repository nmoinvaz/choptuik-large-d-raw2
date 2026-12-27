# usage: bash bisect2.sh E LO HI  (the second test of solution 2: h = 1/1024, pair a, to the last digit of p)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s2_K1024_a_E$1
timeout 14400 $NB $S bisect --data=st/s2_K1024.npz --E=$1 --lo=$2 --hi=$3 --pair=a --procs=11 --tol=0 --dir=$D > $D.log 2>&1
echo "exit $? $(date -u '+%H:%M:%S')"; tail -n 4 $D.log | cut -c1-300
