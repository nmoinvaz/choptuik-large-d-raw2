cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PYTHONPATH=C:/Users/nathan/Source/out-aim12/pylib nice -n 10 D:/choptuik-lowd28/venv/Scripts/python.exe -B -W ignore -u D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune.py border --refs=C:/Users/nathan/Source/out-aim12/refs/refs_J80.npz --J=60 --name=s2_m1_em1e-3_wide --mode=1 --eps=-1e-3 --margin=2.2 --out=d12neg --dd --mid=0.0025775568496865537 --width=1e-12 --tol=1e-22 > d12neg_s2_m1_em1e-3_wide.log 2>&1
echo "exit $? $(date -u +%H:%M)"
