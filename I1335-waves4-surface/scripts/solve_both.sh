#!/bin/sh
# usage: solve_both.sh   solution 4 at D 4.18 and then 4.35 on 4 threads; each state's sample goes to the head of the queue
O=C:/Users/nathan/Source/out-waves4
for v in "4.18 3600 2048" "4.35 2400 1536"; do
  set -- $v
  sh $O/solve_t4.sh $1 4
  [ -s $O/st/s4_D$1.rts ] && echo "sh $O/job.sh 49_sample_s4_D$1 waves_higher.py sample $O/st/s4_D$1.rts --out=$O/bg --Nq=$2 --Nt=$3" > $O/queue2/53_sample_s4_D$1
done
echo "both done $(date -u '+%H:%M:%S')"
