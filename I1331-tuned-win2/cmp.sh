# usage: bash cmp.sh  (x0 = 1.00 against 1.15 at the same times, K = 1024 and 512)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
for K in ${KS:-1024 512}; do
  for x in 1.15 1.00; do
    CMPK=$K timeout 1800 $NB endcmp.py $x 0.00018611251768261333 x0pick/K${K}_x$x.npz ${TIMES:-0.55 0.59 0.593 0.5942 0.59435} > x0pick/K${K}_x$x.log 2>&1 &
  done
done
wait
tail -n 1 x0pick/K*_x*.log
