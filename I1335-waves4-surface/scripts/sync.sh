# copy the logs, rates and spectra into the raw folder and push it
O=C:/Users/nathan/Source/out-waves4; W=C:/Users/nathan/Worktrees/choptuik-large-d-raw2/I1335-waves4-surface; F=$W/I1335-waves4-surface
mkdir -p $F/logs $F/rw $F/spec $F/scripts
cp $O/logs/*.log $F/logs/; cp $O/rw/*.csv $F/rw/ 2>/dev/null; cp $O/spec/*.csv $F/spec/ 2>/dev/null; cp $O/forecast.md $F/
cp $O/*.sh $O/peak.py $O/xmiss.py $O/xring.py $F/scripts/
cd $W && PYTHONUTF8=1 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe make_index.py > /dev/null && git add I1335-waves4-surface INDEX.md && { git diff --cached --quiet || git commit -qm "I1335-waves4-surface: ${1:-logs and rates}"; } && git pull -q --rebase origin main && git push -q origin HEAD:main && git log --oneline -1
