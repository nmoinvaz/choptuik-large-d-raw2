#!/bin/bash
# the floor at solution 100 (6 words, then 8 from the 6-word state) and at solution 50 (4 words)
cd /Users/nathan/Source/out-k500/floor || exit 1
ulimit -t $((4 * 3 * 3600))
run() { # n words in out steps
  echo "== n $1 words $2 from $(basename $3) steps $5 $(date -u '+%H:%M:%S')"
  LADDER_WORDS=$2 nice -n 10 ../bin/ladder_wide $3 $4 0 0 4 $5 1e-20
  echo "== exit $?"
}
run 50 4,2 ../up/n50_M49.txt s50_4.txt 1
run 100 6,4 ../up/n100_M73.txt s100_6.txt 4
run 100 8,4 s100_6.txt s100_8.txt 4
