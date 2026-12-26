# the linearity passes of solution 1 at 1e-10: of step 2's largest image (r12) and of the new passes' largest
NB=D:/choptuik-1331control-venv/Scripts/python.exe
S=D:/choptuik-1331control/solver/matter/near_start.py
R1=D:/choptuik-large-d-raw2/I1331-control-win2
W=D:/choptuik-large-d-raw2/I1331-step3-win2/s1e11
big=$($NB largest.py $W | awk '{print $2}')
for p in "$R1 r12" "$W $big"; do
  set -- $p
  OMP_NUM_THREADS=1 timeout 1800 $NB $S evolve --init=$R1/initpw_4096.npz --out=$1/lin_$2_1e-10_4096.npz --replay=$R1/ctrlpw_4096.npz --ray-k=30 --x0=1.15 --kend=8 --threads=1 --bump=1e-10 --shape=$1/basis_$2.npz > $1/lin_$2_1e-10_4096.log 2>&1 &
done
wait
echo "lin done $(date -u '+%H:%M')"
