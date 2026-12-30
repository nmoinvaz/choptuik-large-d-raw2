cd /home/nathan/Source/out-cutpick
PY=/home/nathan/Source/venv-1326k/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
time nice -n 10 $PY $S run s1_c_2.txt 0 --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --aim=2 --end=12 --maxn=60000
