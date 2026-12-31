#!/bin/bash
# the zero inside a small circle and its vector: det M and M^-1 V on the circle (Beyn), then Newton steps on the zero
# usage: vec.sh STATE_NAME FOLDER TAG re im radius points columns
cd /Users/nathan/Source/out-count4 || exit 2
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1
W=/Users/nathan/Worktrees/choptuik-large-d/count4; P=/Users/nathan/Source/venv-1336dd/bin/python
s=$1 d=$2 t=$3
echo "start $t $s at $4 $5 r $6 n $7 k $8 $(date -u '+%F %H:%M:%S')" >> $d/status.txt
/usr/bin/time -l -o $d/$t.time nice -n 10 ./in/rtl10 modes in/$s.rts --beyn=$4,$5,$6,$6,$7,$8 --out=$d/$t.beyn > $d/$t.log 2> $d/$t.err
echo "beyn $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
$P -B $W/solver/rt/rt_shoot_modes.py zeros in/$s.rts $d/$t.beyn --out=$d/$t.start > $d/$t.zeros 2>&1
echo "zeros $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
/usr/bin/time -l -o $d/$t.rtime nice -n 10 ./in/rtl10 modes in/$s.rts --vectors=$d/$t.start --refine=2 --out=$d/$t.vec > $d/$t.refine 2> $d/$t.rerr
echo "done $t rc $? $(date -u '+%F %H:%M:%S')" >> $d/status.txt
