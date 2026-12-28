import json, subprocess, copy, os, sys
S = os.path.expanduser("~/outboxjoin/specs")
base98 = json.load(open(f"{S}/e98_73r.json")); base173 = json.load(open(f"{S}/e173.json"))
cases = []
def case(name, base, f):
    s = copy.deepcopy(base); f(s); p = f"/tmp/ref_{len(cases)}.json"; json.dump(s, open(p, "w")); cases.append((name, p))
case("1/98: old M declared 29 (the proof has 33)", base98, lambda s: s["ends"][0]["old_declared"].update(M=29))
case("1/98: old lambda declared 0.8 (the proof has 0.799969)", base98, lambda s: s["ends"][0]["old_declared"].update(lam=0.8))
case("1/98: old J0 declared 45", base98, lambda s: s["ends"][0]["old_declared"].update(J0=45))
case("1/98: new J0 45", base98, lambda s: s["new"].update(J0=45))
case("1/98: old center is c90_73 (not the proof's)", base98, lambda s: s["ends"][0]["old_center"].update(path=os.path.expanduser("~/inboxjoin/c90_73_90_100.npz"), sha256=None))
case("1/98: old center sha256 declared wrongly", base98, lambda s: s["ends"][0]["old_center"].update(sha256="0" * 64))
case("1/98: new center file's sha256 declared wrongly", base98, lambda s: s["ends"][0]["new_center"].update(sha256="0" * 64))
case("1/98: new rho 1/25 against 41/1024 is fine for D 100 (equal rho)", base98, lambda s: s["new"].update(rho="1/25"))
case("1/173: new rho 1/25 < 41/1024", base173, lambda s: s["new"].update(rho="1/25"))
case("1/173: old center is box 4's polynomial", base173, lambda s: s["ends"][0]["old_center"].update(path=os.path.expanduser("~/inboxjoin/box4_poly.json"), sha256=None))
case("1/173: e outside box 5 (1/198 side of box 4)", base173, lambda s: s["ends"][0].update(e="1/150"))
case("1/173: new block M 99 beyond the center's harmonics", base173, lambda s: s["new"].update(M=99))
for name, p in cases:
    r = subprocess.run([os.path.expanduser("~/venv/bin/python"), "far_box_ends.py", "ends", p], capture_output=True, text=True)
    last = [l for l in r.stdout.splitlines() if "REFUSED" in l or l.startswith("ok") or l.startswith("FAIL")] or r.stdout.splitlines()[-2:] or [r.stderr[-200:]]
    print(f"exit {r.returncode} | {name} | {last[0][:170]}")
