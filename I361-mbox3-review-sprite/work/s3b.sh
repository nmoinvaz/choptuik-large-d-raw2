#!/bin/bash
# s3b.sh BOX LO HI: kbound, tails and the cover of the reviewer, both lines, with mutations
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; W=~/outmbox3rev/work; B=~/inmb3; box=$1; lo=$2; hi=$3
LM=$(ls $B/lines/$box/*.jsonl | grep -v p15 | tr '\n' ' '); L15=$(ls $B/lines/$box/*p15*.jsonl | tr '\n' ' ')
run(){ echo "== $* ($(date -u +%H:%M:%S))"; nice -n 10 "$@" 2>&1 | cut -c1-300 | tail -${TAILN:-6}; echo "rc=${PIPESTATUS[0]}"; }
F=$B/center/f2$box.npz
run $P mode_box2_check.py kbound $F $LM $L15
run $P mode_box2_check.py kbound $F $LM $L15 --mutate=low
run $P mode_box2_check.py kbound $F $LM $L15 --mutate=w
run $P mode_box2_check.py tails $F $LM $L15 --terms=run
run $P mode_box2_check.py tails $F $LM $L15 --terms=5
for re in -0.1 1.5; do
  if [ $re = 1.5 ]; then R=$L15; else R=$LM; fi
  TAILN=4 run $P mode_box_review.py cover $B/center/poly_$box.json $R --re=$re --fields=$F --cert=$W/cert_$box.json
  TAILN=4 run $P mode_box_review.py cover $B/center/poly_$box.json $R --re=$re --fields=$F --cert=$W/cert_$box.json --mutate=drop
  other=b2; [ $box = b2 ] && other=b1
  TAILN=4 run $P mode_box_review.py cover $B/center/poly_$box.json $R --re=$re --fields=$F --cert=$W/cert_$box.json --fields2=$B/center/f2$other.npz --poly2=$B/center/poly_$other.json --cert2=$W/cert_$other.json
  TAILN=4 run $P mode_box_review.py cover $B/center/poly_$box.json $R --re=$re --fields=$F --cert=$W/cert_$box.json --fields2=$B/center/f2$other.npz --poly2=$B/center/poly_$other.json --cert2=$W/cert_$other.json --mutate=far
done
echo done
