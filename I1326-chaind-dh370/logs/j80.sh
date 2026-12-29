cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 5000000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
nice -n 19 $HOME/Source/venv-1326k/bin/python solver/inner_conv/mode_finite.py continue $O/states3p/s3_D34_M33_J80_a0.08.txt --J=80 --it=25 --steps=34,31,28 --out=$O/states3p > $O/logs/cont3_j80.log 2>&1
echo "sol3 J80 continue exit $? $(date -u +%H:%M:%S)" >> $O/logs/j80.log
