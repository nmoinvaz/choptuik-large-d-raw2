exec(open("/home/nathan/Source/out-checks3/r2/mend.py").read().split('p = "hp/parts_quoted.py"')[0])
sub("solver/proof/lemma6b1_cover.py", "check --drop=j,k            mutation", "check --drop=<j>,<k>        mutation")
sub("proof/P5_scope.md", "are unchanged and its `check` still exits 0)", "are unchanged and its `--M=3 check` still exits 0)")
for v in ("forecast", "check", "zeros --out", "zeros --l=64", "above"):
    sub("solver/newmath/wave_lobes.py", f"\n    wave_lobes.py {v}", f"\n    python3 solver/newmath/wave_lobes.py {v}")
for v in ("collect", "plot", "check"):
    sub("solver/matter/axi_growth.py", f"    python3 axi_growth.py {v} ", f"    python3 solver/matter/axi_growth.py {v} ")
