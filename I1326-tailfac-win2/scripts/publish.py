"""copies the kept states, readings and logs of the rounds into the raw folder and writes its states.csv"""
import csv, glob, os, re, shutil

O = "C:/Users/nathan/Source/out-tailfac"
R = f"{O}/raw2/I1326-tailfac-win2"
VOID = re.compile(r"^(r1/|r28/.*11\.4376|r38/.*11\.4376_a0\.85)")
rows = []
rounds = sorted(glob.glob(f"{O}/r[0-9]*"), key=lambda p: int(p.rsplit("r", 1)[1]))
for d in rounds + sorted(glob.glob(f"{O}/w[0-9]*_J*")):
    r = os.path.basename(d)
    names = [os.path.basename(p) for p in glob.glob(f"{d}/*") if os.path.isfile(p)]
    for name in names:
        if name == "start.gz" or VOID.match(f"{r}/{name}"):
            continue
        # a state still being written has no row yet
        os.makedirs(f"{R}/{r}", exist_ok=True)
        shutil.copyfile(f"{d}/{name}", f"{R}/{r}/{name}")
    for table in glob.glob(f"{d}/states*.csv"):
        for q in csv.DictReader(open(table)):
            state = f"{r}/w{float(q['omega'])}_a{float(q['alpha2'])}_J{q['J']}_M{q['M']}.txt.gz"
            if os.path.exists(f"{R}/{state}"):
                rows.append([q["omega"], q["alpha2"], q["J"], q["M"], q["a"], q["re_g"], q["im_g"], state])
rows.sort(key=lambda q: (float(q[0]), float(q[1]), int(q[3]), int(q[2])))
with open(f"{R}/states.csv", "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([["omega", "alpha2", "J", "M", "a", "re_g", "im_g", "file"]] + rows)
for sub, pattern in (("readings", f"{O}/readings/*.csv"), ("scripts", f"{O}/*.sh")):
    os.makedirs(f"{R}/{sub}", exist_ok=True)
    for p in glob.glob(pattern):
        shutil.copyfile(p, f"{R}/{sub}/{os.path.basename(p)}")
qrows = []
for d in sorted(glob.glob(f"{O}/q/*")):
    r = "q/" + os.path.basename(d)
    os.makedirs(f"{R}/{r}", exist_ok=True)
    for p in glob.glob(f"{d}/*"):
        # a state is copied once its row is written
        if os.path.isfile(p) and not p.endswith((".wrong", ".partial")):
            shutil.copyfile(p, f"{R}/{r}/{os.path.basename(p)}")
    for table in glob.glob(f"{d}/states*.csv"):
        for q in csv.DictReader(open(table)):
            state = f"{r}/w{float(q['omega'])}_a{float(q['alpha2'])}_J{q['J']}_M{q['M']}.txt.gz"
            if os.path.exists(f"{R}/{state}") and os.path.exists(f"{O}/{state}"):
                qrows.append([q["omega"], q["alpha2"], q["J"], q["M"], q["a"], q["re_g"], q["im_g"], state])
rows = sorted(rows + qrows, key=lambda q: (float(q[0]), float(q[1]), int(q[3]), int(q[2])))
with open(f"{R}/states.csv", "w", newline="") as f:
    csv.writer(f, lineterminator="\n").writerows([["omega", "alpha2", "J", "M", "a", "re_g", "im_g", "file"]] + rows)
import math

fam = "D:/Worktrees/choptuik-large-d/tailfac/solver/inner_conv/data/tailfac_family.csv"
bad = [(float(r["omega"]), float(r["alpha2"]), int(r["J"]), int(r["M"]), float(r["ln_abs_g"]))
       for r in csv.DictReader(open(fam)) if not int(r["in_family"])]
off = lambda q: any((float(q[0]), float(q[1]), int(q[2]), int(q[3])) == b[:4]
                    and abs(math.log(math.hypot(float(q[5]), float(q[6]))) - b[4]) < 0.02 for b in bad)
for name, keep in (("states.csv", False), ("states_off_family.csv", True)):
    with open(f"{R}/{name}", "w", newline="") as f:
        csv.writer(f, lineterminator="\n").writerows([["omega", "alpha2", "J", "M", "a", "re_g", "im_g", "file"]]
                                                      + [q for q in rows if off(q) == keep])
for name in ("queue.py", "queue.cmd", "walk.py", "walk.cmd", "rat.py"):
    shutil.copyfile(f"{O}/{name}", f"{R}/scripts/{name}")
shutil.copyfile(f"{O}/NEXT.md", f"{R}/NEXT.md")
shutil.copyfile(f"{O}/forecast.md", f"{R}/forecast.md")
shutil.copyfile(f"{O}/publish.py", f"{R}/scripts/publish.py")
print(len(rows), "states;", sum(1 for q in rows if int(q[3]) >= 21 and float(q[1]) >= 0.8), "with M >= 21 at alpha^2 >= 0.8")
