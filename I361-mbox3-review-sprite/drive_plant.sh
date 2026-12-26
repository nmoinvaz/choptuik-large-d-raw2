#!/bin/bash
cd ~/wmbox3rev/solver/inner_conv; P=~/venv/bin/python; B=~/inmb3; D=~/outmbox3rev/plant/drive; rm -rf $D 2>/dev/null; mkdir -p $D
nice -n 10 $P mode_drive.py test; echo "test rc=$?"; nice -n 10 $P mode_drive.py test --mutate=old; echo "test --mutate=old rc=$?"
cp $B/lines/mode_box.py $D/mode_box.py
for f in mm5_b1_m01_3.jsonl mm5_b1_m01_3_k001.jsonl mm5_b1_m01_3_k002.jsonl mm5_b1_m01_3_k003.jsonl mm5_b1_m01_3_k004.jsonl mm5_b1_m01_3_k005.jsonl; do cp $B/lines/b1/$f $D/$f; done
plan(){ nice -n 10 $P mode_drive.py $B/center/f2b1.npz 72 31 --re=-0.1 --from=2.74 --to=3.35 --r=0.02 --rmax=0.13 --M2=91 --dm=26 --program=$D/mode_box.py --plan=1 --out=$D/mm5_b1_m01_3 2>&1 | tail -1 | cut -c1-300; echo "rc=${PIPESTATUS[0]}"; }
echo "== clean"; plan
echo "== a b2 record appended to _k005"; cp $D/mm5_b1_m01_3_k005.jsonl $D/k5.bak; head -1 $B/lines/b2/mm5_b2_m01_4b_k001.jsonl >> $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== a record with a wrong fields hash"; sed -i '1s/3808a4806e6a/deadbeef0000/' $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== a record with M2 71"; sed -i '1s/"M2": 91/"M2": 71/' $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== a record with J 60"; sed -i '1s/"J": 72/"J": 60/' $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== a record with another code"; sed -i '1s/c69e7c2db6dc/c69e7c2db6dd/' $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== a record with N1 60 (not in own)"; sed -i '1s/"N1": 90/"N1": 60/' $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== a record with another box string (not in own)"; sed -i '1s/radius 2e-14/radius 1e-15/' $D/mm5_b1_m01_3_k005.jsonl; plan; cp $D/k5.bak $D/mm5_b1_m01_3_k005.jsonl
echo "== drop the last disc: plan should reopen at its start"; : > $D/mm5_b1_m01_3_k005.jsonl; plan
