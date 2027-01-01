export PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath
for s in s5_4.9 s5_5 s6_5.2 s6_5.25 s5_4.2 s5_4.3 s6_4.35 s6_4.4; do
  case $s in s6*) n=6400;; *) n=4800;; esac
  nice -n 10 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe flow_polar.py sample C:/Users/nathan/Source/out-waves56/tab/$s.npz --out=C:/Users/nathan/Source/out-waves56/bg --Nt=3072 --Nq=$n > C:/Users/nathan/Source/out-waves56/logs/sample_$s.log 2>&1; echo "exit $?" >> C:/Users/nathan/Source/out-waves56/logs/sample_$s.log; echo "$s $(tail -1 C:/Users/nathan/Source/out-waves56/logs/sample_$s.log) $(date -u +%H:%M)"
done
echo alldone
