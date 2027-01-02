cd ~/Source/out-rt; R=q/shoot/target/quick/rtshoot; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; P=~/Source/venv-1274/bin/python; mkdir -p w64
for d in 6 4; do nice -n 10 $P py/rt_shoot.py regrid s$d.rts s${d}_64.rts --M=64; nice -n 10 $R newton s${d}_64.rts t${d}_64.rts; done
nice -n 10 $R walk w64 t6_64.rts t4_64.rts --to=3.3 --step=0.1 --max_step=0.1 --min_step=0.005 --order=4
echo "walk rc $?"
