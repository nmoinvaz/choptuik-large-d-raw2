#!/bin/bash
# one Newton step at each size, to find the rounding floor: floor.sh N STATE
cd /Users/nathan/Source/out-k500/floor || exit 1
ulimit -t $((4 * 3 * 3600))
N=$1 S=$2
run() { # words in out steps
  echo "== n $N words $1 from $(basename $2) steps $4 $(date -u '+%H:%M:%S')"
  LADDER_WORDS=$1 nice -n 10 ../bin/ladder_wide $2 $3 0 0 4 $4 1e-20
  echo "== exit $?"
}
run 4,3 $S s${N}_4.txt 1
run 6,4 $S s${N}_6.txt 4
run 6,4 s${N}_6.txt s${N}_6b.txt 1
run 8,4 s${N}_6.txt s${N}_8.txt 4
run 8,4 s${N}_8.txt s${N}_8b.txt 1
