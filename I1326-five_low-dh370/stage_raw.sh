#!/bin/bash
# stage_raw.sh   copies this folder's outputs into the raw-data worktree and pushes them (never forced)
set -e
src=/home/nathan/Source/out-five_low
wt=/home/nathan/Source/rawpush.five_low
dst=$wt/I1326-five_low-dh370
mkdir -p $dst
cd $src
rsync -a --exclude 'merged_*' --exclude 'r1' --exclude 'r2' --exclude 'in' --exclude '*.bak.csv' \
  logs sol met parts forecast.md REPORT.md walk.sh rings_run.sh accept.sh guess_check.sh stage_raw.sh rings_raw.csv flow_rings.csv flow_period.csv.orig $dst/ 2>/dev/null || true
cd $wt
if [ -n "$(find $dst -type f | sed 's|.*/||' | tr A-Z a-z | sort | uniq -d)" ]; then echo "case collision"; exit 1; fi
find $dst -type f -size +90M
python3 make_index.py
git add I1326-five_low-dh370 INDEX.md
git commit -q -m "I1326-five_low-dh370: ${1:-solution 5 below D 4, its light rings and where they end}"
git pull -q --rebase
git push -q origin HEAD:main
git log --oneline | head -n 1
