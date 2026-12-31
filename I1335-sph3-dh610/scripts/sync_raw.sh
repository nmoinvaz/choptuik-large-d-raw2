#!/bin/bash
# copies small outputs into the raw folder of the push worktree, commits and pushes (no deletions, no force)
. /home/nathan/Source/out-sph3b/scripts/env.sh
P=/home/nathan/Worktrees/choptuik-large-d-raw2/sph3b-push; F=$P/I1335-sph3-dh610
mkdir -p $F/dh170 $F/r3 $F/scripts
cp -n $S/README_raw.md $F/README.md 2>/dev/null
cp $S/forecast.md $S/in/bg_sha256.txt $F/
cp $S/scripts/*.sh $F/scripts/
rsync -a --exclude='*.npz' --exclude='bg/' $S/r3/ $F/r3/
rsync -a --exclude='*.npz' --exclude='*.rts' $S/in/sph3/ $F/dh170/
[ -f $S/REPORT.md ] && cp $S/REPORT.md $F/
cd $P && python3 make_index.py >/dev/null && git add I1335-sph3-dh610 INDEX.md && git commit -q -m "I1335-sph3-dh610: ${1:-outputs so far}" && git pull -q --rebase origin main && git push -q origin HEAD:main; git log --oneline -1
