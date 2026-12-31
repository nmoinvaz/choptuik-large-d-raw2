#!/bin/sh
# usage: chain_s3.sh D L RUNDIR : polish solution 3's state at D with rtshoot, sample it, run ring_waves at l = L
O=~/Source/out-waves2; D=$1; L=$2; R=$3
export RAYON_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd $O/s3polish && nice -n 10 $O/rtshoot-target/quick/rtshoot.exe newton $O/in/s3rt/$D.rts s3_D$D.rts > newton_$D.log 2>&1
echo "newton exit $? $(grep -E '^(SOLVED|NOT)' newton_$D.log | cut -c1-160)"; date -u '+%H:%M:%S'
cp s3_D$D.rts $O/s3states/s3_D$D.rts
cd ~/Worktrees/choptuik-large-d/waves2/solver/newmath
nice -n 10 ~/Source/venv-i1326u/Scripts/python.exe waves_higher.py sample $O/s3states/s3_D$D.rts --out=$O/bg/s3p --Nq=2400 --Nt=1024 > $O/bg/s3p/s3_D$D.log 2>&1
echo "exit $?" >> $O/bg/s3p/s3_D$D.log; cut -c1-500 $O/bg/s3p/s3_D$D.log
grep -q '^ok' $O/bg/s3p/s3_D$D.log && sh $O/run.sh 1 $O/$R "$O/bg/s3p/s3_D${D}_nq2400.npz $L --xmin=0.001 --cfl=0.2"
