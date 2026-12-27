import sys; sys.path.insert(0,"/Users/nathan/Source/out-1326math/tool17"); import log_chain as ch, log_inputs as li
ch.WEAK=float(sys.argv[2]); sys.exit(not li.solver(sys.argv[1], None, None))
