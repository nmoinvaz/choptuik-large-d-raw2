cd ~/Source/out-modesD4; X=~/Source/out-rtC/rtshoot_ref; export RAYON_NUM_THREADS=2
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S=~/Source/out-rtC/got/d4_M16.rts
m $S --box=1.1,2.5,-0.05,0.55
m $S --box=0.05,1.1,-0.05,0.55
echo "ctl done $(date -u)"
