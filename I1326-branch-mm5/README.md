# I1326-branch-mm5: a second choice of the higher harmonics behind the misfit map, D = infinity

Machine: macmini-m5-pro. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

Code and tables: branch wip/i1326-branch of the code repository (solver/inner_conv/miss_branch.py, miss_share.py,
plot_miss_branch.py, notes/MISS_BRANCH.md). The commands are in the docstrings. The tables they write are kept there,
not here.

- logs/: one log per run.
- scripts/: the shell files that started the runs, and trial scripts.
- controls/: the tables that the mutated runs wrote. They are meant to be wrong.
- share_parts/: one part per solution and M of miss_share.py run --keep. r1_void is void: its lists of orders were too
  costly and the run was stopped. r3 holds r2's finished parts and the ones after them. r4 is the run the table is
  made from; it was stopped after solution 12 at M 17, so 13, 14, 16 to 19 and 30 have no part. The bound at 320 bits
  was stopped before it wrote a row.
- proto/: first tries of the solver calls.
