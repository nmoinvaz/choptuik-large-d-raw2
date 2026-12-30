cd /home/nathan/Source/out-cutpick
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1336dd/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py
nice -n 10 $PY $S run s1_c_2.txt 0 --in=in/cone --cone=cone_s1_c_2_r3.json --floor=1 --dd=1 --aim=2 --ushift=0 --end=14 --maxn=60000 > r22/shift0_dd.log 2>&1
