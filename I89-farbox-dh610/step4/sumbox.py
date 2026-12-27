import sys,json
for l in open(sys.argv[1]):
    if l.startswith('{'):
        r=json.loads(l); t=r['test'] or {}; d=r['defect'] or {}
        print(r['variant'],'K',r['K'],'Kc',r['Kc'],'a %.4g bN %.4g bQ %.4g c %.4g dN %.4g dH %.4g adag %.3g kz2 %.5g'%(r['a'],r['bN'],r['bQ'],r['c'],r['dN'],r['dH'],r['adag'],r['kz2']),'| Z %.4f lam %.3f R %.3e margin %.4g closes %s | d %s rho %s tau %s'%(t.get('Z',0),t.get('lam',0),t.get('R',0),t.get('margin',0),r['closes'],d.get('d'),d.get('rho'),d.get('tau')))
    elif not l.startswith('node'): print(l.strip()[:200])
