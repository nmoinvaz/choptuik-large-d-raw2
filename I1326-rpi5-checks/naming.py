import csv, json, os, re, shlex, sys
rows = list(csv.DictReader(open("/home/nathan/Source/out-checks/r1/results.csv")))
for r in rows:
    if r["status"] != sys.argv[1]: continue
    if len(sys.argv) > 2 and not re.search(sys.argv[2], r["last_line"] or ""): continue
    w = shlex.split(r["command"]); s = next(x for x in w if x.endswith((".py", ".sh"))); b = os.path.basename(s)
    flag = next((x for x in w if re.match(r"-*(check|selftest)", x)), "")
    print("###", r["file"], "|", r["cwd"], "|", r["command"], "|", r["source"], "| also", r["also_named_in"][:80])
    lines = open(r["file"], encoding="utf-8").read().split("\n")
    n = 0
    for i, l in enumerate(lines):
        if b in l and flag.split("=")[0] in (l + (lines[i+1] if i+1 < len(lines) else "")):
            print(f"   {i+1}: {l.strip()[:150]}")
            if l.rstrip().endswith("\\") or l.count("`") % 2: print(f"      {lines[i+1].strip()[:120]}")
            n += 1
            if n == 2: break
