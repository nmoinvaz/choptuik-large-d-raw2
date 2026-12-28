#!/bin/zsh
cd REPO/solver/inner_conv
S=$HOME/outscalar/states_low2
for D in 50 45.05; do
  ( ulimit -v 5000000; nice -n 10 python3 mode_scalar.py modes 2 $D --states=$S --csv=$HOME/outscalar/lowdiag_2_$D.csv > $HOME/outscalar/lowdiag_2_$D.log 2>&1 ); echo "modes 2 $D (control failed, diagnostic) exit $?" >> $HOME/outscalar/low_exit.log
done
