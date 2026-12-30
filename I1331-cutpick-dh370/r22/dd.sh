cd /home/nathan/Source/out-cutpick
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
PY=/home/nathan/Source/venv-1336dd/bin/python
S=/home/nathan/Worktrees/choptuik-large-d/cutpick/solver/matter/one_strength.py
nohup setsid nice -n 10 $PY $S drift --in=in/cone --cone=cone_s1_c_2_r3.json --procs=4 --floor=1 --dd=1 > r22/drift_dd.log 2>&1 < /dev/null &
