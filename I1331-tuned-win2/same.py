import json, sys
import numpy as np
a, b = np.load(sys.argv[1]), np.load(sys.argv[2])
ma, mb = json.loads(str(a["meta"])), json.loads(str(b["meta"]))
keys = ("outcome", "why", "t_end", "deep_mu", "max_mu", "end", "zeros", "steps")
print(sys.argv[2], "same:", all(ma[k] == mb[k] for k in keys) and np.array_equal(a["hist"], b["hist"], equal_nan=True)
      and np.array_equal(a["centre"], b["centre"], equal_nan=True))
