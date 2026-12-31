#!/bin/bash
# queue.sh: Newton in 40 harmonics, then 48, at D 6.25 (a, period known), 6 (c) and 5.45 (b), each from the state (1) and from a start
# with its period moved (2). Stops after D 6.25 when neither start reaches the known period. b1 at 40 is newt/5.45h40, run before this.
export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
O=/Users/nathan/Source/out-s5walk
PY=/Users/nathan/Source/venv-1336dd/bin/python
cd $O
wait-arriba log $O/newt.out --existing -p "NEWT DONE 5.45h40" --timeout 40m || { echo "QUEUE FAIL: 5.45h40 did not end"; exit 1; }
cp newt/5.45h40.log newt/b1_40.log
mkdir -p starts
$PY mix.py pool/6.25.rts pool/6.125.rts starts/a2.rts 9.821630875 || exit 1
$PY mix.py pool/6.rts down2/5.875.rts starts/c2.rts 10.4675 || exit 1
$PY mix.py exact2/5.45.rts down6/5.4.rts starts/b2.rts 12.18 || exit 1
cp pool/6.25.rts starts/a1.rts
cp pool/6.rts starts/c1.rts
cp exact2/5.45.rts starts/b1.rts
run() { bash newt.sh starts/$1 $1_$2 12 $2; }
run a1 40
run a2 40
if ! $PY verdict.py a1_40 a2_40; then
    if ! $PY verdict.py a1_40 && ! $PY verdict.py a2_40; then
        echo "QUEUE STOP: neither start reaches the known period at D 6.25"
        exit 1
    fi
    echo "QUEUE: one start at D 6.25 reaches the known period, one does not"
fi
echo "QUEUE PART a"
for p in c1 c2; do run $p 40; done
echo "QUEUE PART c"
run b2 40
echo "QUEUE PART b"
for p in a1 a2 c1 c2 b1 b2; do run $p 48; done
echo "QUEUE DONE"
