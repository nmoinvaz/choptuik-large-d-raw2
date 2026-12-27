"""perturb.py STATE OUT: scale each coefficient by 1 + 1e-4 U(-1, 1), seed 1."""
import random
import sys
from decimal import Decimal, getcontext

getcontext().prec = 90
lines = open(sys.argv[1]).read().split("\n")
rng = random.Random(1)
out = lines[:2]
out += [str(Decimal(x) * (1 + Decimal(1e-4 * rng.uniform(-1, 1)))) if x else x for x in lines[2:]]
open(sys.argv[2], "w").write("\n".join(out))
