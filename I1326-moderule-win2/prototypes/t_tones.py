exec(open('D:/choptuik-moderule-out/t_next2.py').read().split("a = st.a")[0])
a = st.a
rows = [r for r in csv.DictReader(open('D:/choptuik-moderule/solver/newmath/mode_tones_table.csv')) if int(r['solution']) == k]
AVG = [complex(float(r['growth_averaged']) - 2, float(r['freq_averaged'])) for r in rows]
flint.ctx.prec = 1000
C = closed(a); avg, _ = T.background(st, J)
c = evolve(exact_data(arb(1000), th0), arb(1000), a * w * w / 1000 ** 2)
pen = [(c[j] - C[j]) * 10 ** 6 if j <= 16 else arb(0) for j in range(J + 1)]
own = [(avg[j] - C[j]) * w * w for j in range(J + 1)]
flint.ctx.prec = 240
def run(name, c0):
    t = time.time()
    z = T.tones(c0, a, J, 3e-3)
    near = [min(z, key=lambda y: abs(y - q)) if z else 1e9 for q in AVG]
    miss = [abs(y - q) for y, q in zip(near, AVG)]
    print(f'{name:28s} mean {np.mean(miss):.4f} max {max(miss):.4f} dot1 {miss[0]:.3f} top {miss[-1]:.3f}  {len(z)} tones, {time.time()-t:.0f} s', flush=True)
def cut(d, jc):
    return [C[j] + (d[j] / (w * w) if j <= jc else 0) for j in range(J + 1)]
print('solution', k, 'J', J, 'M', M)
run('stored', avg)
run('closed', C)
for jc in (6, 10):
    run(f'closed + pendulum c2 to {jc}', cut(pen, jc))
for jc in (6, 10, 20, 40, J):
    run(f'closed + stored diff to {jc}', cut(own, jc))
