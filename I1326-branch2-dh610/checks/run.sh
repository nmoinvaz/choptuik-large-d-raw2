#!/bin/bash
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=$HOME/.local/bin:$PATH
R=/home/nathan/Source/out-branch2; W=/home/nathan/Worktrees/choptuik-large-d/branch2/solver/inner_conv; PY=/home/nathan/Source/venv-1326n/bin/python; cd $W
T=$R/r5/tr13_30.npz; S=$R/r3/ser17.npz; J=$R/r2/ser_M25_J120.json; ES=-0.0449,-0.02,-0.01,0.02
run() { n=$1; shift; "$@" > $R/r17/$n.log 2>&1; echo "$n exit $?" >> $R/r17/exits.txt; }
: > $R/r17/exits.txt
run check_pole nice -n 10 $PY second_branch.py check_pole $T --M=13 --J=30 --a=0.1 --k=12
run check_pole_blind nice -n 10 $PY second_branch.py check_pole $T --M=13 --J=30 --a=0.1 --k=12 --mutate=blind
run check_series nice -n 10 $PY second_branch.py check_series $J --lo=30 --hi=70 --p=8
run check_series_blind nice -n 10 $PY second_branch.py check_series $J --lo=30 --hi=70 --p=8 --mutate=blind
run controls nice -n 10 $PY second_branch.py controls $T
run controls_flip nice -n 10 $PY second_branch.py controls $T --mutate=flip
run controls_accept nice -n 10 $PY second_branch.py controls $T --mutate=accept
run check_step1 nice -n 10 $PY second_branch.py check_step1 $S --M=13 --J=30 --nt=30 --es=$ES
run check_step1_kinetic nice -n 10 $PY second_branch.py check_step1 $S --M=13 --J=30 --nt=30 --es=$ES --mutate=kinetic
run plot_check $PY plot_second_branch.py --check
run plot_drop $PY plot_second_branch.py --mutate=drop
run check_resonance $PY second_branch.py check_resonance $R/r15/resonance.csv
run check_resonance_smooth $PY second_branch.py check_resonance $R/r15/resonance.csv --mutate=smooth
echo done >> $R/r17/exits.txt
