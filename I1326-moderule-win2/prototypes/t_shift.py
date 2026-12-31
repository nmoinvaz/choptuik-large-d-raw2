import sys, csv, numpy as np
sys.path.insert(0, 'D:/choptuik-moderule/solver/newmath')
import mode_rule as R
T = list(csv.DictReader(open('D:/choptuik-moderule/solver/newmath/mode_tones_table.csv')))
for sh in (-0.1, 0.0, 0.1, 0.2):
    for k in (6, 10):
        try:
            C, nu0, out = R.predict_solution(k, shift=sh)
        except RuntimeError as e:
            print(sh, k, e); continue
        rows = [r for r in T if int(r['solution']) == k]
        d = [out[k - 1 - int(r['dot'])][0] - complex(float(r['growth_averaged']) - 2, float(r['freq_averaged'])) for r in rows]
        print(f'shift {sh:+.2f} solution {k}: mean miss {np.mean(np.abs(d)):.4f}; rule - averaged at dot 1 {d[0]:.3f}, top {d[-1]:.3f}')
