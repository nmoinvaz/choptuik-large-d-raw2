"""a random vector for the first zero on the 96-point state, at the rate found on 64 points"""
import numpy as np
n=70*96
with open("v_g96.bin","wb") as f:
    np.array([1,n],"<u8").tofile(f); np.concatenate([[0.6306019478154726,0.0],np.random.default_rng(5).uniform(-1,1,n),np.zeros(n)]).astype("<f8").tofile(f)
