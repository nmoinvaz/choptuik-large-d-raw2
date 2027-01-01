import subprocess, re
N = "/home/nathan/Worktrees/choptuik-large-d/six_low/notes/RING_END_SIXTH.md"
s = open(N).read()
tab = subprocess.run(["python3", "/home/nathan/Source/out-six_low/period_table.py"], capture_output=True, text=True).stdout.strip()
sec3 = tab + """

Δ is the full period 2h. Every D was solved on the first grid (nn 24, nf 18), on 20 pieces; none is accepted by the rule of
[FLOW_PERIOD.md](FLOW_PERIOD.md) (two grids, and starts with the half period moved 0.003 to both sides). What is in hand:

- Starts moved to both sides at D 3.95 and 3.9 return the first-grid period to 1×10⁻¹⁵.
- The second grid (nn 30, nf 22) is solved at D 3.93 and 3.935 only and differs from the first by 1.3×10⁻⁸ and 1.1×10⁻⁸.
  At D 3.95 and 3.9 the second-grid solves stopped at the step floor of about 10⁻¹⁵ and their logs do not end in SOLVED;
  their last states differ from the first grid by 4.7×10⁻⁹ and 2.2×10⁻⁸. They do not count.
- The known case: solution 6 at D 4 solved again gives 22.39172548300541 on the second grid and 22.39172548300718 on the
  third, against the stored 22.391725483007; the first grid gives 22.391725504478, 2.1×10⁻⁸ higher.

So the periods above are the first grid's, good to about 2×10⁻⁸ (the spread over two grids, not an enclosure). The ends of
the rings in section 1 do not depend on that: the second grid moves X by 5×10⁻⁸ relative."""
s = s.replace("ACCEPT_TABLE", sec3)
ctl = []
for line in open("/home/nathan/Source/out-six_low/controls.log"):
    m = re.match(r"rc=(\d+) \| (.*) \| (.*)", line.strip())
    rc, cmd, dec = m.groups()
    ctl.append((cmd, rc, dec))
names = ["`flow_rings.py selftest`", "`flow_rings.py selftest --mutate=angle`", "`flow_rings.py selftest --mutate=clock`",
         "`flow_rings.py validate` on the table of solution 4 at D 3.9", "`flow_rings.py validate … --mutate=angle`",
         "`flow_ends_sixth.py fit`", "`flow_ends_sixth.py fit --mutate=pair`", "`flow_ends_sixth.py fit --mutate=power`",
         "`flow_ends_sixth.py fit --mutate=trace`", "`flow_ends_sixth.py fit --mutate=grid`",
         "`flow_ends_sixth.py plot --check`", "`flow_ends_sixth.py plot --check --mutate=drop`"]
assert len(names) == len(ctl)
rows = "\n".join(f"| {n} | {rc} | {d.replace('|', chr(92) + '|')} |" for n, (c, rc, d) in zip(names, ctl))
s = s.replace("| check | command | exit |\n|---|---|---|\nACCEPT_CONTROLS", "| command | exit | decisive line |\n|---|---|---|\n" + rows)
open(N, "w").write(s)
