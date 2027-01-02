"""copy this task's raw output into its folder of the raw-data repository; run again after new solves (existing files are overwritten)"""
import glob, gzip, json, os, shutil
O = "C:/Users/nathan/Source/out-s12"
R = "C:/Users/nathan/Source/choptuik-large-d-raw2/I1326-s12-win2"

def put(src, dst, zipped=False):
    dst = f"{R}/{dst}" + (".gz" if zipped else "")
    os.makedirs(os.path.dirname(dst), exist_ok=True)
    with open(src, "rb") as f: data = f.read()
    with open(dst, "wb") as f: f.write(gzip.compress(data, 9, mtime=0) if zipped else data)

for n in ("forecast.md", "walk12.log", "checks.log", "known.log", "known_dd.log", "known_mutD.log", "refused_vs11.log", "refused_vs11.py", "extrap.log", "extrap.py",
          "extrap2.log", "extrap2.py", "pred_test.log", "pred_test.py", "pred_test4.log", "pred_test4.py", "pred_test5.log", "pred_test5.py", "law_at.py", "down.sh", "d20.sh",
          "cones.sh", "chk.sh", "exact_h.py", "exact_h.log", "chain_check.log", "chain_exact_check.log", "chain_exact_check_s12.log", "table.log"):
    if os.path.exists(f"{O}/{n}"): put(f"{O}/{n}", n)
for p in glob.glob(f"{O}/check_D*.log") + glob.glob(f"{O}/det_D*.log"):
    if os.path.isfile(p): put(p, os.path.basename(p))
for n in ("NEXT.md", "detached.py", "detached.log", "chk121.sh", "note6.py", "section6_draft.md", "raw_collect.py", "tails.py", "check_D20off_mut.log"):
    if os.path.isfile(f"{O}/{n}"): put(f"{O}/{n}", n)
for p in glob.glob(f"{O}/shim/*.py"): put(p, f"shim/{os.path.basename(p)}")
for p in glob.glob(f"{O}/chain/**/*", recursive=True):
    if os.path.isfile(p): put(p, os.path.relpath(p, O).replace("\\", "/"))
for n in ("walk.jsonl", "rejected.jsonl", "checks.jsonl", "solver.log"):
    put(f"{O}/walk12/{n}", f"walk12/{n}")
put(f"{O}/walk12/s12_Dinf_M57_J120.txt", "walk12/s12_Dinf_M57_J120.txt", True)
with open(f"{O}/walk12/walk.jsonl", encoding="utf-8") as f: names = {json.loads(v)["states"][2] for v in f}
names |= {f"s12_D25_M{m}_J{j}_a0.036456.txt" for m, j in ((89, 1420), (97, 1420), (97, 1600))}
for p in glob.glob(f"{O}/walk12/states/s12_D2[0-4]*.txt") + glob.glob(f"{O}/walk12/states/s13cand*.txt"): names.add(os.path.basename(p))
for n in sorted(names): put(f"{O}/walk12/states/{n}", f"walk12/states/{n}", True)
for p in glob.glob(f"{O}/walk12/states/*.rejected"):
    if float(os.path.basename(p).split("_D")[1].split("_")[0]) <= 50: put(p, f"walk12/states/{os.path.basename(p)}")
for d in glob.glob(f"{O}/walk12/checks/*"):
    tag = os.path.basename(d)
    if os.path.exists(f"{d}/solver.log"): put(f"{d}/solver.log", f"walk12/checks/{tag}/solver.log")
    for p in glob.glob(f"{d}/states/*.txt"): put(p, f"walk12/checks/{tag}/states/{os.path.basename(p)}", True)
print(len(names), "states of the walk")
