p = 'solver/matter/near_tuned.py'
s = open(p, encoding='utf-8', newline='').read()


def swap(old, new, count=1):
    global s
    assert s.count(old) == count, (old, s.count(old))
    s = s.replace(old, new)


swap('''        call, why = judged(**head)
        spread = max(''', '''        # the pass conditions in the order's words, which have no test of the distance to solution 2
        z = [v for v in pick(row="zero", mode="tuned", **head) if v["index"] != "0"]
        half = [float(v["half_period"]) if v["half_period"] else float("nan") for v in z]
        d1 = [float(v["d1"]) if v["d1"] else float("nan") for v in z]
        d2 = [float(v["d2"]) if v["d2"] else float("nan") for v in z]
        want = delta[2] if mutate == "step" else delta[1]
        two = [(half[k], half[k + 2]) for k in range(1, len(z) - 4)
               if all(abs(half[j] / want - 1) < 0.01 for j in (k, k + 2)) and max(d1[k:k + 5]) < 0.02]
        bar(bool(half) and abs(half[0] / delta[2] - 1) < 0.02 and bool(two),
            f"step 0.15, solution 2: first full echo {half[:1]} within 2 % of {delta[2]}, then two within 1 % of {want} "
            f"with the distance to solution 1 under 0.02: {two[:1]}")
        print(f"     the test for having left solution 2 (distance to it over 0.1) is first met at zero "
              f"{next((k + 1 for k, v in enumerate(d2) if v > 0.1), None)}; distances to it: "
              + " ".join(f"{v:.3f}" for v in d2))
        call, why = judged(**head)
        spread = max(''')
open(p, 'w', encoding='utf-8', newline='').write(s)
