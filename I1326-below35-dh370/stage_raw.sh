#!/bin/bash
# stage_raw.sh [MESSAGE]   copies this folder's outputs into the raw-data worktree and pushes them (never forced)
set -e
src=/home/nathan/Source/out-below35
wt=/home/nathan/Source/rawpush.below35
dst=$wt/I1326-below35-dh370
mkdir -p $dst
cd $src
rsync -a logs sol forecast.md lanes.sh solve.sh walk4.sh walk5.sh collect.sh results.csv NEXT.md stage_raw.sh README.md REPORT.md $dst/ 2>/dev/null || true
mv $dst/logs/done.txt $dst/done_below35.txt 2>/dev/null || true
cd $wt
fd -t f -S +90M . $dst
python3 make_index.py
git add I1326-below35-dh370 INDEX.md
git commit -q -m "I1326-below35-dh370: ${1:-starts below D 3.5, solutions 4 and 5 at D 3.45 and 3.4}"
git pull -q --rebase
git push -q origin HEAD:main
git log --oneline | head -n 1
