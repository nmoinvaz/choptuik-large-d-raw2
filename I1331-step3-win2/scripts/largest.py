import sys, numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_start as ns
for f in sys.argv[1:]:
    print(f, ns.largest_image(np, f, 4096)[0])
