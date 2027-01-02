#!/bin/bash
# ninth.sh: build the merged solver (merge/i1328-rt), then solution 2 on 192 points in sqrt(D - 3) from D 3.001 - 3.0004 down
cd ~/Source/out-rt || exit 1; export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH; mkdir -p qm && base64 -d -i rtm.b64 | tar -xzf - -C qm || exit 1
F=qm/t/quick/rtshoot
[ -x $F ] || ( cd qm/shoot && RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-rt/qm/t nice -n 15 cargo build --locked --profile quick --features large-sizes --bins -j 4 > ../../build_qm.log 2>&1; echo "build rc $?" )
[ -x $F ] || { echo "STOP: no program"; exit 1; }
s="n192/D3.001.rts n192/D3.000842321562.rts n192/D3.00064631757.rts n192/D3.00050278091.rts n192/D3.000400911582.rts"
for f in $s; do [ -s $f ] || { echo "STOP: no $f"; exit 1; }; done
export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; nice -n 10 $F walk e192 $s --var=eps --to=3.0001 --step=0.0015 --max_step=0.002 --min_step=0.0001 --order=4 --top=1e-6 --Ms=192; echo "n9 rc $?"
