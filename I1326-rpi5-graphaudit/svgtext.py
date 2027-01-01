"""Write the text labels of every current graph to one file per graph."""
import csv, pathlib, re, sys
import xml.etree.ElementTree as ET

repo = pathlib.Path(sys.argv[1]); out = pathlib.Path(sys.argv[2]); out.mkdir(parents=True, exist_ok=True)
for r in csv.DictReader(open(repo / "graphs.csv")):
    if r["status"] != "current":
        continue
    p = repo / r["file"]
    if p.suffix != ".svg":
        print("not svg", r["id"], r["file"]); continue
    texts = []
    for e in ET.parse(p).iter():
        if e.tag.rsplit("}", 1)[-1] == "text":
            s = " ".join("".join(e.itertext()).split())
            if s and not re.fullmatch(r"[-+−]?[\d.,^ ]+%?", s):
                texts.append(s)
    seen = list(dict.fromkeys(texts))
    (out / (r["id"] + ".txt")).write_text("\n".join(seen) + "\n")
    print(r["id"], len(seen), sum(map(len, seen)))
