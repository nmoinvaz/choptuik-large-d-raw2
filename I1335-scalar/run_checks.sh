#!/bin/zsh
cd ~/wscalar/solver/inner_conv
S=$HOME/outnonsph/states
export PYTHONDONTWRITEBYTECODE=1
for D in 200 1114 10000; do
  nice -n 10 ~/venv/bin/python mode_scalar.py translation $D --states=$S > ~/outscalar/translation_$D.log 2>&1; echo "translation $D exit $?" >> ~/outscalar/checks_exit.log
done
nice -n 10 ~/venv/bin/python mode_scalar.py translation 1114 --states=$S --mutate=coupling > ~/outscalar/translation_1114_coupling.log 2>&1; echo "translation 1114 coupling exit $?" >> ~/outscalar/checks_exit.log
nice -n 10 ~/venv/bin/python mode_scalar.py flat > ~/outscalar/flat.log 2>&1; echo "flat exit $?" >> ~/outscalar/checks_exit.log
nice -n 10 ~/venv/bin/python mode_scalar.py flat --mutate=angular > ~/outscalar/flat_angular.log 2>&1; echo "flat angular exit $?" >> ~/outscalar/checks_exit.log
nice -n 10 ~/venv/bin/python mode_scalar.py bgcheck $S/first_1114.npz --J=24 > ~/outscalar/bgcheck_1114.log 2>&1; echo "bgcheck 1114 exit $?" >> ~/outscalar/checks_exit.log
