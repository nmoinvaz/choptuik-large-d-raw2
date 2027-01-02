cd ~/Source/out-rt; export RAYON_NUM_THREADS=4 VECLIB_MAXIMUM_THREADS=2; R=q/shoot/target/quick/rtshoot; mkdir -p lowsol
for f in D3.5_M48 D3.1_M48 D3.05_M48 D3.05_M64 D3.1_M64 D3.3_M48 D3.2_M48 D3.15_M48 D3.0475_M64; do echo "== $f $(date -u +%H:%M)"; nice -n 10 $R newton low/rt1_$f.rts lowsol/$f.rts; echo "low $f rc $?"; done; echo "low end"
