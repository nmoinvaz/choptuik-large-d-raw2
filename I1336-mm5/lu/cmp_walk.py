"""cmp_walk.py NEW_STEM OLD_STEM [--bar=1e-9] [--mutate=shift]: ln det of two walks, point by point

The stems are a walk's path up to _right.jsonl, _top.jsonl and _left.jsonl. Exit 1 if a point of NEW has no
partner in OLD or a value differs by more than the bar, mod 2 pi i.
"""
import json
import math
import sys


def points(stem):
    head, out = None, []
    for side in ("right", "top", "left"):
        with open(f"{stem}_{side}.jsonl") as f:
            lines = [json.loads(l) for l in f if l.endswith("\n")]
        head = lines[0]
        out += [(complex(r["re"], r["im"]), complex(r["a"], r["b"]), complex(r["a2"], r["b2"])) for r in lines[1:]]
    return head, out


def differ(a, b):
    return max(abs(a.real - b.real), abs(math.remainder(a.imag - b.imag, 2 * math.pi)))


def main():
    arg = [a for a in sys.argv[1:] if not a.startswith("--")]
    kw = dict((a[2:].split("=", 1) + [""])[:2] for a in sys.argv[1:] if a.startswith("--"))
    bar = float(kw.get("bar", 1e-9))
    (h1, new), (h2, old) = points(arg[0]), points(arg[1])
    keys = ("center_sha256", "J", "M", "tj", "tj_check", "line", "mutate")
    if [h1[k] for k in keys] != [h2[k] for k in keys]:
        sys.exit("the two walks are of different blocks")
    if kw.get("mutate") == "shift":
        z, a, a2 = new[len(new) // 2]
        new[len(new) // 2] = (z, a + 2e-9, a2)
    worst, far, exact, lost = 0.0, 0.0, 0, []
    for z, a, a2 in new:
        w, b, b2 = min(old, key=lambda r: abs(r[0] - z))
        if abs(w - z) > 1e-9 * max(1.0, abs(z)):
            lost.append(z)
            continue
        exact += w == z
        far = max(far, abs(w - z) / max(1.0, abs(z)))
        worst = max(worst, differ(a, b), differ(a2, b2))
    ok = not lost and len(new) > 0 and worst <= bar
    print(f"{len(new)} points against {len(old)}: {len(new) - len(lost)} matched ({exact} at the same z, else within {far:.1e}), "
          f"{len(lost)} without a partner; ln det differs by at most {worst:.2e} (bar {bar:.0e}) {'PASS' if ok else 'FAIL'}")
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main())
