# build192.sh: rtshoot at cb6f9110f (192 points) on dh610, then the checks named in $@
set -e
cd ~/Source/choptuik-large-d; git fetch -q origin wip/rt-speed
W=~/Source/choptuik-rt192/choptuik-large-d; [ -e "$W" ] || { mkdir -p ~/Source/choptuik-rt192; git worktree add -q -f --detach "$W" cb6f9110f; }
cd "$W"; test "$(git rev-parse --short=9 HEAD)" = cb6f9110f
cd solver/rt/shoot; export PATH=$HOME/.cargo/bin:$PATH CARGO_BUILD_JOBS=6 CARGO_TARGET_DIR=$HOME/Source/out-rt192/target
RUSTFLAGS="-C target-cpu=native" nice -n 15 cargo build --profile quick --features large-sizes --bins 2>&1 | tail -3
echo "build done $(date -u +%H:%M)"
