"""|Y_(0,1)/Y_(0,0)| and the phase of Y_(0,1)/Y_(0,0)^3 of the kept states named."""
import gzip, shutil, sys, tempfile, importlib.util
import numpy as np
s = importlib.util.spec_from_file_location("tq", "C:/Users/nathan/Source/out-tailfac/queue.py")
m = importlib.util.module_from_spec(s); s.loader.exec_module(m)
sys.path.insert(0, m.CODE)
import ladder_climb as lc
for p in sys.argv[1:]:
    with tempfile.TemporaryDirectory(dir=m.O) as t:
        with gzip.open(p, "rb") as f, open(t + "/s", "wb") as o:
            shutil.copyfileobj(f, o)
        Y = lc.read(t + "/s")[4]
    y = Y[0]
    print("%.5f %.4f" % (abs(y[1] / y[0]), np.angle(y[1] / y[0] ** 3)), p.replace("\\", "/").split("out-tailfac/")[-1])
