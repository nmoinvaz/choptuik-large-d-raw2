# I1326-growthdd: all growth rates of the flow_period solutions in double-double

Machines: Linux desktop (x86-64, 20 threads) for `out_a/`, macOS laptop (arm64) for `out_b/`. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

- `program/`: Cargo.toml, Cargo.lock, main.rs and multi.rs of solver/newmath/flow_period with the command `rates`, on multishoot's commit babe110.
- `states/`: the solutions, `sK_D[_GRID].txt`. `out_a/`, `out_b/`: one output per state (count 26 and 17).
- Command: `flow_period rates STATE count=26`.
- `converged false` in the head of an output means that one of the lowest listed values still moved. Each line has its own residual and change.
- Table: solver/newmath/growth_flow.csv in choptuik-large-d, made by growth_flow.py.
