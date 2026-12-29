import csv,collections,sys
sys.path.insert(0,'/home/nathan/Worktrees/choptuik-large-d/fintones/solver/proof')
import la,numpy as np
T=collections.defaultdict(dict)
for r in csv.DictReader(open('mode_tones_table.csv')): T[int(r['solution'])][int(r['dot'])]=r
om={k:float(open(f'/home/nathan/Source/out-fintones/states_inf/n{k}.txt').read().split('\n')[1]) for k in range(2,11)}
for col in ('growth_solved','growth_averaged','growth_corrected'):
    ks=[k for k in range(4,11) if 1 in T[k] and 2 in T[k]]
    y={k:float(T[k][1][col]) for k in ks}
    print(col,{k:round(y[k],4) for k in ks})
    for name,g in (('1/k',lambda k:1/k),('1/w2',lambda k:1/om[k]**2)):
        tr=[k for k in ks if k<=8]
        b,c=la.polyfit(np.array([g(k) for k in tr]),np.array([y[k] for k in tr]),1)
        print('  ',name,'limit %.4f slope %.4f'%(c,b),'miss at 9,10:',[round(c+b*g(k)-y[k],4) for k in ks if k>8])
