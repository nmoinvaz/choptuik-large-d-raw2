export PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath
files=(C:/Users/nathan/Source/out-waves56/winf/*.npz)
for i in 0 1 2 3 4; do (pick=(); for ((k=i; k<${#files[@]}; k+=5)); do pick+=("${files[k]}"); done; nice -n 10 C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe flow_polar.py rings "${pick[@]}" --csv=C:/Users/nathan/Source/out-waves56/rings/r$i.csv > C:/Users/nathan/Source/out-waves56/logs/rings_$i.log 2>&1; echo "shard $i exit $? $(date -u +%H:%M)") & done
wait
echo alldone
