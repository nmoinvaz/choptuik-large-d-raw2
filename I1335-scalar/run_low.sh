#!/bin/zsh
cd REPO/solver/inner_conv
S=$HOME/outscalar/states_low2
for D in 150 100 70; do for l in 2 3; do
  ( ulimit -v 5000000; nice -n 10 python3 mode_scalar.py modes $l $D --states=$S --csv=$HOME/outscalar/low_${l}_$D.csv > $HOME/outscalar/low_${l}_$D.log 2>&1 ); echo "modes $l $D exit $?" >> $HOME/outscalar/low_exit.log
done; done
