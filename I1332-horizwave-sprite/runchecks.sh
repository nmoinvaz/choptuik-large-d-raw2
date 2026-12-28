#!/bin/bash
cd ~/whorizwave/solver/cauchy
ulimit -v 5500000
for m in none closed ode even g drop stored; do
  if [ $m = none ]; then arg=""; else arg="--mutate=$m"; fi
  extra=""
  if [ $m = none ] || [ $m = stored ]; then extra="--stored"; fi
  nice -n 10 ~/venv/bin/python -u horizon_wave.py check $arg $extra > ~/outhorizwave/check_$m.log 2>&1
  echo "mutate=$m exit $?" >> ~/outhorizwave/check_exits.txt
done
