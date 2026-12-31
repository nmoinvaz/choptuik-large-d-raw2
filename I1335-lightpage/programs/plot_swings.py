#!/usr/bin/env python3
"""plot_swings.py swings.txt OUT.svg : full swings of light around its ring in half an echo (gravity averaged over the half echo) against D, with the D where each pair of rings really ends"""
import re, sys, math
import numpy as np
sys.path.insert(0,'~/Source/choptuik-large-d/hp')
from data_graphs import Svg, SERIES, INK, INK_SOFT, GRID
from solution_colors import ramp
ENDS={1:[3.46268],2:[3.7412,3.33829],3:[3.87042,3.50520,3.25372]}; C={1:SERIES[0],2:SERIES[1],3:SERIES[2]}; pts={1:{},2:{},3:{}}; right=[0,0]; wrong=[]
for l in open(sys.argv[1]):
    if 'inverse' not in l: continue
    s,D=re.match(r's(\d) D ([\d.]+)',l).groups(); s=int(s); D=float(D); m=re.search(r'swings ([\d.]+)',l); v=float(m[1]) if m else None; k=int(re.search(r'pairs (\d)',l)[1]); pts[s][D]=v; p=0 if v is None else 1+int(v); right[p==k]+=1
    if p!=k: wrong.append((s,D,v,k))
print('rule right at',right[1],'of',sum(right),'| wrong at',sorted(wrong))
W=940; s=Svg(W); x0,x1,y0,y1=80,690,118,470; X=lambda d: x0+(x1-x0)*(d-3.08)/(3.92-3.08); Y=lambda v: y1-(y1-y0)*v/2.6
s.text(24,36,"Why a higher solution has more pairs of light rings",21,INK,weight="bold")
s.text(24,60,"How often light swings back and forth around its ring during half an echo, against the dimension. Dots: computed in averaged gravity.",13.5)
s.text(24,80,"Diamonds: where a pair of rings really ends. If the idea were exact, each diamond would sit on a whole number.",13.5)
for d in (3.1,3.2,3.3,3.4,3.5,3.6,3.7,3.8,3.9): s.line(X(d),y0,X(d),y1,GRID); s.text(X(d),y1+20,f"{d:.1f}",12.5,anchor="middle",tabular=True)
for v in (0,.5,1,1.5,2,2.5): w=v in (0,1,2); s.line(x0,Y(v),x1,Y(v),INK if w else GRID,1.8 if w else 1); s.text(x0-9,Y(v)+4,f"{v:g}",12.5,INK if w else INK_SOFT,anchor="end",tabular=True)
s.text((x0+x1)/2,y1+44,"spacetime dimension D",13.5,INK,anchor="middle"); s.add(f'<text x="30" y="{(y0+y1)/2}" font-size="13.5" fill="{INK}" text-anchor="middle" transform="rotate(-90 30 {(y0+y1)/2})">full swings around the ring in half an echo</text>')
for v,t in ((.5,"room for 1 pair"),(1.5,"room for 2 pairs"),(2.3,"room for 3 pairs")): s.text(x1+14,Y(v)+5,t,13.5,INK_SOFT)
at={}
for k in (1,2,3):
    P=sorted((d,v) for d,v in pts[k].items() if v is not None); last=ENDS[k][0]; line=P+[(last,0.0)]
    s.add(f'<polyline fill="none" stroke="{C[k]}" stroke-width="2.4" points="'+" ".join(f"{X(d):.1f},{Y(v):.1f}" for d,v in line)+'"/>')
    for d,v in P: s.add(f'<circle cx="{X(d):.1f}" cy="{Y(v):.1f}" r="5" fill="{C[k]}" stroke="#ffffff" stroke-width="1"/>')
    for i,e in enumerate(ENDS[k]):
        v=0.0 if i==0 else float(np.interp(e,[d for d,_ in P],[w for _,w in P])); at[k,i]=v; x,y=X(e),Y(v); s.add(f'<polygon points="{x:.1f},{y-10:.1f} {x+10:.1f},{y:.1f} {x:.1f},{y+10:.1f} {x-10:.1f},{y:.1f}" fill="{C[k]}" stroke="#ffffff" stroke-width="2"/>'); s.text(x+13,y-9,f"D = {e:.3f}",12.5,INK,anchor="start",weight="bold")
    whole=[float(np.interp(-n,[-w for _,w in P],[d for d,_ in P])) for n in (1,2) if P[0][1]>n]; print('solution',k,'swings at the ends',[round(at[k,i],2) for i in range(len(ENDS[k]))],'whole numbers at D',[round(w,3) for w in whole])
s.text(X(3.215),Y(.86)+0,"solution 1",13.5,C[1],weight="bold"); s.text(X(3.105),Y(2.02)-0,"solution 2",13.5,C[2],weight="bold"); s.text(X(3.225),Y(2.42),"solution 3",13.5,C[3],weight="bold")
open(sys.argv[2],'w').write(s.finish(y1+66))
