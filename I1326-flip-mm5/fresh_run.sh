export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 PATH=/Users/nathan/Source/venv-1326k/bin:$PATH
R=(../choptuik-large-d-raw2/I1326-{quiet-mm5,low4-mm5,s4low-win2,low5-mm5,third96-mm5}
   ../choptuik-large-d-raw/I1326-lowd-mm5 ../choptuik-large-d-raw2/I1326-whole-d-dh170)
for c in states inside cone center midwait; do echo "== $c"; python3 solver/newmath/reversal.py $c "${R[@]}"; echo "exit $?"; done
for c in limit rates counts collapse plot; do echo "== $c"; python3 solver/newmath/reversal.py $c; echo "exit $?"; done
echo "== agree"; python3 solver/newmath/reversal.py agree "${R[@]}"; echo "exit $?"
for c in planted exact family; do echo "== $c"; python3 solver/newmath/reversal.py $c; echo "exit $?"; done
echo ROOM-DONE
