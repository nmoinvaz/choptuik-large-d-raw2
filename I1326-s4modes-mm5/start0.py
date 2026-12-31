"""three further random vectors at the first zero's interpolated start: Newton from the vector of seed 1 went over to the second zero"""
import numpy as np
n=4480
for s in (2,3,4):
    rng=np.random.default_rng(s)
    with open(f"v_f{s}.bin","wb") as f:
        np.array([1,n],"<u8").tofile(f)
        np.concatenate([[0.6255,0.0],rng.uniform(-1,1,n),np.zeros(n)]).astype("<f8").tofile(f)
