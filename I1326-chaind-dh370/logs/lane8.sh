cd /home/nathan/Worktrees/choptuik-large-d/chaind
export OMP_NUM_THREADS=1 OPENBLAS_NUM_THREADS=1
ulimit -v 16000000
O=$HOME/Source/out-chaind/new/I1326-chaind-dh370
wait-arriba log --pattern 'sol 3 D 24.4812 C exit' --timeout 8h $O/logs/lane7.log
nice -n 19 $HOME/Source/venv-1326k/bin/python solver/inner_conv/mode_finite.py spectrum $O/acc/s4_D34.116_M41_J200_a0.07.txt --J=80 --M=41 --out=$O/sol4 --tag=C --frac=0.8 --walk=0.25 > $O/logs/s4_D34.116_C.log 2>&1
echo "sol 4 D 34.116 C exit $? $(date -u +%H:%M:%S)" >> $O/logs/lane8.log
