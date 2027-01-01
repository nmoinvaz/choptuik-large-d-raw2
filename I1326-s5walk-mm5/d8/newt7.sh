#!/bin/bash
# newt7.sh: Newton in 40 harmonics at D 7 (period 8.2782861853 also found by the log grid), from the stored state and +0.003.
cd /Users/nathan/Source/out-s5walk || exit 2
L=/Users/nathan/Source/out-low5/walk/M96
cp $L/7.rts d8/state_7.rts
/Users/nathan/Source/venv-1336dd/bin/python mix.py d8/state_7.rts $L/7.5.rts d8/moved_7.rts 8.281286184024
bash newt.sh d8/state_7 g1 8 40
bash newt.sh d8/moved_7 g2 8 40
/Users/nathan/Source/venv-1336dd/bin/python verdict.py g1 g2
echo "D7 VERDICT exit $?"
