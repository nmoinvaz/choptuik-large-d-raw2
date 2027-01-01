#!/bin/bash
# sigmams on multishoot VERSION with that release's own multidouble and multisolver, and its quad-double residual at the
# old and new states: bis.sh VERSION
V=$1
O=/Users/nathan/Source/out-msup
W=/Users/nathan/Worktrees/choptuik-large-d/msup/matter/sigma_ms
export PATH=$O/venv-new/bin:$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH
D=$O/bis/$V${MD:+-md$MD}
mkdir -p "$D"
cp -R "$O/base/matter/sigma_ms/src" "$O/base/matter/sigma_ms/python" "$D/"
cp "$O/base/matter/sigma_ms/"{Cargo.toml,Cargo.lock,build.sh,pyproject.toml,smdriver.py} "$D/"
pins=$(cd "$O/ref/multishoot" && git show "$V:Cargo.toml")
md=$(echo "$pins" | grep -E '^multidouble *=' | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)
md=${MD:-$md}; TAG_DIR=${MD:+-md$MD}
ms=$(echo "$pins" | grep -E '^multisolver *=' | grep -oE '[0-9]+\.[0-9]+\.[0-9]+' | head -1)
gsed -i "s/version = \"=1.2.2\"/version = \"=$V\"/; s/^multidouble = .*/multidouble = \"=$md\"/" "$D/Cargo.toml"
if [ -n "$ms" ]; then
    gsed -i "/^multidouble = /a multisolver = \"=$ms\"" "$D/Cargo.toml"
    cp "$W/src/model.rs" "$D/src/model.rs"
fi
if [ "${md%%.*}" -ge 8 ]; then cp "$W/src/python.rs" "$D/src/python.rs"; fi
echo "multishoot $V multidouble $md multisolver $ms"
PY=$O/venv-new/bin/python SITE=$D/site CARGO_TARGET_DIR=$D/target FAST=1 CARGO_BUILD_JOBS=2 nice -n 10 bash "$D/build.sh" > "$D/build.log" 2>&1
rc=$?
echo "build exit $rc"
[ $rc = 0 ] || { grep -A8 '^error' "$D/build.log" | head -30; exit $rc; }
cd "$O" && PYTHONPATH=$D/site RAYON_NUM_THREADS=2 OPENBLAS_NUM_THREADS=1 venv-new/bin/python qd_cross.py "$D" \
    sm_old_eta/eta7_qd/sm_eta7_M32_qd.npz sm_new/eta7_qd/sm_eta7_M32_qd.npz 2>&1 | tail -2
