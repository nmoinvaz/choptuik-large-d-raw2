set -e
cd /Users/nathan/Worktrees/choptuik-large-d/hidring
for f in /Users/nathan/Source/out-hidring/pairs/low3/s?_*.rts; do nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/light_rays_higher.py sample $f --out=/Users/nathan/Source/out-hidring/pairs/low3/s --Nq=200; done
for k in 2 3; do nice -n 10 /Users/nathan/Source/venv-1328s4/bin/python solver/newmath/ring_map.py pairs /Users/nathan/Source/out-hidring/pairs/low3/s/s${k}_*.npz --solution=$k --xmin=0.005 --nx=56 --csv=/Users/nathan/Source/out-hidring/pairs/low3/s$k.csv; done
