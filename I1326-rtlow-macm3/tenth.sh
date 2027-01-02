#!/bin/bash
# tenth.sh: solution 2 on 192 points from D 3.0001 on down to 3.00003 (states of ninth.sh)
cd ~/Source/out-rt || exit 1; F=qm/t/quick/rtshoot
s=$(ls -t e192/*.rts | grep -v last | head -5); for f in $s; do sed -n 2p $f | cut -c1-60; done; r=$(for f in $s; do echo $f; done | tail -r)
export RAYON_NUM_THREADS=3 VECLIB_MAXIMUM_THREADS=1; nice -n 14 $F walk f192 $r --var=eps --to=3.00003 --step=0.0003 --max_step=0.0005 --min_step=0.00003 --order=4 --top=1e-6 --Ms=192; echo "n10 rc $?"
