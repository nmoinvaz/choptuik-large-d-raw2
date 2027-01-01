"""Drop "Anthropic" from the authorship lines left after the first pass (run from the repository root; --write).
Reads the list of places from the earlier dry run; quotations are skipped by name."""
import re, subprocess, sys

LIST = "/home/nathan/Source/out-tidy/s1/authorship_dry.txt"
QUOTED = {"notes/BOOTLOOPS.md": "a quotation of another project's authors",
          "notes/CONSISTENCY_AUDIT.md": "a quoted diff"}
listed = [l.split(":")[0] for l in open(LIST, encoding="utf-8") if re.match(r"\S+\.md:\d+:", l)]
files = sorted(set(listed) - set(QUOTED))
RX = re.compile(r"(Claude)(\s+)\(Anthropic(\)[ \t]*|,[ \t]*)")


def drop(m):
    name, gap, tail = m.groups()
    if tail.startswith(","):
        return name + gap + "("
    after = m.string[m.end():m.end() + 1]
    if "\n" in gap:
        return name + gap
    if after in ("\n", ",", ".", ";", ":", ""):
        return name
    return name + gap


total = 0
for f in files:
    old = open(f, encoding="utf-8").read()
    new, n = RX.subn(drop, old)
    norm = lambda s: re.sub(r"\s+", " ", s)
    bare = norm(old).replace("Claude (Anthropic)", "Claude").replace("Claude (Anthropic, ", "Claude (")
    if norm(new) != bare:
        sys.exit(f"{f}: more than the name would change")
    total += n
    print(f"{n} {f}")
    if "--write" in sys.argv:
        open(f, "w", encoding="utf-8").write(new)
print(f"{total} authorship lines in {len(files)} files ({len(listed)} places listed)")
for f, why in QUOTED.items():
    print(f"left alone: {f}: {why}")
