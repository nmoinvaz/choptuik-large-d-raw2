"""scan.py BASE LO HI N [--J=60 --procs=4]: peaks of 1 - g for N strengths between LO and HI (edge = light ray from R1)"""
import sys, numpy as np
sys_argv = sys.argv[:]; import cone_run as C
from concurrent.futures import ProcessPoolExecutor
if __name__ == "__main__":
    lo, hi, N = float(C.A[1]), float(C.A[2]), int(C.A[3]); ps = [lo + (hi - lo) * i / (N - 1) for i in range(N)]
    with ProcessPoolExecutor(C.W) as ex:
        for p, (_, r) in zip(ps, ex.map(C.job, [(i, p) for i, p in enumerate(ps)])): print(f"{p:+.4e} {r['why']:8s} " + " ".join(f"{x:.4f}" for x in r["pk"]) + "  | " + " ".join(f"{x:.3f}" for x in r["per"]))
