cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 16000000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
wait-arriba log --pattern 'stopped lane6' --timeout 8h $O/logs/stop6.log
nice -n 19 $HOME/Source/venv-1326k/bin/python solver/inner_conv/mode_finite.py spectrum $O/acc/s3_D24.4812_M33_J200_a0.08.txt --J=140 --M=25 --out=$O/sol3 --tag=C --frac=0.7 --walk=0.25 > $O/logs/s3_D24.4812_C.log 2>&1
echo "sol 3 D 24.4812 C exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane7.log
