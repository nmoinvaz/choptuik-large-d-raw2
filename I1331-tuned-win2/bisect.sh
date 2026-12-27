# usage: bash bisect.sh SOL K PAIR LO HI  (bisect p for solution SOL on the grid h = 1/K with the pair PAIR)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p bis
timeout 7200 $NB $S bisect --data=st/s$1_K$2.npz --lo=$4 --hi=$5 --pair=$3 --procs=11 --dir=bis/s$1_K$2_$3 > bis/s$1_K$2_$3.log 2>&1
echo "exit $? $(date -u '+%H:%M:%S')"; tail -n 4 bis/s$1_K$2_$3.log | cut -c1-300
