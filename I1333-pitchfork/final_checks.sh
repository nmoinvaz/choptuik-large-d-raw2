#!/bin/bash
cd ~/wpitchfork
P=solver/newmath/winding_pitchfork.py
export OPENBLAS_NUM_THREADS=1
run() { echo "\$ $*"; "$@" > /tmp/fc_out.log 2>&1; ec=$?; tail -n 2 /tmp/fc_out.log | cut -c1-200; echo "exit $ec"; echo; }
run ~/venv/bin/python $P check
for m in swap shifts count edge rt dict; do run ~/venv/bin/python $P check --mutate=$m; done
run ~/venv/bin/python $P multiplicity ~/inpitch/law_states/n1.txt --J=40 --M=21 --list=$HOME/outpitchfork/spec/s1/spectrum_J40_M21.json
run ~/venv/bin/python $P multiplicity ~/inpitch/law_states/n1.txt --J=30 --M=15 --mutate=center
run ~/venv/bin/python $P multiplicity ~/inpitch/law_states/n1.txt --J=30 --M=15 --mutate=double
run ~/venv/bin/python $P shiftmap ~/inpitch/law_states/n1.txt --J=40 --M=41 --im=1
run ~/venv/bin/python $P shiftmap ~/inpitch/law_states/n1.txt --J=40 --M=41 --im=0
run ~/venv/bin/python $P periods ~/inpitch/law_states/n1.txt --solution=1
run ~/venv/bin/python wrap_prose.py --since 645e0ec79
run ~/venv/bin/python proof_status_lint.py
run ~/venv/bin/python check_links.py
run ~/venv/bin/python make_doc_index.py check
run ~/venv/bin/python check_csv_makers.py
cd solver/proof && run ~/venv/bin/python check_la_sites.py
