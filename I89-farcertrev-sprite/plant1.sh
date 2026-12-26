#!/bin/zsh
cd ~/wfarcertrev/solver/inner_conv
export PYTHONPATH=$PWD
O=~/outfarcertrev/plantout
nice -n 10 ~/venv/bin/python ~/outfarcertrev/plant/plant_fields.py fields --center=/home/sprite/in89/c70_57_70_100.npz --N=151 --L=130 --X=1.02 --SG=0.2 --out=$O/pf70.pkl > $O/pf70.log 2>&1; echo "fields exit $?" >> $O/exits.txt
mkdir -p $O/K; cp ~/outfarcertrev/runs/K45.json ~/outfarcertrev/runs/K70.json $O/K/
nice -n 10 ~/venv/bin/python ~/outfarcertrev/plant/plant_fields.py all --center=/home/sprite/in89/c70_57_70_100.npz --fields=$O/pf70.pkl --Kdir=$O/K --out=$O/pb70.json > $O/pb70.log 2>&1; echo "all exit $?" >> $O/exits.txt
