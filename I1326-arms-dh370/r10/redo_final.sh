#!/bin/bash
# usage: WT=--wterms=ladder_arms_zero.csv redo_final.sh PASS   (rereads every stored tangent log with the omega terms; slopes from data/ladder_arms_zero.csv)
cd /home/nathan/Worktrees/choptuik-large-d/arms/solver/inner_conv || exit 1
P=/home/nathan/Source/venv-exb/bin/python; S=/home/nathan/Source/out-arms; export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
while read n state log; do
  $P arms_apart.py $n $S/$state --log=$S/$log $WT --write | head -1 | cut -c1-110
done <<LIST
8 in/states/a/t3/n8.txt r2/n8_tangent.log
8 r3/n8_M25J120.txt r3/n8_J120_tangent.log
8 r3/n8_M25J160.txt r3/n8_J160_tangent.log
8 r3/n8_M25J190.txt r3/n8_J190_tangent.log
8 r3/n8_M25J220.txt r3/n8_J220_tangent.log
12 in/states/up/n12.txt r2/n12_tangent.log
12 in/states/up/n12_Jup.txt r9/n12J_tangent.log
16 in/states/a/st/n16.txt r2/n16_tangent.log
16 r5/n16_M33J215.txt r5/n16_J215_tangent.log
16 r5/n16_M33J290.txt r5/n16_J290_tangent.log
20 in/states/b/up/n20.txt r2/n20_tangent.log
20 in/states/b/up/n20_Jup.txt r9/n20J_tangent.log
28 in/states/c/up/n28_M65.txt r3/n28_tangent.log
28 in/states/c/up/n28_Jup.txt r9/n28J_tangent.log
36 in/states/d/up/n36_M65.txt r4/n36_tangent.log
36 in/states/d/up/n36_Jup.txt r7/n36J_tangent.log
45 in/states/e/up/n45_M65.txt r8/n45_tangent.log
45 in/states/e/up/n45_Jup.txt r8/n45J_tangent.log
50 in/states/f/up/n50.txt r4/n50_tangent.log
50 in/states/f/up/n50_Jup.txt r8/n50J_tangent.log
60 in/states/f/up/n60.txt r9/n60_tangent.log
60 in/states/f/up/n60_Jup.txt r9/n60J_tangent.log
75 in/states/g/up/n75_M65.txt r4/n75_tangent.log
75 in/states/g/up/n75_Jup.txt r7/n75J_tangent.log
100 in/states/h/up/n100_M89.txt r4/n100_tangent.log
LIST
[ -s $S/r7/n100J_tangent.log ] && grep -q "size_condition\|^solution" $S/r7/n100J_tangent.log && $P arms_apart.py 100 $S/in/states/h/up/n100_Jup.txt --log=$S/r7/n100J_tangent.log $WT --write | head -1 | cut -c1-110
$P arms_apart.py zero --law=A --write > $S/r10/zero_pass$1.txt
cut -d, -f1,2,9,10,11,12,13 data/ladder_arms_zero.csv
