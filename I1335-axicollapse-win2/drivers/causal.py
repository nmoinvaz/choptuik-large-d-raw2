"linear model with cells interpolating from nodes at or inside their outer edge"
import sys, numpy as np, lin
from lin import lag, legendre01, power_weights

class Causal(lin.Scheme):
    def points(self, r, a):
        m = len(r); rq = []; rows = []; cell = []; wq = []
        for c in range(m-1):
            h = r[c+1]-r[c]
            count = self.q0 if c == 0 else self.q
            xg, wg = legendre01(count)
            pw = power_weights(xg, a) if c == 0 else None
            st = min(self.st, c+1+self.ahead, m); s = max(c+1+self.ahead - st, 0); s = min(s, m - st)
            for k in range(count):
                t = r[c] + h*xg[k]
                row = np.zeros(m); row[s:s+st] = lag(r[s:s+st], t)
                rows.append(row); rq.append(t); cell.append(c)
                wq.append(h**(a+1)*pw[k] if c == 0 else h*wg[k]*t**a)
        W = np.zeros((m, len(rq)))
        for j, c in enumerate(cell):
            W[c+1:, j] = wq[j]
        return np.array(rows), np.array(rq), W

if __name__ == '__main__':
    mod = sys.argv[1]
    if mod == 'parts':
        import lin2
    for st in (2, 4, 6):
        for ahead in (1, 2):
            for ko in (0.0, 0.5):
                sc = Causal(st=st, ko=ko); sc.ahead = ahead
                out = []
                for field, l in (('psi',0),('psi',2),('psi',4),('psi',6),('psi',8),('f',2),('f',4),('f',6),('f',8)):
                    g, node = lin.growth(sc, l, field)
                    out.append(f'{field}{l} {g:.3g}@{node}')
                print(f'{mod} st={st} ahead={ahead} ko={ko}', ' | '.join(out), flush=True)
