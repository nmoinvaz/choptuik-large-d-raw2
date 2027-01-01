#!/bin/bash
# sync_raw.sh: copy the run folders into the raw-data push worktree, commit and push (from its root)
set -e
R=/home/nathan/Source/out-flow67
W=/home/nathan/Worktrees/choptuik-large-d-raw2/flow67-push
F=$W/I1326-flow67-dh610
mkdir -p $F/scripts
for d in r1 r2 r3 r4 r5 r6 r7 r8 r9; do [ -d $R/$d ] && rsync -a --exclude='*.rts' $R/$d/ $F/$d/; done
cp $R/forecast.md $F/
cp $R/prog/runs.csv $F/runs.csv
cp $R/prog/{st3,cond,spec4,forecast67,dss,st2}.py $R/prog/{mk_start,solve67,sync_raw}.sh $F/scripts/
cd $W
git fetch -q origin && git rebase -q origin/main
python3 make_index.py
git add I1326-flow67-dh610 INDEX.md
git commit -q -m "I1326-flow67-dh610: ${1:-update}" || true
git push -q origin HEAD:main
git log --oneline -1
