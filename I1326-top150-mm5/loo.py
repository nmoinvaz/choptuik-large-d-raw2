"""each solved state predicted from others: Y at power 0, error by harmonic row"""
import numpy as np

from planted import S, err, pad

rows = lambda d: " ".join(f"{abs(v):.0e}" for v in d[0, :9])
for n, near in ((100, (60, 70, 80, 90, 110)), (100, (70, 80, 90, 110, 125)), (110, (70, 80, 90, 100, 125)),
                (110, (60, 70, 80, 90, 100)), (90, (70, 75, 80, 100, 110)), (125, (65, 70, 80, 90, 100)),
                (125, (70, 80, 90, 100, 110)), (125, (75, 80, 90, 100, 110)), (137, (70, 80, 90, 100, 110)),
                (137, (75, 90, 100, 110, 125)), (137, (80, 90, 100, 110, 125))):
    dw, e, d = err(n, near)
    print(f"{n:3d} from {str(near):24s} omega {dw:+.1e}  Y {np.abs(d[0]).max():.1e}  rows {rows(d)}")
print("truth rows of Y, 125:", rows(pad(S[125][1])), "| 137:", rows(pad(S[137][1])))
