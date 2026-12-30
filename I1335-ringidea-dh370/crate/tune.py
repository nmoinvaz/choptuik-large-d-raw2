import sys
sys.dont_write_bytecode = True
sys.path.insert(0, "/home/nathan/Worktrees/choptuik-large-d/nullcone/solver/matter")
import near_null as nn
nn.BIN = "/home/nathan/Source/out-ringidea/nc/bin/null_collapse_orig"
cmd = sys.argv[1]
{"tune": nn.tune_main, "val": nn.val_main, "scan": nn.scan_main}[cmd](sys.argv[2:])
