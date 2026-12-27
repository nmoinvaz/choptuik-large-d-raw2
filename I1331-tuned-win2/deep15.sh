# usage: bash deep15.sh  (solution 2 at step .15: the change of label narrowed to 1e-12, the analysis, and the distances
# of the two runs beside it; stops by itself after 50 minutes, with bisect.json written after each round)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
D=bis/s2_K1024_a_E1e-5_cfl0.15
read LO HI < <($NB -c "import json; b=json.load(open('$D/bisect.json')); print(repr(b['lo']), repr(b['hi']))")
cp $D/bisect.json $D/bisect_1e-8.json
cp $D/analysis.json $D/analysis_1e-8.json
timeout 3000 $NB $S bisect --data=st/s2_K1024.npz --lo=$LO --hi=$HI --E=1e-5 --cfl=0.15 --tol=1e-12 --procs=11 --dir=$D > $D.deep.log 2>&1
echo "bisect exit $? $(date -u '+%H:%M:%S')"
timeout 900 $NB $S analyze $D >> $D.deep.log 2>&1
echo "analyze exit $? $(date -u '+%H:%M:%S')"
for k in lo hi; do
  P=$($NB -c "import json; print(repr(json.load(open('$D/bisect.json'))['$k']))")
  timeout 900 $PY $S dist --s1=st/s1_D12_M25_J130_a0.07.npz --s2=st/s2_D12.npz --like=st/like.npz $D/run_$P.npz >> $D.deep.log 2>&1
  echo "dist $k exit $? $(date -u '+%H:%M:%S')"
done
