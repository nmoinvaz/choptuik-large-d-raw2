#!/bin/bash
# copies this task's runs into its raw folder; the papers read for it stay out
set -e
O=D:/choptuik-scalarw-out
R=D:/choptuik-scalarw-raw2/I1335-scalarw-win2
mkdir -p $R/run $R/parts $R/void/r4 $R/void/r4_only $R/void/r3_xmin01 $R/void/stopped $R/void/trend_m3 $R/early/r1 $R/early/r2 $R/finals/r5 $R/finals/r7 $R/queue
cp $O/forecast.md $R/
cp $O/*.py $O/*.sh $O/priority.txt $R/run/
cp $O/parts/*.csv $O/parts/*.log $R/parts/
cp $O/r4_void/* $R/void/r4/
cp $O/r4/*.log $R/void/r4_only/
cp $O/r4/m1_l2_D3.85.csv $R/void/r4_only/
cp $O/r3_void_xmin01/* $R/void/r3_xmin01/
cp $O/void_r6/* $R/void/stopped/
cp $O/r4_trend/* $R/void/trend_m3/
cp $O/r1/* $R/early/r1/
cp $O/r2/* $R/early/r2/
cp $O/r5/* $R/finals/r5/
cp $O/r7/* $R/finals/r7/
cp $O/*.log $O/r6/runner*.log $O/r6/m3.log $O/r6/finals_*.log $R/queue/
