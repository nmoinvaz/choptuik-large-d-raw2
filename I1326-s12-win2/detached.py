"""The last series checks of solution 12, detached from any terminal: detached.py NAME [NAME ...], one job after the other.

A job that is done (its log, check_NAME.log or det_NAME.log, has a line "exit N") is skipped.  A job that runs already under another parent is
waited for.  Anything else is run from the start, to det_NAME.log.  Running the same line again is therefore the restart.
Stop rule: the solver ends when solved or after 20 Newton steps; each job is also killed, with its children, after 6 hours."""
import ctypes
import glob
import os
import subprocess
import sys
import time

O = "C:/Users/nathan/Source/out-s12"
W = "D:/Worktrees/choptuik-large-d/s12/solver/inner_conv"
PY = "D:/choptuik-lowd28/venv/Scripts/python.exe"
CAP = 6 * 3600
HIDDEN = 0x08000000                                              # no console window
M121 = O + "/walk12/checks/D20_M121_J3400_a0.036642_off0/states/s12_D20_M121_J3400_a0.036642.txt"
D21 = O + "/walk12/checks/D21_M105_J2700_a0.036642_off0/states/s12_D21_M105_J2700_a0.036642.txt"
JOBS = {"D20M121J": (M121, "20", "--J=3800"), "D20M121off": (M121, "20", "--off=1e-5"), "D21J3000": (D21, "21", "--J=3000"),
        "D21M113": (O + "/walk12/checks/D21_M105_J3000_a0.036642_off0/states/s12_D21_M105_J3000_a0.036642.txt", "21", "--M=113")}


def say(text):
    with open(O + "/detached.log", "a", encoding="utf-8", newline="\n") as f:
        f.write(time.strftime("%Y-%m-%d %H:%M UTC ", time.gmtime()) + f"pid {os.getpid()}: {text}\n")


def done(name):
    for p in (f"{O}/check_{name}.log", f"{O}/det_{name}.log"):
        if os.path.isfile(p):
            with open(p, encoding="utf-8", errors="replace") as f:
                if any(line.startswith("exit ") for line in f): return True
    return False


def alive(name):
    """the pid of a python that runs this job now, or None"""
    state, _, option = JOBS[name]
    query = ("Get-CimInstance Win32_Process -Filter \"Name='python.exe'\" | Where-Object { $_.CommandLine -like '*s12_walk.py again*"
             + os.path.basename(state) + "*" + option + "*' } | ForEach-Object { $_.ProcessId }")
    found = subprocess.run(["powershell", "-NoProfile", "-Command", query], capture_output=True, text=True, creationflags=HIDDEN).stdout.split()
    return int(found[0]) if found else None


def wait(pid):
    k = ctypes.windll.kernel32
    h = k.OpenProcess(0x00100000, False, pid)                    # SYNCHRONIZE
    if h:
        k.WaitForSingleObject(h, CAP * 1000); k.CloseHandle(h)


def run(name):
    state, D, option = JOBS[name]
    env = dict(os.environ, LADDER=O + "/target/release/ladder.exe", OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1", THREADS="2" if name.startswith("D21") else "4", TEMP=O + "/tmp", TMP=O + "/tmp")
    os.makedirs(O + "/tmp", exist_ok=True)
    with open(f"{O}/det_{name}.log", "w", encoding="utf-8") as log:
        child = subprocess.Popen([PY, "-u", W + "/s12_walk.py", "again", O + "/walk12", state, D, option, "--f64=0"], cwd=W, env=env,
                                 stdout=log, stderr=subprocess.STDOUT, creationflags=HIDDEN)
        say(f"{name} started as pid {child.pid}")
        try:
            code = child.wait(CAP)
        except subprocess.TimeoutExpired:
            subprocess.run(["taskkill", "/T", "/F", "/PID", str(child.pid)], creationflags=HIDDEN); code = "capped"
    with open(f"{O}/det_{name}.log", "a", encoding="utf-8", newline="\n") as f: f.write(f"exit {code}\n")
    say(f"{name} ended, exit {code}")


if __name__ == "__main__":
    say("runner up: " + " ".join(sys.argv[1:]))
    for name in sys.argv[1:]:
        if done(name): say(f"{name} done already"); continue
        pid = alive(name)
        if pid:
            say(f"{name} runs as pid {pid}, waiting for it"); wait(pid); time.sleep(30)          # its shell writes the exit line after it
            if done(name): say(f"{name} done"); continue
            say(f"{name} ended without an exit line")
        run(name)
    say("runner done")
