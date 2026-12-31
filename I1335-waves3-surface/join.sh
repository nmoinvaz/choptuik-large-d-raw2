# the ring_waves.py rows of the parts, after their runs have ended
P=C:/Users/nathan/Source/venv-i1326u/Scripts/python.exe
W=C:/Users/nathan/Source/out-waves3
B=C:/Users/nathan/Source/out-waves2-big/bg
export PYTHONUTF8=1 OPENBLAS_NUM_THREADS=1
cd C:/Users/nathan/Worktrees/choptuik-large-d/waves3/solver/newmath || exit 1
[ -d $W/join ] && mv $W/join $W/join_void_$(date -u +%H%M%S)
mkdir -p $W/join
j(){ $P waves_higher.py join "$1" $2 --dir=$W/p1 --csv="$W/join/$3" $4 || exit 1; }
j $B/s2n/s2_D3.781250000000008_solved_nq1600.npz 64 s2_D3.78125_l64.csv --ranks=1
j $W/bg/s2_D3.806250000000008_solved_nq1600.npz 64 s2_D3.80625_l64.csv --ranks=1
j $B/s2/s2_D3.831250000000008.npz 64 s2_D3.83125_l64.csv --ranks=1
j $B/s3n/s3_D4_nq2400.npz 32 s3_D4_l32.csv --ranks=1
j $W/bg/s3_D4.05_nq2400.npz 32 s3_D4.05_l32.csv --ranks=1
j $B/s3p/s3_D4.1_nq2400.npz 32 s3_D4.1_l32.csv --ranks=1
