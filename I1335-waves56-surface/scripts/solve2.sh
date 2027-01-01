RAYON_NUM_THREADS=3 nice -n 10 C:/Users/nathan/Worktrees/choptuik-large-d/waves56/solver/newmath/flow_period/target/release/flow_period.exe solve C:/Users/nathan/Source/out-waves56/st/start_s5_4.55.txt C:/Users/nathan/Source/out-waves56/st/s5_4.55.txt n0=20 nn=24 nf=18 k=50 > C:/Users/nathan/Source/out-waves56/logs/solve_s5_4.55_g1.log 2>&1
echo "exit $? $(date -u +%H:%M)"
