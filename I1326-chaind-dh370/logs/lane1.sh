cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 6000000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
wait-arriba pid 61930
echo "sol4 continue done $(date -u +%H:%M:%S)" >> $O/logs/lane1.log
nice -n 19 $PY solver/inner_conv/mode_finite.py batch $O/states4 $O --solutions=4 --JA=100 --MA=21 --JB=100 --MB=25 --noC --walkA=0.25,0.125 --only=45,35,50,40 >> $O/logs/batch4.log 2>&1
echo "sol4 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane1.log
