cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; R=q/shoot/target/quick/rtshoot; nice -n 10 $R resid xn96.rts; nice -n 10 $R newton xn96.rts sol2_D8_96.rts; echo "sol2 rc $?"
