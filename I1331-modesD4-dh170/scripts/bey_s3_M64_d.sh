cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S=states/s3_d4_M64.rts
m $S --beyn=2.5,0.0,1.15,0.15,36,14 --out=bey/s3_M64_e6.bin
echo "beyn done $(date -u)"
