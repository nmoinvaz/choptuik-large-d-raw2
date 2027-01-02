# eighth.sh: build helper B's walk in sqrt(D - 3), then solution 2 at 128 points from D 3.003 - 3.001 down to D 3.0003
cd ~/Source/out-rt || exit 1; export PATH=$HOME/.local/bin:$HOME/.cargo/bin:/opt/homebrew/bin:$PATH; mkdir -p qeps && base64 -d -i rtwalk.b64 | tar -xzf - -C qeps || exit 1
( cd qeps && CARGO_PROFILE_RELEASE_STRIP=false RUSTFLAGS="-C target-cpu=native" CARGO_TARGET_DIR=$HOME/Source/out-rt/qeps/t nice -n 15 cargo build --profile quick --features all-sizes -j 4 > ../build_eps.log 2>&1; echo "build rc $?" )
F=qeps/t/quick/rtshoot; [ -x $F ] || { echo "STOP: no program"; exit 1; }
s="n128/D3.003.rts n128/D3.0025.rts n128/D3.002.rts n128/D3.0014999999999996.rts n128/D3.001.rts"
export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; nice -n 10 $F walk e128 $s --var=eps --to=3.0003 --step=0.0025 --max_step=0.0035 --min_step=0.0002 --order=5 --top=1e-6 --Ms=128; echo "f8 rc $?"
