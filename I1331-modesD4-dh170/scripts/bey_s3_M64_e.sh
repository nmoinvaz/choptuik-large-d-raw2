cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
m states/s3_d4_M64.rts --beyn=1.2,0.0,0.2,0.1,16,8 --out=bey/s3_M64_e7.bin
echo "beyn done $(date -u)"
