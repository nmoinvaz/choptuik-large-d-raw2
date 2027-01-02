"""Lagrange weights of a start's fields, in 1/omega^2 as ladder_climb.py leap takes them"""
import numpy as np

UP = "/Users/nathan/Source/out-k500/up"
head = lambda m: float(open(f"{UP}/n{m}.txt").read(200).split()[3])
w = {m: head(m) for m in (90, 100, 110, 125)}
fit = np.polyfit(np.sqrt(np.array([101.0, 111, 126])) - np.sqrt(126), [w[m] ** 2 for m in (100, 110, 125)], 2)
w[137] = float(np.sqrt(np.polyval(fit, np.sqrt(138) - np.sqrt(126))))
for near, n in (((90, 100, 110), 125), ((100, 110, 125), 137), ((100, 110, 125), 150)):
    t = {m: w[m] ** -2 for m in near}
    wn = w[n] if n in w else 18.488262
    L = [np.prod([(wn**-2 - t[j]) / (t[m] - t[j]) for j in near if j != m]) for m in near]
    print(f"{n} from {near}: weights {' '.join(f'{x:+.2f}' for x in L)}")
