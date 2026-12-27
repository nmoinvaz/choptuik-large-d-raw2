cd ~/Source/choptuik-modesD4/solver/rt/shoot
export RUSTFLAGS="-C target-cpu=native" CARGO_BUILD_JOBS=3
date -u
nice -n 12 cargo build --profile quick --features all-sizes,large-sizes -j 3 2>&1 | tail -3
echo "build rc ${PIPESTATUS[0]}"
cp target/quick/rtshoot ~/Source/out-modesD4/rtshoot_new
date -u
