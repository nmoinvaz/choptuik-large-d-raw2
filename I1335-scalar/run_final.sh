#!/bin/zsh
# one job at a time, each under ulimit -v 5000000
cd ~/wscalar/solver/inner_conv
S=$HOME/outnonsph/states; O=$HOME/outscalar
run() { name=$1; shift; ( ulimit -v 5000000; nice -n 10 ~/venv/bin/python mode_scalar.py "$@" > $O/$name.log 2>&1 ); echo "$name exit $? : mode_scalar.py $*" >> $O/final_exit.log }
rm -f $O/final_exit.log
run flat flat
run flat_angular flat --mutate=angular
run bgcheck_1114 bgcheck $S/first_1114.npz --J=24
run bgcheck_1114_norm bgcheck $S/first_1114.npz --J=24 --mutate=norm
for D in 200 1114 10000; do run translation_$D translation $D --states=$S; done
run translation_1114_coupling translation 1114 --states=$S --mutate=coupling
run translation_1114_gauge translation 1114 --states=$S --mutate=gauge
run translation_1114_norm translation 1114 --states=$S --mutate=norm
run resid_l1_1114 resid 1 1114 --states=$S --J=34 --M=15 --lam=1.0 --points=2
run resid_l2_1114 resid 2 1114 --states=$S --J=34 --M=15 --lam=-0.00287 --points=2
run resid_l3_200 resid 3 200 --states=$S --J=34 --M=15 --lam=-1.0 --points=2
run sizes_l2 sizes 2 --states=$S
