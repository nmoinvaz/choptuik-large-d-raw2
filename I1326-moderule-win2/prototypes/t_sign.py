exec(open('D:/choptuik-moderule-out/t_next3.py').read())
# planted perturbation: c -> c + h S^2/(1+S)^2/omega^2, the linear formula against nu recomputed
C, nu0, out = R.predict_solution(6)
lam, t1, t2 = out[2]
pl = lambda S: S ** 2 / (1 + S) ** 2
h = 0.05
C2 = R.Closed(6); base_c = C2.c
C2.c = lambda u: base_c(u) + h * pl(C2.w ** 2 * np.asarray(u, complex) / 2) / C2.w ** 2
a = R.Chain(C, lam).nu(lam); b = R.Chain(C2, lam).nu(lam)
d, _, near = dnu(C, C.th0, lam, t1, t2, 96, plant=lambda S: h * pl(S))
print('recomputed', b - a, 'formula', d, 'near piece', near)
