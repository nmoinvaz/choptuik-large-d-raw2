exec(open('D:/choptuik-moderule-out/t_next.py').read())
def exact_data(om, th):
    p = acb(-2 * th).exp()
    q = (-arb.pi() * (1 - p).elliptic_k() / p.elliptic_k()).exp().real
    s8 = 2 * arb(2).sqrt()
    return harm({m: acb(om) * acb((-1) ** ((m - 1) // 2) * s8 * q.sqrt() ** m / (1 - q ** m)) for m in range(1, M + 1, 2)})
a = st.a
C = closed(a)
out = {}
for Om in (1000, 2000):
    t = time.time()
    c = evolve(exact_data(arb(Om), th0), arb(Om), a * w * w / (Om * Om))
    out[Om] = [(c[j] - C[j]) * Om * Om for j in range(J + 1)]
    print(Om, f'{time.time()-t:.0f} s', ' '.join(f'{j}:{float(out[Om][j].mid()):.6g}' for j in (1, 2, 3, 5, 10, 15, 20, 30, 40, 50) if j <= J))
