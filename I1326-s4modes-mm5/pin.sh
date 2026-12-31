#!/bin/bash
# the first zero: nine determinants at 0.6302 to 0.6310, the rate from them, then Newton from two random vectors at that rate
cd ~/Source/out-s4modes; export VECLIB_MAXIMUM_THREADS=1; X=~/Source/out-low4/rtl10; PY=~/Source/venv-1336dd/bin/python
sc() { RAYON_NUM_THREADS=3 nice -n 10 $X modes s4_M64.rts --scan=$1,$2,3 > scan64_g$3.log 2>&1; echo "scan g$3 rc $? $(date -u +%H:%M)" >> rcg.txt; }
sc 0.6302 0.6304 1 & sc 0.6305 0.6307 2 & sc 0.6308 0.6310 3 & wait
cat scan64_g1.log scan64_g2.log scan64_g3.log > scan64_g.log
$PY -B pin.py scan64_g.log g > pin.log 2>&1; echo "pin rc $?" >> rcg.txt; $PY -B pin.py scan64_g.log g --plant >> pin.log 2>&1; echo "plant rc $?" >> rcg.txt
one() { RAYON_NUM_THREADS=4 nice -n 10 $X modes s4_M64.rts --vectors=v_g$1.bin --refine=4 --out=r_g$1.bin > refine_g$1.log 2>&1; echo "refine g$1 rc $? $(date -u +%H:%M)" >> rcg.txt; }
one 2 & one 3 & wait; date -u +%H:%M > endg
