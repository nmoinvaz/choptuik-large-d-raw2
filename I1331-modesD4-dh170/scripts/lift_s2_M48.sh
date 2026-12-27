cd ~/Source/out-modesD4; X=./rtshoot_new; export RAYON_NUM_THREADS=2
P=/home/nathan/Source/venv-1326s5/bin/python; R=$HOME/Source/choptuik-modesD4/solver/rt/rt_shoot_modes.py
m() { echo "== $* $(date -u +%H:%M:%S)"; nice -n 12 $X modes "$@"; echo "rc $?"; }
S2=states/s2_d4p13_M48.rts
m $S2 --scan=0.7,0.8,2
for t in e1 g; do
  $P $R lift states/s2_d4p13_M32.rts bey/v_s2_M32_$t.bin $S2 bey/v_s2_M48_$t.bin
  echo "lift $t rc $?"
  m $S2 --vectors=bey/v_s2_M48_$t.bin --refine=2 --out=bey/r_s2_M48_$t.bin
done
echo "lift done $(date -u)"
