#!/bin/sh
# wave1.sh: the known case D 5.39 and D 5.6, 5.8, 5.9 of solution 4, one thread each
cd /home/nathan/Source/out-s4fill
ulimit -t 20000
for D in "$@"; do
  setsid nohup nice -n 10 /home/nathan/Source/venv-1326s5/bin/python drive.py /home/nathan/Source/out-s4fill 4 $D > logs/p4_$D.out 2>&1 < /dev/null &
done
