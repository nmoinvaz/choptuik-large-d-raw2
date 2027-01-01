# s4merge.sh: solution 4 from D 5.39 to 8 into merged/: two grids at each D (~/Source/out-s4flow) and one moved start at D 6.35
O=/Users/nathan/Source/out-flow6; S=/Users/nathan/Source/out-s4flow
for f in $S/log/*_G1.log; do
  d=$(basename $f _G1.log)
  cp $f $O/merged/logs/s4_${d}_G1_rt.log
  cp $S/log/${d}_G2.log $O/merged/logs/s4_${d}_G2_G1.log
  cp $S/g2_$d.txt $O/merged/sol/g2_$d.txt
  cp $S/g2_$d.txt $O/merged/sol/s4_${d}_G2.txt
done
cp $O/s4/logs/s4_6.35_G2_hup.log $O/merged/logs/
echo "solution 4 D: $(ls $O/merged/logs/s4_*_G1_rt.log | wc -l)"
