# final.sh with the r7 and r9 runs (side by side) and the table of the code with superseded_by: sh final2.sh DIR
cd C:/Users/nathan/Source/out-aim4
export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1
sh final.sh ${1}_r3 > /dev/null
for d in r7/p_m3_J320/ r9/*/; do
    n=$(basename $d)
    [ -f $d/border.json ] || continue
    mkdir -p final/$n
    cp $d/*.json $d/*.npz final/$n/
    log=${d%%/*}_$n.log
    cp $log final/$log
done
nice -n 10 D:/choptuik-lowd28/venv/Scripts/python.exe -B -W ignore D:/Worktrees/choptuik-large-d/aim4b/solver/matter/aim_tune_d4.py table --dir=final --refs=refs240/refs_J240.npz,refs/refs_J160.npz --field=n_m2e3_J160 --out=$1
