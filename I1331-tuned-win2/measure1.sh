# usage: bash measure1.sh  (the two solutions with nothing added, one echo past the first zero: the largest 2m/r)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p measure
for sol in 1 2; do
  for K in 512 1024; do
    timeout 3000 $NB $S run --data=st/s${sol}_K$K.npz --p=0 --E=0 --zeros=3 --chunk=1 --out=measure/free_s${sol}_K$K.npz > measure/free_s${sol}_K$K.log 2>&1 &
  done
done
wait
grep -h "^{" measure/free_*.log | cut -c1-600
