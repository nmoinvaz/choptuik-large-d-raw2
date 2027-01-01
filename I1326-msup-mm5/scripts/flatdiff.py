#!/usr/bin/env python3
"""Numbers that differ between two JSON outputs, times left out: flatdiff.py OLD NEW"""
import json
import re
import sys


def flat(x, p=""):
    if isinstance(x, dict):
        for k, v in x.items():
            if not re.fullmatch(r"t|when|seconds|wall|time|t_.*|.*_s|elapsed", k):
                yield from flat(v, f"{p}.{k}")
    elif isinstance(x, list):
        for i, v in enumerate(x):
            yield from flat(v, f"{p}[{i}]")
    else:
        yield p, x


a, b = (dict(flat(json.load(open(f)))) for f in sys.argv[1:3])
d = [k for k in sorted(set(a) | set(b)) if a.get(k) != b.get(k)]
print(f"{len(a)} values, {len(d)} differ")
for k in d[:int(sys.argv[3]) if len(sys.argv) > 3 else 6]:
    print(f"  {k}: {str(a.get(k))[:40]} | {str(b.get(k))[:40]}")
