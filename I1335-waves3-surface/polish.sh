#!/bin/sh
# usage: polish.sh D NAME   solution 3 at D: Newton on the stored state in/s3rt/NAME.rts, then its sample
export RAYON_NUM_THREADS=1
O=C:/Users/nathan/Source/out-waves3
cd $O/s3polish && nice -n 10 $O/bin/rtshoot.exe newton $O/in/s3rt/$2.rts s3_D$1.rts > newton_$1.log 2>&1
echo "newton exit $? $(grep -E '^(SOLVED|NOT)' newton_$1.log | tail -1 | cut -c1-160)"
sh $O/job.sh sample_s3_D$1 sample $O/s3polish/s3_D$1.rts --out=$O/bg --Nq=2400 --Nt=1024
