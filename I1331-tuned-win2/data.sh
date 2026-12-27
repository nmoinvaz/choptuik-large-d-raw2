# usage: bash data.sh  (the unperturbed slices of solutions 1 and 2 at D 12 on the start grids K = 256..2048)
export PYTHONIOENCODING=utf-8 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd /d/choptuik-1331control-out/tuned
PY=C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_tuned.py
for K in 256 512 1024 2048; do
  timeout 900 $PY $S data --state=st/s1_D12_M25_J130_a0.07.npz --like=st/like.npz --K=$K --out=st/s1_K$K.npz > st/s1_K$K.log 2>&1 &
  timeout 900 $PY $S data --state=st/s2_D12.npz --like=st/like.npz --K=$K --out=st/s2_K$K.npz > st/s2_K$K.log 2>&1 &
done
wait
cat st/s*_K*.log
