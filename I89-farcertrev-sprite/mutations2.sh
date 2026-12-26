#!/bin/zsh
cd ~/wfarcertrev/solver/inner_conv
R="nice -n 10 $HOME/venv/bin/python far_weighted_cert_review.py"
IN=$HOME/in89
OUT=$HOME/outfarcertrev/runs/mut2.log
: > $OUT
run() {
  label=$1; shift
  "$@" > $HOME/outfarcertrev/runs/mut_$label.out 2>&1; rc=$?
  echo "$label | exit $rc | $(grep -v '^  ' $HOME/outfarcertrev/runs/mut_$label.out | tail -1 | cut -c1-260)" >> $OUT
}
run d2_ok ${=R} d2 --fields=$IN/f70.pkl --d2=$IN/d2_70_91.json --nu1=91
run d2_noPE ${=R} d2 --fields=$IN/f70.pkl --d2=$IN/d2_70_91.json --nu1=91 --mutate=noPE
run lip_ok ${=R} lip --fields=$IN/f70.pkl
run lip_lipq ${=R} lip --fields=$IN/f70.pkl --mutate=lipq
run dom_ok ${=R} dom --fields=$IN/f70.pkl
run dom_mmin ${=R} dom --fields=$IN/f70.pkl --mutate=mmin
run boxref_ok ${=R} boxref --center=$IN/c70_57_70_100.npz --fields=$IN/f70.pkl --N=75 --L=60
run boxref_plant ${=R} boxref --center=$IN/c70_57_70_100.npz --fields=$IN/f70.pkl --N=75 --L=60 --plant=$HOME/outfarcertrev/plant/plant_fields.py
run d2box_ok ${=R} d2box --center=$IN/c70_57_70_100.npz --fields=$IN/f70.pkl --nu1=91 --N2=100 --L2=30
run d2box_plant ${=R} d2box --center=$IN/c70_57_70_100.npz --fields=$IN/f70.pkl --nu1=91 --N2=100 --L2=30 --plant=$HOME/outfarcertrev/plant/plant_d2.py
run bounds90_ok ${=R} bounds --fields=$IN/f90.pkl --b=$IN/b90.json --J0=45,90
run cmpms90_ok ${=R} cmpms --fields=$IN/f90.pkl --b=$IN/b90.json --J0=45,90 --sigmas=0,0.19 --js=0,91
echo done >> $OUT
