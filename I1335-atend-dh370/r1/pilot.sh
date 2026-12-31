cd /home/nathan/Source/out-atend
/usr/bin/time -f "%e s %M KB" nice -n 10 /home/nathan/Source/venv-1326k/bin/python /home/nathan/Worktrees/choptuik-large-d/atend/solver/newmath/at_ring_end.py rate samp/D3.475_nq320.npz --l=128 --N=3200 --out=r1/pilot475.csv > r1/p128_3200.log 2>&1 
