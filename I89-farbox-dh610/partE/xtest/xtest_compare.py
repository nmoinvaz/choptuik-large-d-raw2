"""xtest_compare.py A.json B.json [--tamper]  (--tamper scales B's dN by 1.001: the comparison must fail, exit 1): the two nodes' balls compared, then the merge of either one, of both, and of one with another's versions.
exit 1 when a check fails"""
import json
import os
import sys

sys.path.insert(0, os.path.join(os.environ["REPO"], "solver", "inner_conv"))
sys.argv, argv = sys.argv[:1], sys.argv[1:]
import far_box_job as j  # noqa: E402

a, b = (json.load(open(p)) for p in argv[:2]); bad = 0
if "--tamper" in argv: b["cert"]["dN"] *= 1.001; b["job"]["host"] += "+tampered"
def ok(c, msg):
    global bad; print(("  ok   " if c else "  FAIL ") + msg); bad += not c
print("hosts:", a["job"]["host"], b["job"]["host"]); print("versions A:", a["meta"]["versions"]); print("versions B:", b["meta"]["versions"])
for q in j.QUANTITIES:
    x, y = a["cert"][q], b["cert"][q]; ok(abs(x - y) <= 1e-9 * max(abs(x), abs(y)), f"cert {q}: {x!r} {y!r} relative difference {abs(x - y) / max(abs(x), abs(y)):.2e}")
for k in ("a", "a_dag", "bN", "c", "dN"):
    if k in a["float"]: x, y = a["float"][k], b["float"][k]; print(f"float {k}: {x!r} {y!r} relative difference {abs(x - y) / max(abs(x), abs(y), 1e-300):.2e}")
print("sources of the two nodes:", "same" if a["meta"]["sources"] == b["meta"]["sources"] else "DIFFER (the machines ran other code)")
sp = a["job"]["spec"]; plan = dict(nodes=["small"], e={"small": "1/98"}, centers={"small": a["job"]["center_sha256"]}, fixed={k: sp[k] for k in j.FIXED})
allow = a["meta"]["versions"] != b["meta"]["versions"]
for name, nodes, want in (("A alone", [a], True), ("B alone", [b], True), ("A and B together", [a, b], False)):
    _, _, err = j.merge_nodes(plan, nodes, allow, None); ok((err is None) == want, f"merge of {name}: {'accepted' if err is None else 'refused: ' + err[:100]}")
print("xtest passed" if not bad else f"xtest FAILED ({bad})"); sys.exit(1 if bad else 0)
