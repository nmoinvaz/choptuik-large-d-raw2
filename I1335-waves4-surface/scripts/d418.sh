#!/bin/sh
# the sample of solution 4 at D 4.18, then l = 32 on two grids: the finer one goes to the queue, the other runs here
O=C:/Users/nathan/Source/out-waves4
sh $O/job.sh 49_sample_s4_D4.18 waves_higher.py sample $O/st/s4_D4.18.rts --out=$O/bg --Nq=3600 --Nt=2048 || exit 1
. $O/add.sh
ring 53b $O/bg/s4_D4.18_nq3600.npz 32 0.006 0.0002 10 dxi0.006_diss1000
n=s4_D4.18_nq3600_l32_dxi0.0089_diss1000
sh $O/job.sh 53a_$n ring_waves.py rates $O/bg/s4_D4.18_nq3600.npz 32 --cfl=0.2 --dxi=0.0089 --nochecks --diss=1000 --xmin=0.0002 --iters=12 --csv=$O/rw/$n.csv
