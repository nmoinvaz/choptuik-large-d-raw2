# the table's runs: every finished double-double border of r3, into final/; then the table into DIR: sh final.sh DIR
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
mkdir -p final
for d in r3/*/; do
    n=$(basename $d)
    [ $n = cache ] && continue
    [ -f $d/border.json ] || continue
    mkdir -p final/$n
    cp $d/*.json $d/*.npz final/$n/ 2>/dev/null
    cp r3_$n.log final/r3_$n.log 2>/dev/null
done
nice -n 10 D:/choptuik-lowd28/venv/Scripts/python.exe -B -W ignore D:/Worktrees/choptuik-large-d/aim4/solver/matter/aim_tune_d4.py table --dir=final --refs=refs240/refs_J240.npz,refs/refs_J160.npz --field=n_m2e3_J160 --out=$1
