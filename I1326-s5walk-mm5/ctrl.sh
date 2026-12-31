#!/bin/bash
# ctrl.sh: the part (a) runs at D 6.6, the other D with a known period: from the state (d1) and from a start whose period is moved
# by 0.003 (d2), 40 harmonics.
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
cd /Users/nathan/Source/out-s5walk
cp pool/6.6.rts starts/d1.rts
/Users/nathan/Source/venv-1336dd/bin/python mix.py pool/6.6.rts pool/6.5.rts starts/d2.rts 9.034752 || exit 1
for p in d1 d2; do bash newt.sh starts/$p ${p}_40 12 40; done
/Users/nathan/Source/venv-1336dd/bin/python verdict.py d1_40 d2_40
echo "CTRL DONE $?"
