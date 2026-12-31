#!/bin/bash
# copy the outputs worth keeping into the push worktree of the raw repository and push (never pulls into the shared clone)
set -e
O=/home/nathan/Source/out-raymax
W=/home/nathan/Source/choptuik-large-d-raw2-raymax
F=$W/I1335-raymax-dh370
mkdir -p $F
cd $O
for d in s2 d1 n4 c1 d4 m1 m2 m3 m4 ctl r1 r2 r3; do
  [ -d $d ] || continue
  rsync -a --prune-empty-dirs --max-size=20m --exclude='*void*' --exclude='work*/d_*.csv' --exclude='work*/d_*.txt' --exclude='cwork/*.csv' --exclude='cwork/*.txt' \
    --include='*/' --include='*.rays' --include='*.sh' --include='*.log' --include='*.txt' --include='*.jsonl' --include='*.csv' --include='*.json' --include='*.diff' --exclude='*' $d $F/ 2>&1 | tail -2
done
rsync -a forecast.md rawpush.sh $F/ 
rsync -a nc/*.diff nc/*.sha256 nc/README* $F/nc/ 2>/dev/null || true
cd $W
git status --short | head -3
