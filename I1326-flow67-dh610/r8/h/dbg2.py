import numpy as np, os
from dss import *
for xc in ('0.04','0.02'):
  os.environ['FLOW_XC']=xc
  for key in ((7,11.75),(7,9.3)):
    d=Dss(key); print(xc,key,'worst',d.worst,flush=True)
    for t0 in (0.0,1.0,2.0): R=d.ray(t0)[-1]; print('  t0',t0,'end lr',R[-1,1],flush=True)
