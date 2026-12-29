export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; ulimit -t 5000
cd /Users/nathan/Worktrees/choptuik-large-d/ringwave; B=~/Source/out-ringwave/in/bg; O=~/Source/out-ringwave/t; P=~/Source/venv-1326k/bin/python; F=solver/newmath/ring_waves.py
nice -n 10 $P $F second $B/lift1231_D3.5000_M*.npz 2 --at=0.104467,1.069501 --grids=200:0.04,240:0.1 --csv=$O/second_D3.5_l2.csv; echo "second exit $?"
for h in 0.01 0.0067; do nice -n 10 $P $F rates $B/*_D5.0000_*.npz 2 --dxi=$h --nochecks --csv=$O/D5_l2_fine.csv; echo "dxi $h exit $?"; done
