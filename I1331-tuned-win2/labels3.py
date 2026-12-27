import json
load = lambda d: {v[0]: v[1] for v in json.load(open(f"bis/{d}/bisect.json"))["runs"]}
side = lambda o: "no deep collapse" if o == "disperse" else o
new = load("s1_K512_a")
for name, d in (("the first test", "s1_K512_a_oldtest"), ("the test before this", "s1_K512_a_prevlabel")):
    old = load(d)
    both = set(old) & set(new)
    print(f"against {name}: {len(old)} runs, {len(new)} now, {len(both)} at the same p; labels changed:",
          sum(side(old[p]) != side(new[p]) for p in both))
B = json.load(open("bis/s1_K512_a/bisect.json"))
P = json.load(open("bis/s1_K512_a_prevlabel/bisect.json"))
print("same bracket to all digits:", B["lo"] == P["lo"] and B["hi"] == P["hi"], repr((B["lo"] + B["hi"]) / 2))
