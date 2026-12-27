"""diff.py A B: the largest difference between two state files' omega and coefficients."""
import sys
from decimal import Decimal, getcontext

getcontext().prec = 90


def load(path):
    words = open(path).read().split()
    return words[:3], [Decimal(x) for x in words[3:]]


(ha, a), (hb, b) = load(sys.argv[1]), load(sys.argv[2])
assert ha[:2] == hb[:2] and len(a) == len(b), (ha, hb, len(a), len(b))
d = [abs(x - y) for x, y in zip(a, b)]
i = max(range(len(d)), key=d.__getitem__)
print(f"omega differs by {float(d[0]):.3e}, largest difference {float(d[i]):.3e} at word {i} of {len(d)}")
