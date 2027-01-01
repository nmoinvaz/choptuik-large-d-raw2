def sub(p, o, n):
    s = open(p).read()
    assert s.count(o) == 1, (p, o, s.count(o))
    open(p, "w").write(s.replace(o, n))

M = "solver/matter/"
D = M + "data/"
sub(M + "compare_published_matter.py", "--check rebuilds the table from the sources and\n", "The check mode rebuilds the table from the sources and\n")
sub("solver/proof/route3_abs.py", "    --check F [F17]           rule 3", "    route3_abs.py --check F [F17]   rule 3")
sub("solver/proof/route3_abs.py", "10. The first --check failed at j = 1", "10. The first run of the check failed at j = 1")
sub("solver/proof/route3_abs.py", "Gates of --check, each with a direction", "Gates of the check, each with a direction")
sub("solver/inner_conv/nk_box_numbers.py", "--check writes nothing and exits 1 if a stored number is below;",
    "With the check flag nothing is written, and the exit code is 1 if a stored number is below;")
sub("hp/published_table3.py", "--check compares with the stored file instead", "The check flag compares with the stored file instead")
sub("solver/independent_second_zero/rich_family.py", "--data <dir with I82-win2's sigF_*.json> [--mutate=wrong_node]\n",
    "--data DIR [--mutate=wrong_node]\n    (DIR holds I82-win2's sigF_*.json)\n")
sub(M + "axi_compare.py",
    f"    python3 axi_compare.py {D}axi_eps0.01_envelope.csv eps0.01_per60 0.01 {D}axi_compare.svg\n"
    "                           [--check]\n                           [--mutate=scale|rate]\n",
    f"    python3 solver/matter/axi_compare.py {D}axi_eps0.01_envelope.csv eps0.01_per60 0.01 {D}axi_compare.svg --check\n"
    "        (the last flag left off draws the picture; also --mutate=scale|rate)\n")
sub(M + "axi_compare.py", "OUT.svg draws both envelopes and the published points; --check\ncompares it with the stored picture.",
    "OUT.svg draws both envelopes and the published points; the\nlast flag of the command above compares it with the stored picture.")
sub(M + "axi_converge.py", "[--mutate=coarse|cut]\n",
    f"[--mutate=coarse|cut]\n    python3 solver/matter/axi_converge.py - {D}axi_converge.csv --check --stored\n")
sub(M + "axi_converge.py", "--check compares with the stored table and does not write.  --stored judges the stored table without running anything.",
    "The check flag compares with the stored table and does not write.  The stored flag judges the stored table without running\n"
    "anything, and then BIN is not read.")
sub(M + "axi_rates.py",
    f"    python3 axi_rates.py fit {D}axi_eps0.01_profile.csv {D}axi_eps0.01_rates.csv\n"
    "                             [--D 4|3.9|3.8] [--check] [--mutate=sign|delta]\n",
    f"    python3 solver/matter/axi_rates.py fit {D}axi_eps0.01_profile.csv {D}axi_eps0.01_rates.csv --check\n"
    "        (the last flag left off writes the table; also --D 4|3.9|3.8 and --mutate=sign|delta)\n")
sub(M + "axi_thresholds.py",
    f"    python3 axi_thresholds.py table {D}axi_families_extrema.csv\n"
    f"                              {D}axi_families_thresholds.csv [--check] [--mutate=swap|round]\n",
    f"    python3 solver/matter/axi_thresholds.py table {D}axi_families_extrema.csv {D}axi_families_thresholds.csv --check\n"
    "        (the last flag left off writes the table; also --mutate=swap|round)\n")
sub("solver/proof/b7_M3.py", "b7_M3.py check  --M=3", "b7_M3.py check --M=3")
sub("solver/inner_conv/review_box_tau.py", "    review_box_tau.py selftest                                                                             runs",
    "    review_box_tau.py selftest NORMS13.npz N0 ELLS DIR210 DIR300                                           runs")
