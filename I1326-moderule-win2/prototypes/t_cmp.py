exec(open('D:/choptuik-moderule-out/t_next2.py').read().split("a = st.a")[0])
a = st.a
C = closed(a); avg, _ = T.background(st, J)
c = evolve(exact_data(arb(1000), th0), arb(1000), a * w * w / 1000 ** 2)
print('solution', k, 'omega', float(w), 'a', float(a), 'theta0', float(th0))
for j in range(1, J + 1):
    pen = float(((c[j] - C[j]) * 10 ** 6).mid()); own = float(((avg[j] - C[j]) * w * w).mid())
    if j <= 20 or j % 5 == 0:
        print(j, f'state {own:+.5f}  pendulum {pen:+.6g}  closed {float(C[j].mid()):+.3e}')
