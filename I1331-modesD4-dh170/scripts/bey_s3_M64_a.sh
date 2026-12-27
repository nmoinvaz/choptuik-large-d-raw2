cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S=states/s3_d4_M64.rts
m $S --beyn=0.5,0.25,0.55,0.42,24,20 --out=bey/s3_M64_e1.bin
m $S --beyn=2.5,0.25,0.55,0.42,24,16 --out=bey/s3_M64_e3.bin
echo "beyn done $(date -u)"
