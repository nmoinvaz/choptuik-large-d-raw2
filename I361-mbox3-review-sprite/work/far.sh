#!/bin/bash
# far.sh BOX: cover with a second center of the same box (the same field file and poly given as the second), then --mutate=far
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; W=~/outmbox3rev/work; B=~/inmb3; box=$1; F=$B/center/f2$box.npz; PL=$B/center/poly_$box.json
LM=$(ls $B/lines/$box/*.jsonl | grep -v p15 | tr '\n' ' '); L15=$(ls $B/lines/$box/*p15*.jsonl | tr '\n' ' ')
for re in -0.1 1.5; do if [ $re = 1.5 ]; then R=$L15; else R=$LM; fi
 for m in "" far; do a=""; [ -n "$m" ] && a="--mutate=$m"
  echo "== cover $box $re second center = same box $a"; nice -n 10 $P mode_box_review.py cover $PL $R --re=$re --fields=$F --cert=$W/cert_$box.json --fields2=$F --poly2=$PL --cert2=$W/cert_$box.json $a 2>&1 | cut -c1-250 | tail -4; echo "rc=${PIPESTATUS[0]}"
 done; done
