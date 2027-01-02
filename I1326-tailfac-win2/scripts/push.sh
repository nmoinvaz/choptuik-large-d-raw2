#!/bin/sh
# push.sh MESSAGE: publish.py, the index, a commit of the raw folder and a push
cd C:/Users/nathan/Source/out-tailfac
venv/Scripts/python.exe publish.py || exit 1
cd raw2
venv=../venv/Scripts/python.exe
$venv make_index.py || exit 1
git add I1326-tailfac-win2 INDEX.md && git commit -qm "I1326-tailfac-win2: $1" && git pull -q --rebase origin main && git push -q origin HEAD:main
echo "push $? $(git log --oneline -1)"
