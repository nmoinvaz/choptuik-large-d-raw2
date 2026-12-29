cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 16000000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
PY=$HOME/Source/venv-1326k/bin/python
MF=solver/inner_conv/mode_finite.py
for sd in "3 39.11 33 29" "3 32.5204 33 29" "3 27.8642 33 29" "3 24.4812 33 29" "4 45.6005 33 29" "4 38.9488 33 29" "4 34.116 33 29" "2 28.5071 33 29" "2 23.8003 33 29" "2 20.4744 33 29"; do set -- $sd
  nice -n 19 $PY $MF batch $O/acc $O --solutions=$1 --JA=100 --MA=$3 --JB=120 --MB=$4 --noC --walkA=0.25,0.125 --only=$2 >> $O/logs/batch_acc.log 2>&1
  echo "sol $1 D $2 batch exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane6.log
done
