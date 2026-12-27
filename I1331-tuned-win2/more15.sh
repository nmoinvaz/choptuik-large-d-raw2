# usage: bash more15.sh  (solution 2 at step .15: runs on the dispersing side of p*, at the distances the black hole side
# has, and up to 3e-6)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s2_K1024_a_E1e-5_cfl0.15
PS=$($NB -c "import json; p=json.load(open('$D/analysis.json'))['pstar']; print(','.join(repr(p+d) for d in (4e-9,1e-8,1.4e-8,1.8e-8,2.2e-8,2.6e-8,3e-8,3.8e-8,6e-8,1e-7,3e-7,1e-6,3e-6)))")
cp $D/analysis.json $D/analysis_before_more.json
timeout 3600 $NB $S scan --data=st/s2_K1024.npz --ps=$PS --E=1e-5 --cfl=0.15 --procs=11 --dir=$D > $D.more.log 2>&1
echo "scan exit $? $(date -u '+%H:%M:%S')"
timeout 900 $NB $S analyze $D >> $D.more.log 2>&1
echo "analyze exit $? $(date -u '+%H:%M:%S')"
