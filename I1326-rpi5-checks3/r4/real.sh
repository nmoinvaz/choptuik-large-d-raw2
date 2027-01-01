#!/bin/bash
# the three failing self-checks, on both environments
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PYTHONDONTWRITEBYTECODE=1 NUMBA_CACHE_DIR=/home/nathan/Source/out-checks3/r4/numba
T=/home/nathan/Worktrees/choptuik-large-d/checks3-run/solver
O=/home/nathan/Source/out-checks3/r4
for v in ${VENVS:-out-checks2/venv venv-choptuik}; do
    P=/home/nathan/Source/$v/bin/python
    n=$(basename ${v%/venv})
    for job in "inner_amp pade_second_zero.py --selftest" "inner_stokes inner_nb.py check 1 3 5 7" "matter ell_orth.py selftest"; do
        set -- $job
        d=$1; s=$2; shift 2
        (cd $T/$d && nice -n 19 timeout 900 $P $s "$@" > $O/${s%.py}_$n.log 2>&1)
        echo "$n $s $* exit=$?"
    done
    $P -c "import numpy,scipy,mpmath;import importlib.util as u;print('$n numpy',numpy.__version__,'scipy',scipy.__version__,'mpmath',mpmath.__version__,'gmpy2',bool(u.find_spec('gmpy2')),'numba',bool(u.find_spec('numba')))"
done
