#!/bin/bash
# copy the run folders without the matrix dumps (*.bin, ls*/ and j0/ scratch) into the raw folder
R=$HOME/Worktrees/choptuik-large-d-raw2/scan4-push/I1326-scan4-dh610
cd $HOME/Source/out-scan4 || exit 1
for d in r1 r2 r3 r4 r5 r6 d12; do
  rsync -a --exclude='*.bin' --exclude='ls[0-9]*/' --exclude='j0/' --exclude='c20/' --exclude='*_start.txt' $d/ $R/$d/
done
cp forecast.md pushcopy.sh $R/
du -sh $R
