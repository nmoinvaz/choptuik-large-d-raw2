def sub(p, o, n):
    s = open(p).read()
    assert s.count(o) == 1, (p, o, s.count(o))
    open(p, "w").write(s.replace(o, n))

p = "notes/AXI_COLLAPSE.md"
D = "solver/matter/data/"
sub(p, "## 6. D = 3.9 and 3.8:", f"""The stored table and picture are checked from the repository's root by these. The last one exits 1, on f₂ above.

```sh
python3 solver/matter/axi_rates.py fit {D}axi_eps0.01_profile.csv \\
    {D}axi_eps0.01_rates.csv --check
python3 solver/matter/axi_thresholds.py table {D}axi_families_extrema.csv \\
    {D}axi_families_thresholds.csv --check
python3 solver/matter/axi_compare.py {D}axi_eps0.01_envelope.csv eps0.01_per60 0.01 \\
    {D}axi_compare.svg --check
```

## 6. D = 3.9 and 3.8:""")
p = "proof/A_all_second_box_tau_review.md"
sub(p, "(`selftest` runs every check and planted fault below)", "(its selftest runs every check and planted fault below)")
sub(p, "each exits 1 under `selftest`:", "each exits 1 under the selftest:")
sub("solver/proof/b7_M3.py", "b7_M3.py check --M=3 --adj=adj.json --box=box.json", "b7_M3.py check --M=3 --adj=ADJ.json --box=BOX.json")
