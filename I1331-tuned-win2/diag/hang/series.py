import sys, time
import numpy as np
sys.path.insert(0, "D:/choptuik-1331control/solver/matter")
import near_tuned as nt

real = nt.Engine.advance
state = dict(n=0, t0=time.time(), last=time.time(), rows=[])
def advance(self, th, tl, chunk, stop=1e30):
    out = real(self, th, tl, chunk, stop)
    state["n"] += 1
    state["rows"] = (state["rows"] + [(out[0], self.edge, self.n, out[3], len(out[2]), self.inside())])[-6:]
    now = time.time()
    if now - state["last"] > 10:
        state["last"] = now
        print(f"{now - state['t0']:6.0f} s, look {state['n']}: t {out[0]!r} end {self.edge:.3e} cells {self.n} "
              f"inside {self.inside()} status {out[3]} steps {len(out[2])}", flush=True)
    if state["n"] >= 1000 and state["n"] % 200 == 0:
        i, mu = self.inside(), self.mu
        al = self.metric[2]
        al = al[0] if al.ndim > 1 else al
        far = max(i - 32, 1)
        print(f"look {state['n']}: t {out[0]!r} deep 2m/r {mu[:far].max():.9f}, largest in the margin {mu[i:self.n].max():.7f}, "
              f"largest alpha up to the end {al[:i].max() / al[0]:.3e}, in the margin {al[i:self.n].max() / al[0]:.3e}", flush=True)
    if now - state["t0"] > 100:
        print("last looks (t, end, cells, status, steps, inside):")
        for r in state["rows"]:
            print(" ", r)
        raise SystemExit
    return out
nt.Engine.advance = advance
nt.evolve("st/s2_K1024.npz", float(sys.argv[1]), E=1e-5, zeros=40, log=lambda m: print(m, flush=True))
print("ended")
