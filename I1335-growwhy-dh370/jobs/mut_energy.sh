cd /home/nathan/Worktrees/choptuik-large-d/growwhy/solver/newmath
B=/home/nathan/Source/out-growwhy
for m in noda nodc novol noflux signflux; do
  /home/nathan/Source/venv-1326k/bin/python ring_waves_cause.py energy $B/bg/lift1231_D3.5000_M192_nq240.npz 4 --mutate=$m --csv=$B/res/mut/energy_$m.csv --prof=$B/res/mut/prof_$m.csv > $B/logs/mut_energy_$m.log 2>&1
  echo "energy --mutate=$m exit $?"
done
echo MUTDONE
