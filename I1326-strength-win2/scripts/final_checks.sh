cd D:/choptuik-strength
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
P=C:/Users/nathan/Source/venv-i1274/Scripts/python.exe
run() { echo "=== $*"; nice -n 10 $P solver/newmath/pull_strength.py "$@" 2>&1 | grep -E "\[ok\]|\[FAIL\]|PASS|FAIL|Error|Traceback" | tail -8; echo "exit ${PIPESTATUS[0]}"; date -u +%H:%M:%S; }
run check D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n2.txt
for m in drop recur psi; do run check D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n2.txt --mutate=$m; done
run waves D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n2.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n3.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n4.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n5.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n6.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n7.txt
run waves D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n2.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n3.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n4.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n5.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n6.txt D:/choptuik-strength-out/states/I1326-slopeproof-sprite/states/n7.txt --mutate=wave
run scaling
run scaling --mutate=power
run limit
run limit --mutate=plant
run curve
run curve --mutate=other
git status --short
echo ALLDONE
