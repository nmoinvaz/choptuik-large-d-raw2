export OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 VECLIB_MAXIMUM_THREADS=1; ulimit -t 4000
cd /Users/nathan/Worktrees/choptuik-large-d/ringwave; B=~/Source/out-ringwave/in/bg; O=~/Source/out-ringwave/scan; P=~/Source/venv-1326k/bin/python
for c in "3.4000 0.4 0.01" "3.3000 0.8 0.015" "3.2000 1.4 0.02"; do set -- ${=c}
  nice -n 10 $P solver/newmath/ring_waves.py area $B/lift1231_D$1_M*.npz --rings=solver/newmath/light_rays_rings.csv --ndir=96 --rmax=$2 --dr=$3 --nhalf=200 --csv=$O/area_fine_$1.csv; echo "exit $?"
done
