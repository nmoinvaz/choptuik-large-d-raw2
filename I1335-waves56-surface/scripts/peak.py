# run a script and print its peak working set at the end
import ctypes, os, runpy, sys, time
from ctypes import wintypes


class C(ctypes.Structure):
    _fields_ = [("cb", wintypes.DWORD), ("faults", wintypes.DWORD)] + [(n, ctypes.c_size_t) for n in ("peak", "ws", "a", "b", "c", "d", "page", "peakpage")]


def peak():
    k = ctypes.windll.kernel32
    k.GetCurrentProcess.restype = wintypes.HANDLE
    k.K32GetProcessMemoryInfo.argtypes = [wintypes.HANDLE, ctypes.c_void_p, wintypes.DWORD]
    c = C()
    c.cb = ctypes.sizeof(c)
    k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb)
    return c.peak / 2**30


sys.argv = sys.argv[1:]
sys.path.insert(0, os.path.dirname(os.path.abspath(sys.argv[0])))
t = time.time()
try:
    runpy.run_path(sys.argv[0], run_name="__main__")
finally:
    print("peak %.2f GB, %.0f s" % (peak(), time.time() - t), flush=True)
