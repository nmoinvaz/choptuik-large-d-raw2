cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 12000000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
wait-arriba pid 61930
echo "sol4 M33 continue ended $(date -u +%H:%M:%S)" >> $O/logs/lane1b.log
nice -n 19 $PY solver/inner_conv/mode_finite.py continue $O/states4/s4_D55.0142_M41_J170_a0.07.txt --J=100 --steps=50,45,40,35 --out=$O/states4b > $O/logs/cont4b.log 2>&1
echo "sol4 M41 continue exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane1b.log
nice -n 19 $PY solver/inner_conv/mode_finite.py batch $O/states4b $O --solutions=4 --JA=100 --MA=21 --JB=100 --MB=25 --noC --walkA=0.25,0.125 --only=45,35,50,40 >> $O/logs/batch4b.log 2>&1
echo "sol4 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane1b.log
