cd /Users/nathan/Worktrees/choptuik-large-d/hidring
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
O=/Users/nathan/Source/out-hidring/check/r3
for m in none phase neighbor real; do
    a=""; [ $m != none ] && a="--mutate=$m"
    nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/ring_map.py check --raw=/Users/nathan/Source/choptuik-large-d-raw --out=$O/$m --waves=solver/newmath/wave_lobes_rates.csv $a
    echo "mutate=$m exit $?"
done
date -u
