cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
m states/s2_d4p13_M32.rts --box=0.04,2.5,-0.05,0.55
echo "box done $(date -u)"
