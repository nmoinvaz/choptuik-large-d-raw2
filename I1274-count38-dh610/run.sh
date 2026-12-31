#!/bin/bash
# solution 1 at D 3.8 on 24 points: the two boxes that together cover the whole strip of rates, as at D 3.5
cd ~/Source/out-count38; export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
(nice -n 10 ./rtshoot modes s1_D3.8_M24n.rts --box=0.05,1.1,-0.05,0.55 > box_lo.log 2>&1; echo "lo rc $? $(date -u +%H:%M)" >> rc.txt) & (nice -n 10 ./rtshoot modes s1_D3.8_M24n.rts --box=1.1,2.5,-0.05,0.55 > box_hi.log 2>&1; echo "hi rc $? $(date -u +%H:%M)" >> rc.txt) & wait; date -u +%H:%M > end
