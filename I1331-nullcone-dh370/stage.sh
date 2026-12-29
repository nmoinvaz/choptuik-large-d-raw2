#!/bin/sh
# stage.sh DEST: copies the outputs of the null-cone runs into the raw folder DEST (no work directories)
D=$1; S=$HOME/Source/out-nullcone
mkdir -p $D/scans $D/tunes_r0 $D/tunes_r4 $D/dispcheck $D/val $D/run $D/inputs
cp $S/test/*.jsonl $S/test/*.log $S/test/*.sh $D/scans/
cp $S/test/tune/*.jsonl $S/test/tune/*.log $D/tunes_r0/
cp $S/test/tune_r4/*.jsonl $S/test/tune_r4/*.log $D/tunes_r4/ 2>/dev/null
cp $S/test/dispcheck/*.jsonl $D/dispcheck/ 2>/dev/null
cp $S/val/*.jsonl $S/val/*.log $D/val/
cp -r $S/val/cres $S/val/cres40 $D/val/ 2>/dev/null
cp $S/run/* $D/run/ 2>/dev/null
cp $S/base_*.npz $S/prof_s*.npz $D/inputs/
cp $S/forecast.md $S/stage.sh $D/
