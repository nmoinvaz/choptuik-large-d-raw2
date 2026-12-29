cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 4500000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
MF=solver/inner_conv/mode_finite.py
wait-arriba pid 59601
echo "sol3 continue 1 done $(date -u +%H:%M:%S)" >> $O/logs/lane2.log
nice -n 19 $PY $MF continue $O/states3/s3_D40_M33_J60_a0.08.txt --J=60 --steps=34,28 --out=$O/states3 > $O/logs/cont3b.log 2>&1
echo "sol3 continue 2 exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane2.log
nice -n 19 $PY $MF continue $HOME/Source/out-chaind/fm/I1326-finite-modes/states/s2_D55_M33_J60_a0.08.txt --J=60 --steps=46.1451,35,28,20 --out=$O/states2 > $O/logs/cont2.log 2>&1
echo "sol2 continue exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane2.log
nice -n 19 $PY $MF batch $O/states3 $O --solutions=3 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=44,40,28 >> $O/logs/batch3.log 2>&1
echo "sol3 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane2.log
nice -n 19 $PY $MF batch $O/states2 $O --solutions=2 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 >> $O/logs/batch2.log 2>&1
echo "sol2 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane2.log
