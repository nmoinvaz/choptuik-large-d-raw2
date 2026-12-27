import subprocess, sys, os
os.chdir(os.path.expanduser("~/wqball/solver/inner_conv")); PY = os.path.expanduser("~/venv/bin/python"); C = os.path.expanduser("~/outqball/centers"); K = os.path.expanduser("~/outqball/keep")
cmds = [
 ["check", "--n=60"], ["check", "--n=60", "--mutate=noadd"], ["check", "--n=60", "--mutate=zw"], ["check", "--n=60", "--mutate=eps10"],
 ["stored", K, "data/q_ball_stored.csv"], ["stored", K, "/tmp/q_ball_stored_mut.csv", "--mutate=eps100"],
 ["centers", C, "data/q_ball_centers.csv"], ["centers", C, "/tmp/q_ball_centers_mut.csv", "--mutate=scale"],
 ["model", C + "/box1.poly.json", "0", "1/2000", "25", "0", K + "/box1_0.json"],
 ["rows", C, "data/q_ball_rows.csv", "1,1p,2p,3", "--procs=3", "--sigma_max=0.25"],
 ["rows", C, "/tmp/q_ball_rows_mut.csv", "2p", "--procs=3", "--sigma_max=0.25", "--mutate=eps100"],
]
for c in cmds:
    r = subprocess.run(["nice", "-n", "10", "sh", "-c", f"ulimit -v 3000000; exec {PY} q_ball.py " + " ".join(c)], capture_output=True, text=True)
    last = [l for l in (r.stdout + r.stderr).strip().splitlines() if l.strip()][-1][:260] if (r.stdout + r.stderr).strip() else ""
    print(f"$ q_ball.py {' '.join(a.replace(os.path.expanduser('~'), '~') for a in c)}\n  exit {r.returncode}: {last}", flush=True)
