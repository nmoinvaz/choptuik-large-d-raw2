"""seed a results store with the earlier results of every row but the failing ones, and list the rows a run will execute"""
import csv, json
O = "/home/nathan/Source/out-checks3/r2"
table = list(csv.DictReader(open("data/check_commands.csv")))
fresh = list(csv.DictReader(open(f"{O}/collected.csv")))
key = lambda r: (r["command"], r["cwd"])
fail = {key(r) for r in table if r["status"] == "fail"}
done = {key(json.loads(l)): l for l in open("/home/nathan/Source/out-checks2/r5/results.jsonl")}
with open(f"{O}/results.jsonl", "w") as fh:
    fh.writelines(l for k, l in done.items() if k not in fail)
todo = [r for r in fresh if not r["left_out"] and (key(r) not in done or key(r) in fail)]
print(len(table), "table rows,", len(fresh), "collected now,", len(fail), "failing,", len(todo), "to run")
for r in todo:
    if key(r) not in fail:
        print("  new:", r["cwd"], "|", r["command"])
gone = [k for k in fail if k not in {key(r) for r in fresh}]
for k in gone:
    print("  failing row no longer collected:", k)
