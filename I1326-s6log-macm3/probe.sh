#!/bin/zsh
# probe.sh LOG probe.py-arguments: one solve at 4 threads, 20 min limit, logs/LOG.log
cd "${0:A:h}" || exit 1
export RAYON_NUM_THREADS=4 OMP_NUM_THREADS=4 OPENBLAS_NUM_THREADS=4
log=logs/$1.log
shift
caffeinate -is nice -n 8 perl -e 'alarm shift; exec @ARGV' 1200 /Users/nathan/Source/venv-1328s4/bin/python -I probe.py "$@" > "$log" 2>&1
echo "$log exit $?"
