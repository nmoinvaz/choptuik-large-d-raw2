"""stands in for the Unix module on Windows: the peak memory of this process, in KB as on Linux"""
import collections, ctypes, ctypes.wintypes as w
RUSAGE_SELF = 0
class _C(ctypes.Structure): _fields_ = [("cb", w.DWORD), ("faults", w.DWORD)] + [(n, ctypes.c_size_t) for n in ("peak", "now", "a", "b", "c", "d", "page", "peakpage")]
def getrusage(who):
    k = ctypes.WinDLL("kernel32"); k.GetCurrentProcess.restype = w.HANDLE; k.K32GetProcessMemoryInfo.argtypes = [w.HANDLE, ctypes.POINTER(_C), w.DWORD]
    c = _C(); c.cb = ctypes.sizeof(c); k.K32GetProcessMemoryInfo(k.GetCurrentProcess(), ctypes.byref(c), c.cb); return collections.namedtuple("r", "ru_maxrss")(c.peak // 1024)
