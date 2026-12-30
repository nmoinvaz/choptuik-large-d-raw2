set -e
cd /Users/nathan/Worktrees/choptuik-large-d/hidring
for f in /Users/nathan/Source/out-hidring/pairs/low2/s3*.rts; do nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/light_rays_higher.py sample $f --out=/Users/nathan/Source/out-hidring/pairs/low2/s --Nq=200; done
nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/ring_map.py pairs /Users/nathan/Source/out-hidring/pairs/low2/s/s3*.npz --solution=3 --xmin=0.005 --nx=56 --csv=/Users/nathan/Source/out-hidring/pairs/low2/s3.csv
