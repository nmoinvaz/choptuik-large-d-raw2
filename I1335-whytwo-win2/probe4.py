import sys, numpy as np
sys.path.insert(0, 'D:/choptuik-whytwo/solver/newmath')
import why_two as w
dirs = {"in": "D:/choptuik-whytwo-out/in/states", "d5": "D:/choptuik-whytwo-out/in/holes"}
bg = w.Bg(w.state_path(4.0, dirs)); om=bg.om
a, l = 0.53481849, 1.109375
g = w.Border(bg, 16, a, om, l)
b=om
for it in range(8):
    f = g(a+1j*b, l); d=1e-5
    gl=(g(a+1j*b, l+d)-f)/d; gb=(g(a+1j*(b+d), l)-f)/d
    db,dl=np.linalg.solve([[gb.real,gl.real],[gb.imag,gl.imag]], [-f.real,-f.imag])
    sv=np.linalg.svd(g.matrix(a+1j*b,l),compute_uv=False)
    print(it, b-om, l, abs(f), db, dl, sv[-1]/sv[-2], 'gb', gb, 'gl', gl, flush=True)
    s=min(1,0.03/max(abs(db),abs(dl))); b+=s*db; l+=s*dl
for bb, ll in ((om, 1.106), (om,1.109375), (om,1.112)):
    lam, ok, p, fixed, ratio = w.solve(bg, ll, a+1j*bb, J=16, tol=1e-9)
    print('at l', ll, lam, lam.imag-om, ok, ratio)
    lam, ok, p, fixed, ratio = w.solve(bg, ll, a+0.02+1j*bb, J=16, tol=1e-9)
    print('  other start', ll, lam, lam.imag-om, ok, ratio)
