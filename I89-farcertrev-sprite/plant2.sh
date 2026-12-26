#!/bin/zsh
cd ~/wfarcertrev/solver/inner_conv
export PYTHONPATH=$PWD
O=~/outfarcertrev/plantout
nice -n 10 ~/venv/bin/python ~/outfarcertrev/plant/plant_d2.py d2 --center=/home/sprite/in89/c70_57_70_100.npz --fields=/home/sprite/in89/f70.pkl --nu1=91 --out=$O/pd2_70_91.json > $O/pd2_70_91.log 2>&1; echo "d2 exit $?" >> $O/exits2.txt
nice -n 10 ~/venv/bin/python ~/outfarcertrev/plant/plant_d2.py d2csv --d2=$O/pd2_70_91.json --center=/home/sprite/in89/c70_57_70_100.npz --J=70 --csv=$O/pd2.csv > $O/pd2csv.log 2>&1; echo "d2csv exit $?" >> $O/exits2.txt
