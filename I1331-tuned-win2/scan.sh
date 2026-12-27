# usage: bash scan.sh SOL PAIR  (coarse scan of p at K = 256 to find a bracket)
export PYTHONIOENCODING=utf-8 OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
PS=${PS:--0.1 -0.03 -0.01 -0.003 0 0.003 0.01 0.03 0.1}
PS=${PS:--0.1 -0.03 -0.01 -0.003 0 0.003 0.01 0.03 0.1}
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
mkdir -p scan
for p in $PS; do
  timeout 1200 $NB $S run --data=st/s$1_K256.npz --p=$p --pair=$2 --zeros=30 --out=scan/s$1$2_$p.npz > scan/s$1$2_$p.log 2>&1 &
done
wait
for p in $PS; do
  echo "p=$p $(grep -o '"outcome": "[a-z]*"\|"t_end": [0-9.]*\|"zeros": [0-9]*\|"max_mu": [0-9.]*\|"end": [0-9.]*\|"wall": [0-9.]*' scan/s$1$2_$p.log | tr '\n' ' ')"
done
