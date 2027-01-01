#!/bin/bash
# Build modecount_cx in TREE with VENV and run its check with its control: run_modecount.sh TREE VENV OUTDIR
export PATH=$2/bin:$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
export VIRTUAL_ENV=$2 CARGO_BUILD_JOBS=2 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1 RAYON_NUM_THREADS=2
mkdir -p "$3"
cd "$1/hp" || exit 2
ulimit -t 14400
/usr/bin/time -l bash modecount_build.sh > "$3/build.log" 2>&1
echo "build exit $?" >> "$3/build.log"
for state in up_D9.0000 up10_D53.7914; do
    t0=$SECONDS
    "$2/bin/python" modecount_check.py data/states/$state.npz --threads=2 --out="$3/$state.jsonl" > "$3/$state.log" 2>&1
    echo "$state: exit $?, $((SECONDS - t0)) s" >> "$3/exits.txt"
done
t0=$SECONDS
"$2/bin/python" modecount_check.py data/states/up_D9.0000.npz --threads=2 --quick --mutate=dmat --out="$3/mutate.jsonl" > "$3/mutate.log" 2>&1
echo "mutate: exit $? (want 1), $((SECONDS - t0)) s" >> "$3/exits.txt"
echo done >> "$3/exits.txt"
