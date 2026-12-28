#!/bin/bash
# usage: runcase.sh NAME SOL:D:M ARGS...   (runs horizon_wave.py run in solver/cauchy, log and row under ~/outhorizwave)
name=$1; shift
cd ~/whorizwave/solver/cauchy
ulimit -v 5500000
exec nice -n 10 ~/venv/bin/python -u horizon_wave.py run "$@" --csv=$HOME/outhorizwave/rows/$name.csv > $HOME/outhorizwave/logs/$name.log 2>&1
