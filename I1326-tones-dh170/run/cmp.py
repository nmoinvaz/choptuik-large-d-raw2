import sys,csv
sys.argv=['x']
sys.path.insert(0,'~/Worktrees/choptuik-large-d/tones/solver/newmath')
import mode_tones as m
import numpy as np
def solved(k,w):
    if k<=11: return np.array([(g,i+w) for g,i,_ in m.table_row_dots(k,w)])
    return np.array([(g,sw+w) for g,sw,_ in m.chain_dots(k)])
def cor(k):
    r=[(float(x['cor_re'])+2,float(x['cor_im']),float(x['avg_re'])+2,float(x['avg_im'])) for x in csv.DictReader(open(f'run/cor_{k}.csv'))]
    return np.array(r[1:])   # drop front tone
W={6:5.372918166,10:6.2621559,12:6.648326780635,15:7.177616756825}
for k in (6,10,12,15):
    s=solved(k,W[k]); c=cor(k); n=min(len(s),len(c))
    s=s[:n]; c=c[:n]
    ds=np.diff(s,axis=0); dc=np.diff(c[:,:2],axis=0); da=np.diff(c[:,2:],axis=0)
    # dot j -> j+1, from dot 2
    f=lambda d,col: d[1:,col].mean()
    print(k,'n',n,'solved step %.4f %.4f  corrected %.4f %.4f (%+.1f%%,%+.1f%%)  averaged %.4f %.4f (%+.1f%%,%+.1f%%)'%(f(ds,0),f(ds,1),f(dc,0),f(dc,1),100*(f(dc,0)/f(ds,0)-1),100*(f(dc,1)/f(ds,1)-1),f(da,0),f(da,1),100*(f(da,0)/f(ds,0)-1),100*(f(da,1)/f(ds,1)-1)))
    print('   max miss corrected %.4f (dot 1 %.4f)'%(max(abs(complex(*(c[j,:2]-s[j]))) for j in range(1,n)),abs(complex(*(c[0,:2]-s[0])))))
