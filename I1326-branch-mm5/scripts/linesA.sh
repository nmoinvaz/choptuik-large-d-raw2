export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1
P=/Users/nathan/Source/venv-1326k/bin/python; S=/Users/nathan/Source/out-branch/law/states; E=/Users/nathan/Source/out-branch/ladder.bin
cd /Users/nathan/Worktrees/choptuik-large-d/branch/solver/inner_conv
run() { echo "$(date -u '+%F %H:%M:%S') $*"; nice -n 10 $P miss_branch.py line $S $E "$@" --x=7.5:10.5:0.05 --size=0,-0.3,0.3 --top=22 --procs=3; echo "exit $?"; }
run data/miss_line_paper_J100.csv --J=100
run data/miss_line_paper_J140.csv --J=140
run data/miss_line_paper_M17.csv --J=100 --M=17
echo "$(date -u '+%F %H:%M:%S') linesA done"
