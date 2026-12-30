import csv,sys
rows=list(csv.DictReader(open('/home/nathan/Worktrees/choptuik-large-d/nulledge/solver/matter/data/near_null_edges.csv')))
g={}
for r in rows:
    g.setdefault((r['spec'],int(r['N'])),{})[round(float(r['gate']),3)]=r
names={'s1:c:1':'scale family, solution 1','FIXED:s1:a:1:0.1':'fixed bump a, solution 1','s1:b:1':'bump b, solution 1','s2:a:0':'bump a, solution 2, cont 0','s2:a:1':'bump a, solution 2, cont 1','s2:b:0':'bump b, solution 2, cont 0','s2:b:1':'bump b, solution 2, cont 1'}
print('| set | N | runs | undecided at 2 % / 4.88 % / 6 % | neighbor pairs of different sides at 2 % / 4.88 % / 6 % |')
print('|---|---|---|---|---|')
for (s,N),d in sorted(g.items()):
    ks=sorted(d)
    print('| %s (`%s`) | %d | %s | %s | %s |'%(names.get(s,s),s,N,d[ks[0]]['runs'],' / '.join(d[k]['undecided'] for k in ks),' / '.join(d[k]['n_edges'] for k in ks)))
