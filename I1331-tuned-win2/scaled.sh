# usage: bash scaled.sh  (the whole slice times 0.95 and 1.05, E = 0: one must disperse)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
for f in 0.95 1.05; do
  timeout 1200 $NB $S run --data=scan/scaled_$f.npz --p=0 --E=0 --zeros=30 --out=scan/run_$f.npz > scan/run_$f.log 2>&1 &
done
wait
tail -n 3 scan/run_0.95.log scan/run_1.05.log | cut -c1-600
