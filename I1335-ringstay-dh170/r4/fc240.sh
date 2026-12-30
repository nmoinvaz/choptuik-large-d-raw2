cd /home/nathan/Source/out-ringstay/r4
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Worktrees/choptuik-large-d/ringstay/solver/newmath/ring_stay.py forecast --sol=1 --N=1600 --nq=240 --root1=/home/nathan/Source/out-ringstay/r4/s1_240 --out=forecast240_sol1.csv > forecast240_sol1.log 2>&1
nice -n 10 /home/nathan/Source/venv-1326s5/bin/python -u /home/nathan/Worktrees/choptuik-large-d/ringstay/solver/newmath/ring_stay.py forecast --sol=2 --N=1600 --nq=240 --root2=/home/nathan/Source/out-ringstay/r4/s2_240 --out=forecast240_sol2.csv > forecast240_sol2.log 2>&1
echo done240 $(date -u +%H:%M) >> chain.log
