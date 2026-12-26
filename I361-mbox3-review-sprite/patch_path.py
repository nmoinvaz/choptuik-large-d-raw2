p="mode_box2_check.py"; s=open(p).read()
doc_old = "\n--mutate=shift (poly:"
doc_new = '''
    python3 mode_box2_check.py path FIELDS.npz RECORDS.jsonl ... --re=-0.1 [--code=SHA12] [--rmax=0.13]
        what mode_path.py leaves open (it needs one record with the field file's hash, one pair of box ends, and nothing else): here every record must carry the field file's hash and its whole
        box string, the line's re, mutate null, the one code (--code names it), and r <= rmax (the aliasing weight 1.3 h of mode_box.py holds for r <= 0.13), and the discs must cover 0 <= Im
        lam <= w by mode_path.py's rule. The settings J, M, M2, Lm, N1 are printed, not required to agree (each record is a bound on its own). Exit 0 if all hold.
'''
assert s.count(doc_old)==1
s=s.replace(doc_old, doc_new+doc_old,1)
old="drop (the last Chebyshev order of A left out), bigr (rfields below rcert + the difference), box (review: the first box's map), low (kbound: 0.99 for 1.01), w (kbound: w0 = 5.0): each must exit 1."
assert old in s
s=s.replace(old, "drop (the last Chebyshev order of A left out; path: the discs over the line's middle left out), bigr (rfields below rcert + the difference; path: one r of 0.19), box (review: the first box's map; path: one record's box string with another radius), low (kbound: 0.99 for 1.01), w (kbound: w0 = 5.0), hash (path: one record's fields hash changed), code (path: one record's code changed), short (path: the widest disc half as large): each must exit 1.")
fn='''

def cmd_path(a):
    import hashlib
    import numpy as np
    o = np.load(a[0]); sha = hashlib.sha256(open(a[0], "rb").read()).hexdigest()[:12]; box = str(o["box"]); re_ = float(kw["re"]); rmax = float(kw.get("rmax", 0.13)) * (1 + 1e-6); N = len(o["w"])
    C = np.array([[(1 if k == 0 else 2) / N * np.cos(np.pi * k * (2 * i + 1) / (2 * N)) for i in range(N)] for k in range(N)]) @ o["w"]; wmax = float(C[0] + (np.abs(C[1:]) * (1 + 1e-9) + 1e-17).sum() + o["dw"])
    recs = sorted((json.loads(v) for f in a[1:] for v in open(f)), key=lambda v: v["l"][1] - v["r"]); assert recs, "no records"; bad = []
    if mutate == "hash": recs[len(recs) // 2]["fields"] = "0" * 12
    if mutate == "box": recs[len(recs) // 2]["box"] = recs[len(recs) // 2]["box"].replace("radius 2e-14", "radius 1e-14")
    if mutate == "bigr": recs[len(recs) // 2]["r"] = 0.19
    if mutate == "code": recs[len(recs) // 2]["code"] = "0" * 12
    if mutate == "drop": recs = [v for v in recs if abs(v["l"][1] - wmax / 2) > v["r"]]
    if mutate == "short": max(recs, key=lambda v: v["r"])["r"] /= 2
    codes = {v["code"] for v in recs}; want = kw.get("code")
    for what, n in (("fields hash", sum(v["fields"] != sha for v in recs)), ("box string", sum(v["box"] != box for v in recs)), ("re or mutate", sum(v["re"] != re_ or v["l"][0] != re_ or v["mutate"] is not None for v in recs)), ("r above rmax", sum(not 0 < v["r"] <= rmax for v in recs)), ("column or nu", sum(max(v["near"], v["high"], v["wide"]) >= 1 or v["nu"] >= 0.9 for v in recs))):
        if n: bad.append(f"{n} records with r above {rmax:.4f}" if what == "r above rmax" else f"{n} records with the wrong {what}")
    if len(codes) != 1 or (want and codes != {want}): bad.append(f"codes {sorted(codes)}, wanted {want or 'one'}")
    at = 0.0
    for v in recs:
        if v["l"][1] - v["r"] > at + 1e-12: bad.append(f"gap: nothing covers {at:.6f} to {v['l'][1] - v['r']:.6f}")
        at = max(at, v["l"][1] + v["r"] * (1 - 1e-7))
    if at < wmax: bad.append(f"ends at Im {at:.6f}, w reaches {wmax:.6f}")
    sets = {}
    for v in recs: k = (v["J"], v["M"], v["M2"], v["Lm"], v["N1"]); sets[k] = sets.get(k, 0) + 1
    print(f"Re {re_}: {len(recs)} records, fields {sha}, box '{box}', code {sorted(codes)}, settings (J, M, M2, Lm, N1) {sets}, largest r {max(v['r'] for v in recs):.8f}, to Im {at:.6f} of w up to {wmax:.6f}, largest column {max(max(v['near'], v['high'], v['wide']) for v in recs):.4f}")
    for b in bad: print("FAIL:", b)
    print("FAIL" if bad else "PASS"); return 1 if bad else 0
'''
marker="\n\nif __name__ == \"__main__\":"
assert s.count(marker)==1
s=s.replace(marker, fn+marker,1)
assert "fields=cmd_fields, tails=cmd_tails)" in s
s=s.replace("fields=cmd_fields, tails=cmd_tails)","fields=cmd_fields, tails=cmd_tails, path=cmd_path)")
open(p,"w").write(s)
