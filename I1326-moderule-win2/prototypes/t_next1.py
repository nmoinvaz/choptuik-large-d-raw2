exec(open('D:/choptuik-moderule-out/t_next.py').read())
a = st.a
avg, _ = T.background(st, J)
t = time.time()
Ys = st.Y_polys(0)[0]
own = [acb(0)] * (2 * L + 1)
cs = Ys.coeffs()
for i, v in enumerate(cs):
    m = i - st.L
    if abs(m) <= M:
        own[m + L] = v
c_own = evolve(acb_poly(own), w, a)
print('control: recursion from the state data, |c0 diff| at powers 1, 10, 40, J:', [f"{abs(float((c_own[j]-avg[j]).mid())):.1e}" for j in (1, 10, 40, J)], f"{time.time()-t:.0f} s")
P = evolve(pendulum_data(w), w, a)
C = closed(a)
for j in (1, 2, 3, 10, 40):
    print(j, 'avg %.8g closed %.8g pendulum %.8g' % (float(avg[j].mid()), float(C[j].mid()), float(P[j].mid())))
