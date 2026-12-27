# I89-farbox-dh610: outputs of the box tools of #89 (steps 0 to 4), float64 acceptance runs on dh610

Machine: dh610-fedora. Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/89. Code: branch wip/i89-far-box of choptuik-large-d (solver/inner_conv/far_box_*.py, proof/A_far_box.md).

- step0, step1: float product and b_N checks. step2: numpy transform (rate, chunk, compare, estimate, piece). step2b: own transform (Lemma F2). step3: monotonicity checks.
- step4: far_box_close.py: planted checks and mutations (mut_*.log, mut_rc.txt), the acceptance run D 147.5 to 152.5 (box150.log, box150.jsonl, nodes/ states), the mutation runs of the box command (box150_*.log, box150_mut_rc.txt).
- forecast.md: forecasts and their scores. msg*.txt: messages to the coordinator. states/: start states of the sprite run I89-boxplan-sprite.
