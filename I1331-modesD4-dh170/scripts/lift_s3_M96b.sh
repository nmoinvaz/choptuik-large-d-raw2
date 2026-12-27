cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
P=/home/nathan/Source/venv-1326s5/bin/python; R=$HOME/Source/choptuik-modesD4/solver/rt/rt_shoot_modes.py
t=$1; S2=states/s3_d4_M96.rts
$P $R lift states/s3_d4_M64.rts bey/r_s3_M64_e5.bin $S2 bey/v_s3_M96_e5.bin
echo "lift rc $?"
$P - <<PY
PY
