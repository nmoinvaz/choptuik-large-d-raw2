#!/bin/sh
export PATH=/opt/homebrew/bin:$HOME/.local/bin:$PATH
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1
O=/Users/nathan/Source/out-sloperev
cd /Users/nathan/Worktrees/choptuik-large-d/sloperev/solver/newmath/review/front_slope
nice -n 10 /usr/bin/time -l /Users/nathan/Source/venv-1326k/bin/python indep_a1.py $O/in/n3.txt $O/n3_indep.json --e= > $O/n3_indep.log 2>&1
echo "n3 adjoint exit $?" >> $O/exits_indep.txt
nice -n 10 /Users/nathan/Source/venv-1326k/bin/python indep_a1.py $O/in/n1.txt $O/n1_indep_noX1.json --e= --mutate=noX1 > $O/n1_indep_noX1.log 2>&1
echo "n1 adjoint noX1 exit $?" >> $O/exits_indep.txt
date -u '+done %Y-%m-%d %H:%M' >> $O/exits_indep.txt
