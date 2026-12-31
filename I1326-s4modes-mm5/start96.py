"""random vectors for two of the seven on the 96-point state, at the rates found on 64 points"""
import numpy as np
n=70*96
for name,r in (("p",1.4379630135533725),("q",3.8377967197544636)):
    with open(f"v_{name}96.bin","wb") as f:
        np.array([1,n],"<u8").tofile(f)
        np.concatenate([[r,0.0],np.random.default_rng(5).uniform(-1,1,n),np.zeros(n)]).astype("<f8").tofile(f)
