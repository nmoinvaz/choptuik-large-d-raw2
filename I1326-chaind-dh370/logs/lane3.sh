cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 4500000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
MF=solver/inner_conv/mode_finite.py
wait-arriba pid 65056
echo "lane2 ended $(date -u +%H:%M:%S)" >> $O/logs/lane3.log
nice -n 19 $PY $MF continue $O/states3/s3_D40_M33_J60_a0.08.txt --J=60 --it=25 --steps=37,34,31,28 --out=$O/states3 > $O/logs/cont3c.log 2>&1
echo "sol3 continue to 28 exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane3.log
nice -n 19 $PY $MF batch $O/states3 $O --solutions=3 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=28 >> $O/logs/batch3c.log 2>&1
echo "sol3 D 28 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane3.log
nice -n 19 $PY $MF continue $HOME/Source/out-chaind/fm/I1326-finite-modes/states/s2_D55_M33_J60_a0.08.txt --J=60 --it=25 --steps=50,46.1451,42,38,35,31,28,24,20 --out=$O/states2b > $O/logs/cont2b.log 2>&1
echo "sol2 continue exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane3.log
nice -n 19 $PY $MF batch $O/states2b $O --solutions=2 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=35,28,20 >> $O/logs/batch2b.log 2>&1
echo "sol2 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane3.log
