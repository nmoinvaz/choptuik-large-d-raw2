# copy the logs, rates and rings into the raw folder and push it
O=C:/Users/nathan/Source/out-waves56; W=C:/Users/nathan/Worktrees/choptuik-large-d-raw2/I1335-waves56-surface; F=$W/I1335-waves56-surface
mkdir -p $F/logs $F/rw $F/diag $F/rings $F/st $F/scripts
cp $O/logs/*.log $F/logs/; cp $O/rw/*.csv $F/rw/; cp $O/diag/*.csv $F/diag/; cp $O/rings/*.csv $F/rings/; cp $O/st/s5_4.55.txt $O/st/start_s5_4.55.txt $F/st/; cp $O/forecast.md $F/
cp $O/*.sh $O/*.py $F/scripts/
cd $W && PYTHONUTF8=1 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe make_index.py > /dev/null && git add I1335-waves56-surface INDEX.md && { git diff --cached --quiet || git commit -qm "I1335-waves56-surface: ${1:-logs and rates}"; } && git pull -q --rebase origin main && git push -q origin HEAD:main && git log --oneline -1
