#!/bin/sh
# copy scripts, logs and states into the raw-data worktree and push them
set -e
R=/Users/nathan/Worktrees/choptuik-large-d-raw2/low5
F=$R/I1326-low5-mm5
cd /Users/nathan/Source/out-low5
mkdir -p $F
cp conv.sh solve.sh rtm.sh rtf.sh rtc.sh rtc2.sh drive.sh drive2sh.sh chain.sh chain2p.sh chain3.sh walk128.sh walk2.sh pred/try.sh fine128.sh adopt3.py adopt_two.py second6.sh second6b.sh second6c.sh d6.sh resolve.sh clean.sh two.sh ratfit.py subsets.py pred95.py kick.sh second128.sh second.sh second.py fit.py raw.sh forecast.md adopt.py adopt2.py adopt128.py compare.py roundtrip.txt $F/
cp fc/fc.py fc/fc.txt $F/
for d in r[0-9]* walk kick resolve fine clean two96 two128 controls; do [ -d $d ] || continue; mkdir -p $F/$d; (cd $d && find . -type f ! -name '*.new' | cpio -pdm $F/$d 2>/dev/null); done
(cd in && shasum -a 256 *.npz) > $F/inputs.sha256
cd $R
python3 make_index.py
git add I1326-low5-mm5 INDEX.md
git commit -qm "I1326-low5-mm5: $1"
git pull -q --rebase
git push -q origin HEAD:main
git log --oneline -1
