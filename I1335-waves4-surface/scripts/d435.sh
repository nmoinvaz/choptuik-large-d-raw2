#!/bin/sh
# the sample of solution 4 at D 4.35, then l = 16 on two grids: the finer one goes to the queue, the other runs here
O=C:/Users/nathan/Source/out-waves4
sh $O/job.sh 49_sample_s4_D4.35 waves_higher.py sample $O/st/s4_D4.35.rts --out=$O/bg --Nq=2400 --Nt=1536 || exit 1
. $O/add.sh
ring 53d $O/bg/s4_D4.35_nq2400.npz 16 0.0075 0.0002 12 dxi0.0075_diss1000
n=s4_D4.35_nq2400_l16_dxi0.01_diss1000
sh $O/job.sh 53c_$n ring_waves.py rates $O/bg/s4_D4.35_nq2400.npz 16 --cfl=0.2 --dxi=0.01 --nochecks --diss=1000 --xmin=0.0002 --iters=10 --csv=$O/rw/$n.csv
