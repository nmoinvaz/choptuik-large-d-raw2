# usage: bash x0.sh  (solution 1 next to its p*, the end started nearer: when does the run end, and how)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p x0
for x in 1.0 1.05 1.1; do
  timeout 1800 $NB $S run --data=st/s1_K512.npz --p=-0.009061437582616 --zeros=40 --x0=$x --out=x0/x$x.npz > x0/x$x.log 2>&1 &
done
wait
for x in 1.0 1.05 1.1; do echo "x0 $x: $(grep -o '"outcome": "[^"]*"' x0/x$x.log) $(grep -o '"why": "[^"]*"' x0/x$x.log) $(grep -o '"t_end": [^,]*\|"zeros": [^,]*\|"smin_deep": [^,]*\|"max_mu": [^,]*' x0/x$x.log | tr '\n' ' ')"; done
