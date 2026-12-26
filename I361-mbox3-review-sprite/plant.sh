#!/bin/bash
# plants records among b1's line -0.1 and runs mode_path.py; prints exit code and last line
cd ~/wmbox3rev/solver/inner_conv || exit 1
P=~/venv/bin/python; B=~/inmb3; O=~/outmbox3rev/plant
L=$(ls $B/lines/b1/*.jsonl | grep -v p15 | tr '\n' ' ')
F=$B/center/f2b1.npz
run(){ name=$1; shift; out=$(nice -n 10 $P mode_path.py $F "$@" --re=-0.1 2>&1 | tail -1 | cut -c1-230); echo "$name: rc=$? :: $out"; }
runrc(){ name=$1; shift; nice -n 10 $P mode_path.py $F "$@" --re=-0.1 > $O/last.txt 2>&1; rc=$?; echo "$name: rc=$rc :: $(tail -1 $O/last.txt | cut -c1-250)"; }
# 1. b2 record
head -1 $B/lines/b2/mm5_b2_m01_4b_k001.jsonl > $O/b2one.jsonl
runrc "P1 one b2 record among b1" $L $O/b2one.jsonl
# 2. one wrong field hash (any record, not the only one with the right hash)
f=$B/lines/b1/mm5_b1_m01_4.jsonl
sed '1s/3808a4806e6a/deadbeef0000/' $f > $O/wronghash1.jsonl
runrc "P2 one record with a wrong fields hash (replaces mm5_b1_m01_4 file)" $(echo $L | sed "s#$f##") $O/wronghash1.jsonl
# 3. all records but one with a wrong field hash
for g in $L; do sed 's/3808a4806e6a/deadbeef0000/' $g > $O/wh_$(basename $g); done
cp $f $O/keep_$(basename $f)
runrc "P3 every file wrong hash except mm5_b1_m01_4" $(ls $O/wh_*.jsonl | grep -v mm5_b1_m01_4) $f
# 4. wrong code, J, M2, radius in box string on one file
sed 's/c69e7c2db6dc/000000000000/; s/"J": 72/"J": 30/; s/"M2": 91/"M2": 11/; s/radius 2e-14/radius 1e-15/' $f > $O/oddmeta.jsonl
runrc "P4 file with other code, J 30, M2 11, radius 1e-15 in its box string" $(echo $L | sed "s#$f##") $O/oddmeta.jsonl
# 5. radius larger than 0.13: doctored r
~/venv/bin/python - <<'PY'
import json,os
O=os.path.expanduser("~/outmbox3rev/plant")
f=os.path.expanduser("~/inmb3/lines/b1/mm5_b1_m01_4.jsonl")
R=[json.loads(l) for l in open(f)]
R[3]["r"]=0.19
open(O+"/bigr.jsonl","w").write("".join(json.dumps(v)+"\n" for v in R))
PY
runrc "P5 one record with r 0.19 (above the 0.13 the aliasing weight 1.3 covers)" $(echo $L | sed "s#$f##") $O/bigr.jsonl
