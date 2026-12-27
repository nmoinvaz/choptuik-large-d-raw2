# usage: bash labels.sh  (the planted race's four shallow runs with and without the change, and candidates for a run
# that crosses shallow and then deep)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 NUMBA_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
run() {  # out x0 p [mutate]
  timeout 1800 $NB $S run --data=st/s1_K512.npz --x0=$2 --p=$3 --zeros=40 ${4:+--mutate=$4} --out=$1.npz > $1.log 2>&1 &
}
for p in -0.009966666666666667 -0.009833333333333333 -0.009766666666666667 -0.009633333333333332; do
  run labels/on_$p 1.075 $p
  run labels/off_$p 1.075 $p shallow
done
run labels/deep_-0.2 1.05 -0.2
run labels/deepoff_-0.2 1.05 -0.2 shallow
wait
for f in labels/*.log; do
  echo "$f $(grep -o '"outcome": "[^"]*"' $f) $(grep -o '"why": "[^"]*"' $f) $(grep -o '"shallow": [^,]*\|"deep_mu": [^,]*\|"t_end": [^,]*\|"shallow_t": [^,]*\|"halt_depth": [^,]*' $f | tr '\n' ' ')"
done
