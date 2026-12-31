#!/bin/bash
# copy this run's files into its raw folder, commit and push
O=/Users/nathan/Source/out-count4; W=/Users/nathan/Worktrees/choptuik-large-d-raw2/count4; F=$W/I1331-count4-mm5
mkdir -p $F/r1 $F/s1 $F/k
cp $O/forecast.md $O/in.sha256 $O/*.sh $O/*.py $F/
cp $O/r1/*.log $O/r1/status.txt $F/r1/
cp $O/k/*.log $F/k/
for f in $O/s1/*.log $O/s1/status.txt; do cp $f $F/s1/; done
cd $W && python3 make_index.py && git add I1331-count4-mm5 INDEX.md && git commit -q -m "I1331-count4-mm5: ${1:-more of the count}" && git pull -q --rebase && git push -q origin HEAD:main && git log --oneline -1
