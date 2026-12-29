cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 4500000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
MF=solver/inner_conv/mode_finite.py
wait-arriba pid 76793
echo "sol3 continue 37-28 ended $(date -u +%H:%M:%S)" >> $O/logs/lane4.log
nice -n 19 $PY $MF batch $O/states3 $O --solutions=3 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=28 >> $O/logs/batch3d.log 2>&1
echo "sol3 batch 28 exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane4.log
if $PY solver/newmath/chain_finite.py show $O 2>/dev/null | grep -E "^ +3 +28 +A" | grep -qE "\([0-9.]+, 0\.0[0-9]{4,}[1-9]?, 0\.[0-9]*[1-9][0-9]*\)  \("; then :; fi
$PY solver/newmath/chain_finite.py show $O | grep -E "^ +3 +28 +A" >> $O/logs/lane4.log
nice -n 19 $PY $MF continue $O/states3/s3_D28_M33_J60_a0.08.txt --J=60 --it=25 --steps=26,24 --out=$O/states3 > $O/logs/cont3d.log 2>&1
echo "sol3 continue 26,24 exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane4.log
nice -n 19 $PY $MF batch $O/states3 $O --solutions=3 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=26,24,31,34,37 >> $O/logs/batch3e.log 2>&1
echo "sol3 batch 26,24,31,34,37 exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane4.log
nice -n 19 $PY $MF batch $O/states3 $O --solutions=3 --JA=60 --MA=33 --JB=60 --MB=29 --noC --walkA=0.25,0.125 --only=48,52 >> $O/logs/batch3f.log 2>&1
echo "sol3 batch 48,52 exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane4.log
