"""rv.py: the scalar-mode checks and their controls, three at a time; run in ~/Source/rv-scalar (repo/, low2/, s2b/, log/)"""
import concurrent.futures, os, subprocess, sys, time
H = os.path.expanduser("~/Source/rv-scalar"); O = H + "/log"; L = "--states=" + H + "/low2"; S = "--states=" + H + "/s2b"
os.makedirs(O, exist_ok=True)
JOBS = {
    "m2_70": ["modes", "2", "70", L, f"--csv={O}/m2_70.csv"],
    "m2_100": ["modes", "2", "100", L, f"--csv={O}/m2_100.csv"],
    "t70": ["translation", "70", L, "--J=46", "--M=17"],
    "bg100": ["bgcheck", H + "/low2/first_100.npz", "--J=24"],
    "bg100_norm": ["bgcheck", H + "/low2/first_100.npz", "--J=24", "--mutate=norm"],
    "t100": ["translation", "100", L, "--J=38", "--M=15"],
    "t100_coupling": ["translation", "100", L, "--J=38", "--M=15", "--mutate=coupling"],
    "t100_gauge": ["translation", "100", L, "--J=38", "--M=15", "--mutate=gauge"],
    "t50": ["translation", "50", L, "--J=46", "--M=17"],
    "m3_70": ["modes", "3", "70", L, f"--csv={O}/m3_70.csv"],
    "s3_10000": ["modes", "3", "10000", "--solution=second", S, f"--csv={O}/s3_10000.csv"],
    "s2_2002": ["modes", "2", "2002", "--solution=second", S, f"--csv={O}/s2_2002.csv"],
}


def one(name):
    b = time.time()
    with open(f"{O}/{name}.log", "w") as f:
        rc = subprocess.run(["nice", "-n", "10", sys.executable, "mode_scalar.py", *JOBS[name]], cwd=H + "/repo/solver/inner_conv", stdout=f, stderr=subprocess.STDOUT,
                            env={**os.environ, "OPENBLAS_NUM_THREADS": "2", "VECLIB_MAXIMUM_THREADS": "2"}).returncode
    with open(O + "/rc.txt", "a") as f: f.write(f"{name} rc {rc} {time.time() - b:.0f} s\n")


with concurrent.futures.ThreadPoolExecutor(3) as ex: list(ex.map(one, JOBS))
open(O + "/end.txt", "w").write("end\n")
