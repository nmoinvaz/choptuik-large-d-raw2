#!/bin/bash
# usage: run_ctl.sh RUN KIND   (KIND: good|shift|coupling|wrongl)  solution 1, D 3.5, l = 2, as in notes/NONSPHERICAL_SECOND.md section 2
. /home/nathan/Source/out-sph3b/scripts/env.sh
R=$S/$1; mkdir -p $R/ctl; cd $W
B=$S/in/sph2/I1335-sph2-dh170/r2/bg/lowDmac15_D3.5000_M160_o96_nq400
case $2 in
 good)     N=$B.npz;       A="" ;;
 shift)    N=${B}_shift.npz; A="" ;;
 coupling) N=$B.npz;       A="--mutate=coupling" ;;
 wrongl)   N=$B.npz;       A="--wrongl=1" ;;
esac
nice -n 10 $PY nonspherical_second.py sw rates $N 2 --refine=0 --checks=0 $A --csv=$R/ctl/ctl_$2.csv > $R/ctl/ctl_$2.log 2>&1
echo "exit $?" >> $R/ctl/ctl_$2.log
nice -n 10 $PY nonspherical_second.py score $R/ctl/ctl_$2.csv --table=$W/scalar_waves_rates.csv --D=3.5 --l=2 > $R/ctl/score_$2.log 2>&1
echo "exit $?" >> $R/ctl/score_$2.log
