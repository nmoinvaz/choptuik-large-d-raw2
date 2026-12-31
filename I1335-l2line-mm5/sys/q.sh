#!/bin/zsh
# q.sh TAG LIST   shoot each line "STATE RE,IM J NAME" of LIST on its own guess
cd /Users/nathan/Source/out-l2line/st
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
R=/Users/nathan/Worktrees/choptuik-large-d-raw2/l2line/I1335-l2line-mm5/shoot5
mkdir -p $R/logs
while read st guess J name; do
  nice -n 10 ~/Source/venv-1326k/bin/python -W ignore -B /Users/nathan/Worktrees/choptuik-large-d/l2line/solver/newmath/l2_line.py shoot --raw=$R --name=$name --J=$J --guess=$guess $st >> $R/logs/$1.log 2>&1
done < $2
echo "exit $?" >> $R/logs/$1.log
