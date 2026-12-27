"""timing.txt (case threads seconds time) to a table: mean, spread (min to max) of each, and the change against the Python path of the same case, in % of time"""
import collections, statistics as st
t = collections.defaultdict(list)
for l in open("/home/nathan/Source/out-1332fast/cmp/timing.txt"):
    c, th, s, *_ = l.split()
    t[(c, int(th))].append(float(s))
print("points threads runs mean_s min_s max_s change_vs_python_%")
for (c, th), v in sorted(t.items()):
    py = st.mean(t[(c, 0)])
    print(c, "python" if th == 0 else th, len(v), "%.1f" % st.mean(v), "%.1f" % min(v), "%.1f" % max(v), "" if th == 0 else "%.1f" % ((st.mean(v) / py - 1) * 100))
