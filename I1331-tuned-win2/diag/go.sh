# usage: bash diag/go.sh  (the shallow runs of the planted race, taken on past the shallow crossing; not the test)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
export PYTHONPATH=D:/choptuik-1331control/solver/matter
cd /d/choptuik-1331control-out/tuned/diag
NB=D:/choptuik-1331control-venv/Scripts/python.exe
for p in -0.009966666666666667 -0.009833333333333333 -0.009766666666666667 -0.009633333333333332; do
  timeout 1800 $NB near_tuned_go.py run --data=../st/s1_K512.npz --p=$p --zeros=40 --x0=1.075 --out=go_$p.npz > go_$p.log 2>&1 &
done
wait
