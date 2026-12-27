"""merge the tests (returns.jsonl, step.jsonl) into the point records, one file a solution: mkrows.py OUTDIR"""
import json, os, sys
d = sys.argv[1]; load = lambda f: [json.loads(l) for l in open(f)] if os.path.exists(f) else []
tests = [r for f in ("by_hand.jsonl", "mm5/returns.jsonl", "mm5/tests.jsonl", "mm5/step.jsonl", "dh/returns.jsonl", "dh/step.jsonl", "mm5/ratio.jsonl", "dh/ratio.jsonl", "mm5/step19.jsonl", "dh/step19.jsonl", "mm5/returns20.jsonl") for r in load(f)]; fresh = load("mm5/returns20.jsonl"); maps = [r for f in ("mm5/map7.jsonl", "dh/map6.jsonl", "mm5/map6.jsonl") for r in load(f) if r["ok"] and r.get("gam")]
sets = {4: ["mm5/t4_points.jsonl", "mm5/p4_points.jsonl", "s4_old_points.jsonl"], 6: ["st6_dh_points.jsonl", "st6_mm_points.jsonl"], 7: ["st7_points.jsonl", "mm5/x7_points.jsonl"], 8: ["st8_points.jsonl", "dh/x8_points.jsonl"], 9: ["st9_points.jsonl"], 10: ["st10_points.jsonl"], 11: ["st11_points.jsonl"]}
for k, files in sets.items():
    got = {}
    for f in files:
        for r in load(f):
            if r["M_step"] is None and got.get(float(r["D"]), {}).get("M_step") is not None: continue
            got[float(r["D"])] = {**r, "machine": "dh370" if "dh" in f or k == 8 else "mm5"}
    for r in got.values():
        for t in load("mm5/step20.jsonl"):
            if float(t["D"]) == float(r["D"]) and t["M"] == r["M"] and t["degrees"] == r.get("degrees") and abs(float(t["last"]) - float(r["Delta"])) < 1e-3: r["table_step"] = t["change_last"]
        for t in tests:
            if k > 8 and t not in fresh: continue                              # 9 to 11: only tests made with the mended tables
            v = float(t.get("Delta") or t.get("last"))
            if float(t["D"]) != float(r["D"]) or t["M"] != r["M"] or (t["degrees"] != r["degrees"] if "degrees" in r else "cone_tail" not in t) or abs(v - float(r["Delta"])) > 1e-5: continue
            r.update({n: t[n] for n in ("returns", "at_cuts", "back_off", "back_error", "residual", "floor", "cone_tail", "weakest", "tail_ratio") if t.get(n) is not None})
            if "change" in t: r["one_step"] = t["change"]
        for t in maps:
            if float(t["D"]) == float(r["D"]) and t["M"] == r["M"] and t["degrees"] == r["degrees"]: r["map_step"] = float(t["Delta"]) - float(r["Delta"])
    for m in ("mm5", "dh370"):
        with open(f"{d}/p{k}_{m}.jsonl", "w") as h: h.writelines(json.dumps({a: b for a, b in r.items() if a != "machine"}) + "\n" for r in got.values() if r["machine"] == m)
