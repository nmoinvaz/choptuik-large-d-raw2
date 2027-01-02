#!/bin/sh
# D 20 at M 121: more powers, then a moved start, one after the other
O=C:/Users/nathan/Source/out-s12
S=$(ls $O/walk12/checks/D20_M121*/states/s12_D20_M121_J3400_a0.036642.txt)
T=4 sh $O/chk.sh D20M121J $S 20 --J=3800
T=4 sh $O/chk.sh D20M121off $S 20 --off=1e-5
