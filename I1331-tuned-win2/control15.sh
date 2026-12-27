# usage: bash control15.sh  (solution 1's bisection at step .15, K = 512, pair a, and its verdict)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s1_K512_a_cfl0.15
timeout 4200 $NB $S bisect --data=st/s1_K512.npz --lo=-0.02 --hi=0 --pair=a --cfl=0.15 --procs=11 --dir=$D > $D.log 2>&1
echo "bisect exit $? $(date -u '+%H:%M:%S')"
timeout 600 $NB $S analyze $D >> $D.log 2>&1
echo "analyze exit $? $(date -u '+%H:%M:%S')"
