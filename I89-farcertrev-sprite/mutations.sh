#!/bin/zsh
cd ~/wfarcertrev/solver/inner_conv
R="nice -n 10 $HOME/venv/bin/python far_weighted_cert_review.py"
IN=$HOME/in89
OUT=$HOME/outfarcertrev/runs/mut.log
: > $OUT
run() {  # label, then command words
  label=$1; shift
  "$@" > $HOME/outfarcertrev/runs/mut_$label.out 2>&1; rc=$?
  echo "$label | exit $rc | $(grep -v '^  ' $HOME/outfarcertrev/runs/mut_$label.out | tail -1 | cut -c1-230)" >> $OUT
}
run cmpk_ok ${=R} cmpk --J0=45 --lmax=300
run cmpk_noL ${=R} cmpk --J0=45 --lmax=300 --mutate=noL
run kball_ok ${=R} kball --J0=45
run kball_noL ${=R} kball --J0=45 --mutate=noL
run tail_ok ${=R} tailcheck --J0=45 --lmax=700
run tail_tail2 ${=R} tailcheck --J0=45 --lmax=700 --mutate=tail2
run cmpm_ok ${=R} cmpm --J0=45 --ells=0,1,2,3,40,300
run cmpm_cmpm ${=R} cmpm --J0=45 --ells=0,1,2,3,40,300 --mutate=cmpm
run unpack_ok ${=R} unpack --center=$IN/c70_57_70_100.npz
run unpack_mut ${=R} unpack --center=$IN/c70_57_70_100.npz --mutate=unpack
run cmpf_ok ${=R} cmpf --center=$IN/c70_57_70_100.npz --fields=$IN/f70.pkl --N=20 --LB=130
run cmpf_H ${=R} cmpf --center=$IN/c70_57_70_100.npz --fields=$IN/f70.pkl --N=20 --LB=130 --mutate=H
run d2_ok ${=R} d2 --fields=$IN/f70.pkl --d2=$IN/d2_70_91.json --nu1=91
run d2_noPE ${=R} d2 --fields=$IN/f70.pkl --d2=$IN/d2_70_91.json --nu1=91 --mutate=noPE
run bounds_ok ${=R} bounds --fields=$IN/f70.pkl --b=$IN/b70.json
run bounds_alpha ${=R} bounds --fields=$IN/f70.pkl --b=$IN/b70.json --mutate=alpha
run bounds_z2 ${=R} bounds --fields=$IN/f70.pkl --b=$IN/b70.json --mutate=z2
run cmpms_ok ${=R} cmpms --fields=$IN/f70.pkl --b=$IN/b70.json --J0=70 --sigmas=0,0.19 --js=0,71
run cmpms_lip ${=R} cmpms --fields=$IN/f70.pkl --b=$IN/b70.json --J0=70 --sigmas=0,0.19 --js=0,71 --mutate=lip
echo done >> $OUT
