#!/bin/bash
# addmode.sh N STATE_REL : mode factor A for every reading of solution N, merged into sq/data/sqrtlaw_mode.csv
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONPATH=/home/nathan/Worktrees/choptuik-large-d/arms/solver/inner_conv
O=/home/nathan/Source/out-arms; W=$O/sq$1
R=/home/nathan/Worktrees/choptuik-large-d/arms/solver/inner_conv
mkdir -p $W/data && cp $O/sq/sqrtlaw.py $W/
cd $W && nice -n 10 /home/nathan/Source/venv-exb/bin/python sqrtlaw.py mode $1 $O/in/states/$2 --readings=$R/data/ladder_arms_apart.csv; echo "exit $?"
M=$O/sq/data/sqrtlaw_mode.csv
tail -n +2 $W/data/sqrtlaw_mode.csv | while IFS= read -r line; do
  key=$(echo "$line" | cut -d, -f1,2)
  grep -q "^$key," $M || echo "$line" >> $M
done
cd $R && /home/nathan/Source/venv-exb/bin/python arms_apart.py amode --mode=$M --apart=$O/sq_apart/data/sqrtlaw_mode.csv
