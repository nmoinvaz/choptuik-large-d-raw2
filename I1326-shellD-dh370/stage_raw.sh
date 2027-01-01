#!/bin/bash
# stage_raw.sh   copies this folder's outputs into the raw-data worktree and pushes them (never forced)
set -e
src=/home/nathan/Source/out-shellD
wt=/home/nathan/Source/rawpush.shellD
dst=$wt/I1326-shellD-dh370
mkdir -p $dst/tab
cd $src
rsync -a logs rows frac forecast.md states.txt inputs_sha.txt tables.sh rows.sh stage_raw.sh README.md REPORT.md $dst/ 2>/dev/null || true
cp tab/s5_3.5_G2w10.npz $dst/tab/
cd $wt
if [ -n "$(find $dst -type f | sed 's|.*/||' | tr A-Z a-z | sort | uniq -d)" ]; then echo "case collision"; exit 1; fi
find $dst -type f -size +90M
python3 make_index.py
git add I1326-shellD-dh370 INDEX.md
git commit -q -m "I1326-shellD-dh370: ${1:-the reversal shell of solutions 3 to 6 at D 3.5 to 7}"
git pull -q --rebase
git push -q origin HEAD:main
git log --oneline | head -n 1
