cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=3
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S=states/s2_d4p13_M32.rts
m $S --beyn=1.25,0.25,1.22,0.42,60,30 --out=bey/s2_M32_e1.bin
echo "beyn done $(date -u)"
