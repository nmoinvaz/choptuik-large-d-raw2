"""medians of acc_all.log: wall seconds and peak resident memory, C++ against Rust"""
import re
import statistics

runs = {}
for line in open("/Users/nathan/Source/out-1336/acc_all.log"):
    m = re.match(r"exit=(\d+) (\S+) (cpp|rust) run \d \S+ wall ([\d.]+) cpu [\d.]+ rss ([\d.]+) MB load ([\d.]+)", line)
    if m:
        assert m[1] == "0", line
        runs.setdefault((m[2], m[3]), []).append((float(m[4]), float(m[5]), float(m[6])))
print("| solve | C++ wall s | Rust wall s | wall | C++ peak MB | Rust peak MB | peak | load |")
print("|---|---|---|---|---|---|---|---|")
for name in dict.fromkeys(n for n, _ in runs):
    (cw, cm, cl), (rw, rm, rl) = ([statistics.median(v) for v in zip(*runs[name, b])] for b in ("cpp", "rust"))
    load = [r[2] for b in ("cpp", "rust") for r in runs[name, b]]
    print(f"| {name} | {cw:.2f} | {rw:.2f} | {100 * (rw / cw - 1):+.1f}% | {cm:.1f} | {rm:.1f} | {100 * (rm / cm - 1):+.1f}% | {min(load):.0f} to {max(load):.0f} |")
