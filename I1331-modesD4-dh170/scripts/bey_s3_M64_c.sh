cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S=states/s3_d4_M64.rts
m $S --beyn=0.6,0.0,0.45,0.15,24,12 --out=bey/s3_M64_e5.bin
echo "beyn done $(date -u)"
