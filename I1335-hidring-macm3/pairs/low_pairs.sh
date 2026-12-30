set -e
cd /Users/nathan/Worktrees/choptuik-large-d/hidring
for f in s3_3.02 s3_3.01 s2_3.02 s2_3.01; do
    nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/light_rays_higher.py sample /Users/nathan/Source/out-hidring/pairs/rts/$f.rts --out=/Users/nathan/Source/out-hidring/pairs/s --Nq=200
done
S=/Users/nathan/Source/out-hidring/pairs/s
nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/ring_map.py pairs $S/s3_3.02_nq200.npz $S/s3_3.01_nq200.npz --solution=3 --csv=/Users/nathan/Source/out-hidring/pairs/s3_low.csv
nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/ring_map.py pairs $S/s2_3.02_nq200.npz $S/s2_3.01_nq200.npz --solution=2 --csv=/Users/nathan/Source/out-hidring/pairs/s2_low.csv
