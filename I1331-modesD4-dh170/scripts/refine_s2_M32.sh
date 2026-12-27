cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=3 OPENBLAS_NUM_THREADS=2
P="/home/nathan/Source/venv-1326s5/bin/python /home/nathan/Source/choptuik-modesD4/solver/rt/rt_shoot_modes.py"
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S=states/s2_d4p13_M32.rts
m $S --vectors=bey/v_s2_M32_e1.bin --refine=2 --out=bey/r_s2_M32_e1.bin > bey/r_s2_M32_e1.log 2>&1; cat bey/r_s2_M32_e1.log
m $S --beyn=0.2,0.0,0.12,0.12,24,10 --out=bey/s2_M32_g.bin
$P zeros $S bey/s2_M32_g.bin --im=-0.3,0.8 --out=bey/v_s2_M32_g.bin
m $S --vectors=bey/v_s2_M32_g.bin --refine=2 --out=bey/r_s2_M32_g.bin > bey/r_s2_M32_g.log 2>&1; cat bey/r_s2_M32_g.log
echo "refine done $(date -u)"
