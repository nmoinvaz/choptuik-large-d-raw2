# usage: bash x0b.sh X0 P...  (solution 1, K = 512: how runs end with the end started at X0)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
x=$1
shift
for p in "$@"; do
  timeout 1800 $NB $S run --data=st/s1_K512.npz --p=$p --zeros=40 --x0=$x --out=x0/x${x}_p$p.npz > x0/x${x}_p$p.log 2>&1 &
done
wait
for p in "$@"; do f=x0/x${x}_p$p.log; echo "x0 $x p $p: $(grep -o '"outcome": "[^"]*"' $f) $(grep -o '"why": "[^"]*"' $f) $(grep -o '"t_end": [^,]*\|"zeros": [^,]*\|"deep_mu": [^,]*' $f | tr '\n' ' ')"; done
