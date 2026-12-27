# usage: bash push_raw.sh  (rebase on the others' commits and push, up to three times)
cd /d/choptuik-large-d-raw2
for k in 1 2 3; do
  if ! git pull -q --rebase; then
    PYTHONIOENCODING=utf-8 C:/Users/nathan/Source/venv-forms-rate/Scripts/python.exe make_index.py > /dev/null && git add INDEX.md && GIT_EDITOR=true git rebase --continue
  fi
  if timeout 1800 git push -q; then echo "pushed on try $k"; break; fi
  echo "try $k rejected"
done
git log --oneline -1
git status -sb | head -1
