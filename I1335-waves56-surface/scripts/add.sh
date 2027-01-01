#!/bin/sh
# usage: add.sh PRIORITY SOL D L DXI DISS   queue one rates run of the sample bg/sSOL_D_nq3600.npz
O=C:/Users/nathan/Source/out-waves56
name=s$2_D$3_l$4_dxi$5_diss$6
nq=4800; [ "$2" = 6 ] && nq=6400
echo "$name waves_higher.py rates $O/bg/s$2_$3_nq$nq.npz $4 --cfl=0.2 --dxi=$5 --nochecks --diss=$6 --xmin=0.0002 --iters=12 --csv=$O/rw/$name.csv" > $O/queue/$1_$name
