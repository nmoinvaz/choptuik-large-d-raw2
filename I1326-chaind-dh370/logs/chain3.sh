cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 4500000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
wait-arriba pid 59601
nice -n 19 $HOME/Source/venv-1326k/bin/python solver/inner_conv/mode_finite.py batch $O/states3 $O --solutions=3 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=52,48,44,40 >> $O/logs/batch3.log 2>&1
