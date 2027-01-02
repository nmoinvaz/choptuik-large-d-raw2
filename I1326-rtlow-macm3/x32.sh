cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; R=q/shoot/target/quick/rtshoot; P=~/Source/venv-1274/bin/python; A=xn96.rts
for m in 32 48 64; do nice -n 10 $P py/rt_shoot.py regrid $A h$m.rts --M=$m; nice -n 10 $R resid h$m.rts | tail -n 3; nice -n 10 $R newton h$m.rts s2_D8_$m.rts || { echo "M $m rc $?"; break; }; A=s2_D8_$m.rts; done
echo "x32 end"
