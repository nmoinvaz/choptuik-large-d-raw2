# bits.sh: the starting data of one state at 200 bits and 32 decimals, and at 640 bits and 90 decimals; prints the largest differences
cd ~/Source/out-1332k/moreM || exit 1; mkdir -p bits; C=~/Worktrees/choptuik-large-d/wip-i1332-fast/solver/cauchy; P=~/Source/venv-1326k/bin/python
gsed -e 's/^BITS = 200/BITS = int(os.environ.get("OUTER_BITS", "200"))/' -e 's/:\.32f}/:.{DEC}f}/g' $C/cone_states.py | gsed '/^BITS = /a DEC = int(os.environ.get("OUTER_DECIMALS", "32"))' > $C/cone_bits.py
one() { t=$1; s=$2; D=$3; st=$4; head -1 ../data/cone_data.csv > bits/$t.$5.csv; OUTER_BITS=$5 OUTER_DECIMALS=$6 OUTER_CONE=$PWD/bits/$t.$5.csv $P $C/cone_bits.py add $s:128:$st | cut -c1-140; }
one s11h97 11 96.5449 st2/s11_D96.5449_M97_J250.txt 200 32 & one s11h97 11 96.5449 st2/s11_D96.5449_M97_J250.txt 640 90 &
one s11h113 11 96.5449 st2/s11_D96.5449_M113_J250.txt 200 32 & one s11h113 11 96.5449 st2/s11_D96.5449_M113_J250.txt 640 90 &
one s5 5 79.0366 st/s5_D79.0366_M41_J210_a0.065.txt 200 32 & one s5 5 79.0366 st/s5_D79.0366_M41_J210_a0.065.txt 640 90 & wait
$P - <<'Q'
import csv, mpmath as mp
mp.mp.dps = 120
for t in ("s11h97", "s11h113", "s5"):
    a, b = ([mp.mpf(r["m"]) for r in csv.DictReader(open(f"bits/{t}.{n}.csv"))] for n in (200, 640)); d = [abs(x - y) for x, y in zip(a, b)]
    print(t, len(a), len(b), "largest difference", mp.nstr(max(d), 3), "at", d.index(max(d)), "largest m", mp.nstr(max(map(abs, b)), 4), "last m", mp.nstr(b[-1], 3))
a, b = ([mp.mpf(r["m"]) for r in csv.DictReader(open(f"bits/{t}.640.csv"))] for t in ("s11h97", "s11h113")); d = [abs(x - y) for x, y in zip(a, b)]; print("h97 against h113", mp.nstr(max(d), 3), "at", d.index(max(d)), [mp.nstr(v, 2) for v in d[::16]])
Q
