import json
old = {v[0]: v[1] for v in json.load(open("bis/s1_K512_a_oldtest/bisect.json"))["runs"]}
B = json.load(open("bis/s1_K512_a/bisect.json"))
new = {v[0]: v[1] for v in B["runs"]}
both = set(old) & set(new)
print(len(old), "runs under the first test,", len(new), "under the last,", len(both), "with the same p; labels changed:",
      sum(old[p] != new[p] for p in both), "; undecided:", sum(v == "undecided" for v in new.values()))
print("least depth of a dispersal's peak of M (cells inside the end):", min(v[10] for v in B["runs"] if v[1] == "disperse"))
