#!/bin/bash
# usage: push_raw2.sh "message" -- copy the new outputs into folder I1326-walk2-dh170 of a separate worktree of the second raw repository, index, commit, rebase, push
F=I1326-walk2-dh170; O=/home/nathan/Source/out-1326walk2; WT=/home/nathan/Source/choptuik-large-d-raw2-push
cd $WT || exit 9
git fetch -q origin && git checkout -q --detach origin/main || exit 9
mkdir -p $F/st $F/run $F/ctl
cat > $F/README.md <<R
# $F: raw output of solutions 7 to 11 walked below their lowest D with log_chain.py (#1326)

Machine: dh170-fedora (i7-7700, 6 threads per solve). Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code: branch wip/i1326-walk2 of choptuik-large-d. st/ holds the states (npz) and the points files of each walk, run/ the logs, ctl/ the control at D 12.2,
forecast.md the forecasts written before each solve and their misses, and the scripts (walk.sh, solve9.sh, back.sh, fc.py, plan.py, mergerows.py) the commands.
R
rsync -a --exclude='tmp*' --exclude='s[0-9]*_D*.txt' --exclude='md-107a-site' --exclude='__pycache__' --include='*/' --include='*.jsonl' --include='*.log' --include='*.sh' --include='*.md' --include='*.py' --include='*.txt' --exclude='*' $O/ $F/ 
(cd $O && find st ctl -name '*.npz' -newer $O/env.sh -print0 | rsync -a --from0 --files-from=- $O/ $WT/$F/)
find $F -type f -size +90M | grep . && { echo "file over 90 MB"; exit 7; }
python3 make_index.py && git add $F INDEX.md && git commit -q -m "$F: ${1:-update}" || exit 0
git pull -q --rebase origin main 2>&1 | tail -1
git push -q origin HEAD:refs/heads/main 2>&1 | tail -2
git log --oneline -1
