#!/bin/bash
# stage_raw.sh   copies this folder's outputs into the raw-data worktree and pushes them (never forced)
set -e
src=/home/nathan/Source/out-five_max
wt=/home/nathan/Source/rawpush.five_max
dst=$wt/I1326-five_max-dh370
mkdir -p $dst
cd $src
rsync -a logs sol acc35 forecast.md notes_running.txt run.sh walk.sh stage_raw.sh README.md REPORT.md $dst/ 2>/dev/null || true
rsync -a n0study35 $dst/ --exclude sol
mv $dst/logs/done.txt $dst/done_five_max.txt 2>/dev/null || true
mv $dst/logs/build.log $dst/build_five_max.log 2>/dev/null || true
cd $wt
if [ -n "$(fd -t f -H . -E .git | sed 's|.*/||' | tr A-Z a-z | sort | uniq -d)" ]; then echo "basename repeats (existing ones allowed)"; fi
fd -t f -S +90M . $dst
python3 make_index.py
git add I1326-five_max-dh370 INDEX.md
git commit -q -m "I1326-five_max-dh370: ${1:-solution 5 at D 3.5 by n0, the drift, the walk below 3.5}"
git pull -q --rebase
git push -q origin HEAD:main
git log --oneline | head -n 1
