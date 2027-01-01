# the raw folder from this output folder: sh collect.sh DEST
cd C:/Users/nathan/Source/out-aim4
D=$1
mkdir -p $D/refs $D/runs $D/float $D/plus $D/d12 $D/solution3 $D/void $D/scripts
cp refs240/refs_J240.npz refs/refs_J160.npz $D/refs/
cp -r final/. $D/runs/
cp -r f8/. f13/. $D/float/; cp f8_*.log f13_*.log $D/float/
cp -r f7/p_* f12/. $D/plus/; cp f7_p_*.log f12_*.log plus_*.txt bis_*.txt bisd_*.txt scan_p_m2_*.txt wide_p_m2_scan.txt $D/plus/ 2>/dev/null
mkdir -p $D/d12/d12neg; cp -r d12neg/s2_* $D/d12/d12neg/; cp -r d12neg_f d12negtab $D/d12/; cp d12neg*.log d12negtab.log d12read.py d12soon.log d12ctrl.log $D/d12/
cp -r f9 f10 f11 $D/solution3/; [ -d r4/s3_J320 ] && cp -r r4/s3_J320 $D/solution3/; cp f9_*.log f10_*.log f11_*.log r4_*.log $D/solution3/ 2>/dev/null
cp -r void superseded $D/void/; cp -r f1 f2 f3 f4 f5 f6 $D/void/; cp f[1-6]_*.log $D/void/
cp *.sh *.py $D/scripts/
cp check*.log ctrl160.log forecast.md $D/
find $D -type d -name cache -prune -print
