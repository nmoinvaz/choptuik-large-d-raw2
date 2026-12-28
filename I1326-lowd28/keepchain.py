"""keepchain.py LEVEL <arguments of log_chain.py>: log_chain.py with the start's coefficients cut at LEVEL of the largest instead of 1e-20"""
import os, runpy, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "tool")); import log_colloc as lc
level = float(sys.argv[1]); lc.Log.keep = property(lambda s: level, lambda s, v: None); sys.argv = sys.argv[1:]; sys.argv[0] = "log_chain.py"; print("start cut at", level, flush=True)
runpy.run_path(os.path.join(sys.path[0], "log_chain.py"), run_name="__main__")
