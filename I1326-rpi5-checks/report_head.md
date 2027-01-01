# Do the checks that the notes name still pass? (#1326)

Mostly. 573 of 780 commands ran on rpi5 (aarch64) and 355 passed. Four real disagreements: one is fixed, three are
proposals below. No published number changed.

```
First run, 573 commands.  One block is about 10 commands.
█ passed or a control that fired   ▓ could not be judged here   ▒ needs a text or code change

passed                    ███████████████████████████████████  355
control fired             █████                                 47
quoted without arguments  ▒▒▒▒▒                                 47
missing package           ▓▓▓▓                                  37
missing input             ▓▓▓                                   26
over 300 s or 2.5 GB      ▓▓                                    19
control, base fails too   ▓                                     12
documented exit 1         █                                      9
collector error           ▒                                      8
real disagreement         ▒                                      5
all other classes         ▓                                      8
```

"All other classes" is 3 text fixes, 2 controls that exit 0 by design, 2 machine-dependent failures and 1 build.
The five "real disagreement" commands are four causes (`start_cover_M2.py` has two).

## Commits

| commit | what |
|---|---|
| d2b6b6d6b | `check_commands.py` and the list, `data/check_commands.csv` |
| 088f2fc60 | authorship lines: 34 lines in 29 files |
| 32898506e | run commands with the chosen Python on PATH |
| ffcb8675a | `hp/solution_sheets.py`: skip rows without A |
| 929339333 | three commands written with their arguments (four files) |
| a6d4c0a58 | `record` mode; exit codes in `data/check_commands.csv` |
| (last) | this file, as `REPORT_checks.md`; drop it |

## The list (stage 1)

| | commands |
|---|---|
| collected | 780 |
| run by CI with the same arguments | 40 |
| left out: raw data or an input file | 119 |
| left out: an argument the text does not give | 59 |
| left out: build | 14 |
| left out: workflow loop, values not expanded | 10 |
| left out: script not in the repository | 3 |
| left out: long by its text | 2 |
| run | 573 |

Not collected at all: `check_x.py` with no argument, and `--verify` forms.

Runner controls, in the run's log: `control-pass: exit 0, reported pass`, `control-fail: exit 1, reported fail`.
`check_commands.py selftest` exits 0; `--mutate=noinline|nocd|nodoc|swap|keeppath` each exit 1.

## Real disagreements

1. **Fixed.** `python3 hp/solution_sheets.py check` exit 1. c7872eacf added rows with an empty A to
   `second_solution_low.csv`. With ffcb8675a: exit 0, `all checks pass`, 10.5 min (so over this task's 300 s).
2. **Proposal.** `lean/review/make_mustfail_leanreal.py --check` exit 1; `lean/README.md:479` says 0. 4f1bbf038 added
   `floor5`, `omega_gap45`, `control_gap45_not` and `yBudget45_pos` without regenerating. `Axioms_leanreal.lean` lacks
   4 lines and `MustFail_leanreal_3.lean` 4 `wrong_` theorems. Regenerating takes the README's count from 220 to 224,
   which needs a Lean build.
3. **Proposal.** `lean/review/make_mustfail_leanmap.py --check` exit 1; `lean/README.md:447` says 0. bcea3ecaa added a
   6-line block to `Axioms_leanmap.lean` by hand. Teach the generator that block.
4. **Proposal.** `solver/proof/start_cover_M2.py --selftest`, with and without `--box=data/A_M_box_M3_1e-10.json`, exits
   1; so do the `--rerun` forms (`proof/A_M.md:581-583`, `proof/A_M2.md:554-555`). 53991f84a changed
   `fixed_point_M.py` (M = 7 settings), so its sha256 is 24f385393086c3a8 and the boxes record 1f1945fa8089f4b1. Only
   check (a), the hash, fails; the set inclusions (b) and (c) hold. Its `--mutate` controls exit 1 for that reason too,
   so they show nothing now. Proposal: re-stamp the two boxes, as e7b349431 and 8e35789a8 did.

## Failures that depend on the machine

- `solver/inner_stokes/inner_nb.py check 1 3 5 7` exit 1: the M = 7 worst ratio is 30 against a bar of 10 (stored log
  3.6); raw I964-rpi5 has the same. **`proof/B_tail_M7.md:195-196` is wrong for this check**: it says the compiled
  backend's checks pass on both machines. Proposed: "with the compiled backend's checks passing on win2; on rpi5 the
  M = 7 noise ratio of `inner_nb.py check 1 3 5 7` is 30 against its bar of 10."
- `solver/matter/ell_orth.py selftest` exit 1: the planted case wants two seeds' roots more than 1e-5 apart; here
  6.7e-6. An x86 log has 4.4e-3, and a Mac log passes. The bar tests scatter that the BLAS decides.

## Other things wrong or stale

- `hp/parts_quoted.py --selftest` can no longer pass: it looks for digits the README has replaced.
  `notes/DD_PARTS.md` says so. Proposal: plant on a number the README has now.
- `b5_label.py check --mutate=Ct2` and `=scale` exit 0 by design (they print that the mutation was caught).
- `hf_points.py selftest` needs point records from paths of another machine. With a local copy: exit 0, mutation 1,
  the 14 errors equal the stored output; only the predictor labels differ.
- `j1_h2_path_M3.py check` fails here on a missing raw file, and its message reads like a bound failure.

## Text fixed (stage 4)

| command as it was | written now | exit, with its mutation |
|---|---|---|
| `miss_map.py check` | `... check data/miss_map.csv` | 0, 1 |
| `gen_react.py --check` (3 places) | `review/gen_react.py --src=../solver/newmath/mode_reaction_R.txt --check` | 0, 1 |
| `hf_points.py selftest` | `... selftest --seed=GRID` | 0, 1 |

## Not done

- 47 commands are quoted in shorthand, without the state or raw folder they need. Their full forms could not be run
  here, so their texts are unchanged.
- 8 collector errors: prose read as a mode, a flag taken without its mode, or the wrong folder. The full forms that
  could run pass (`plan_auto_gain.py planted --check`, `axi_thresholds.py table --check`, `wave_lobes.py check`,
  `series_digits.py --check`, `complex_amp.py --M=3 check`).
- 37 commands need multidouble 6.7.0 or a newer Rust kernel (5.1.0 here, no build allowed).
- 26 need raw data or files outside the repository.
- 18 hit 300 s and 1 hit 2.5 GB: not run, not failing. `m7_zero_mp.py check --zero=...` hit 300 s again on its own.
- 12 controls fired while their base command fails too: they show nothing here.
- Authorship: `notes/SECOND_BRANCH.md:7`, `proof/B1_flow_review.md:3`, `proof/B8_algebra_review.md:3` and
  `proof/J_arc_review.md:3` have other wording and are unchanged.

## Checks

CHECKS

## relations.csv

No row changes: nothing in `RELATIONS.md` (origin/merge/relations, b663e18f4) is about this.

## Proposed findings row (status: measured)

> Of 780 check commands named in notes, docstrings and workflows, 573 ran on rpi5 and 355 passed. Besides missing
> packages and inputs, four no longer held: solution_sheets (fixed), the leanreal and leanmap must-fail generators,
> and start_cover_M2's certificate rerun after fixed_point_M.py changed.

## Proposed issue comment

> Ran the check commands the repository names: 355 of 573 pass on rpi5. One real failure is fixed
> (`solution_sheets.py check`). Three need a decision: regenerate the leanreal must-fail files (needs a Lean build),
> teach the leanmap generator a hand-added block, and re-stamp two `start_cover_M2` certificate boxes. The table of
> all commands is `data/check_commands.csv`.

## On this machine

`git archive` in the blobless raw clone began downloading far more than the folder asked for. I stopped it at 5.4 GB.
The partial pack is in `~/.local/share/Trash/files/tmp_pack_DZq10g` and can be deleted.

## Every command that did not pass

The table is from the first run's logs. Controls that fired and commands over the limits are left out; they are in
`data/check_commands.csv`.

