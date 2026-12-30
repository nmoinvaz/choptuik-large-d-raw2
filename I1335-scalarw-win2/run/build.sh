#!/bin/bash
# the parts that go into the tables, gathered into parts/, and every tracked CSV made from them and from the final runs
set -e
O=D:/choptuik-scalarw-out
N=D:/choptuik-scalarw/solver/newmath
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
mkdir -p $O/parts
for f in $O/r4/m[12]_*.csv; do
    case $f in *m1_l2_D3.85.csv) continue ;; esac      # that run began on the M = 64 state; its M = 96 part is in r6
    cp $f $O/parts/
    cp ${f%.csv}.log $O/parts/
done
for f in $O/r6/m[123]_*.csv; do
    case $f in *m1_l8_D3.55*) continue ;; esac
    cp $f $O/parts/
    cp ${f%.csv}.log $O/parts/
done
# l = 8 at D = 3.55: the run on spacing 0.0085 is the part; the checked run on 0.01, where one constraint is over the bar, is kept beside it
cp $O/r6/m1_l8_D3.55_fine.csv $O/parts/m1_l8_D3.55.csv
cp $O/r6/m1_l8_D3.55_fine.log $O/parts/m1_l8_D3.55.log
if [ -f $O/r6/m1_l8_D3.55.csv ]; then cp $O/r6/m1_l8_D3.55.csv $O/parts/check_l8_D3.55_h0.01.csv; fi
cp $O/r6/m1_l8_D3.55.log $O/parts/check_l8_D3.55_h0.01.log
cd $N
$P scalar_waves.py merge $O/parts/m1_*.csv --csv=scalar_waves_rates.csv
$P scalar_waves.py merge $O/parts/m2_*.csv --csv=scalar_waves_m2.csv
if ls $O/parts/m3_*.csv >/dev/null 2>&1; then $P scalar_waves.py merge $O/parts/m3_*.csv --csv=scalar_waves_m3.csv; fi
$P scalar_waves.py cross m1=scalar_waves_rates.csv m2=scalar_waves_m2.csv --csv=scalar_waves_cross.csv
$P scalar_waves.py merge $O/r5/planted_D6.csv $O/r5/planted_D5.csv $O/r5/planted_D4.csv --csv=scalar_waves_planted.csv
