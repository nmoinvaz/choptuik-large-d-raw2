# usage: bash step15.sh  (solution 2 at step .15: every p of the step .3 bisection's runs, then the change of label
# nearest p* narrowed to 1e-8, and the analysis)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s2_K1024_a_E1e-5_cfl0.15
timeout 4800 $NB $S scan --data=st/s2_K1024.npz --like=bis/s2_K1024_a_E1e-5 --E=1e-5 --cfl=0.15 --procs=11 --dir=$D > $D.log 2>&1
echo "scan exit $? $(date -u '+%H:%M:%S')"
ENDS=$($NB pick15.py $D/scan.json)
echo "ends $ENDS"
set -- $ENDS
timeout 3600 $NB $S bisect --data=st/s2_K1024.npz --lo=$1 --hi=$2 --E=1e-5 --cfl=0.15 --tol=1e-8 --procs=11 --dir=$D >> $D.log 2>&1
echo "bisect exit $? $(date -u '+%H:%M:%S')"
timeout 900 $NB $S analyze $D >> $D.log 2>&1
echo "analyze exit $? $(date -u '+%H:%M:%S')"
