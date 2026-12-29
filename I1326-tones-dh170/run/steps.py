import sys,csv
sys.argv=['x']
sys.path.insert(0,'~/Worktrees/choptuik-large-d/tones/solver/newmath')
import mode_tones as m
import numpy as np
W={6:5.372918166,10:6.2621559}
def avg(k):
    return [(float(r['growth']),float(r['im_L'])) for r in csv.DictReader(open(f'run/avg_{k}.csv')) if float(r['growth'])>2.1 and float(r['lam_im'])>5]
for k in (6,10):
    s=[(g,i) for g,i,_ in m.table_row_dots(k,W[k])]; a=avg(k)
    for name,d in (('solved',s),('averaged',a)):
        d=np.array(d); dd=np.diff(d,axis=0)
        print(k,name,'growth steps',np.round(dd[:,0],3),'freq steps',np.round(dd[:,1],3))
print('--- corrected')
for k in (6,10):
    s=np.array([(g,i+W[k]) for g,i,_ in m.table_row_dots(k,W[k])])
    c=np.array([(float(r['cor_re'])+2,float(r['cor_im'])) for r in csv.DictReader(open(f'run/cor_{k}.csv')) if float(r['avg_re'])>0.1 and float(r['avg_im'])>6])
    print(k,'n solved',len(s),'n corrected',len(c))
    n=min(len(s),len(c)); 
    # match by nearest
    for g,q in s:
        j=np.argmin(abs(c[:,0]-g)+abs(c[:,1]-q)); print('  solved %.4f %.4f corrected %.4f %.4f  miss %.4f'%(g,q,c[j,0],c[j,1],abs(complex(*c[j]-[g,q]))))
    for name,d in (('solved',s),('corrected',c)):
        dd=np.diff(d,axis=0); print(k,name,'growth steps',np.round(dd[:,0],3),'freq steps',np.round(dd[:,1],3))
