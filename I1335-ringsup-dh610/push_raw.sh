#!/bin/bash
# copy the outputs into the raw-data repository's folder, index, commit, push
set -e
R=~/Source/choptuik-large-d-raw2-push; F=I1335-ringsup-dh610; O=~/Source/out-ringsup
cd $R && git fetch -q origin && git checkout -q --detach origin/main
mkdir -p $F
cp -r $O/csv $F/ && cp $O/*.log $O/*.sh $O/*.txt $O/forecast.md $F/ 2>/dev/null || true
cp $O/README_raw.md $F/README.md
find $F -type f -size +90M
python3 make_index.py
git add $F INDEX.md && git commit -q -m "$F: ring scans, turns, caught and polish CSVs of solutions 1 to 6" || true
git pull -q --rebase origin main 2>/dev/null || git rebase -q origin/main
git push -q origin HEAD:main && git log --oneline | head -1
