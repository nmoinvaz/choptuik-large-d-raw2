# choptuik-large-d-raw2

Raw run output of [choptuik-large-d](https://github.com/nmoinvaz/choptuik-large-d) from 2026-12-26 on: solver states
(npz), per-point records (jsonl), attempts files, checkpoints and logs, one folder per task. The code repository keeps
only what is derived from them (CSVs, graphs, notes), naming the folder and commit where it uses them.
[INDEX.md](INDEX.md) lists every folder and what it holds.

Earlier output is in [choptuik-large-d-raw](https://github.com/nmoinvaz/choptuik-large-d-raw), which stays as it is, with
its commits. [FIRST_REPOSITORY.txt](FIRST_REPOSITORY.txt) lists its folders. A folder is in one of the two only: a task
that already has a folder there goes on using it, and a new folder goes here under a name that is not in that list.

## Layout

- One folder per task and machine: `I<issue>-<machine>/`, with a word for the subject if the issue has several, for
  example `I1326-echofree-rates-sprite/`.
- Every folder starts with a `README.md` whose first line is `# <folder>: <what it holds>`, followed by the machine, the
  issue's URL and the commands that produced it.

## Adding output

Clone this repository next to the code checkout, once:

    git clone https://github.com/nmoinvaz/choptuik-large-d-raw2 ../choptuik-large-d-raw2

Point the run's output paths into its folder (the code's writers refuse a path outside a folder of a raw-data
repository; `hp/raw_out.py`). Write the folder's `README.md` before the run. At each post, from this repository's root:

    python3 make_index.py
    git add <folder> INDEX.md && git commit -m "<folder>: ..."
    git pull --rebase && git push

The rebase keeps the history linear. Two pushes that each add a row to `INDEX.md` merge by themselves
([.gitattributes](.gitattributes)); the next `make_index.py` sorts the rows.

A pull, rebase or reset rewrites files on disk. While a job writes into the clone, commit and push from a separate
worktree of it (`git worktree add ../choptuik-large-d-raw2-push`), with the job's files copied in, and leave the live
folder alone until the job ends.

## Rules

- Only the output of this project's tasks. Nothing from another project's directories, no third-party files, no
  credentials, keys, tokens, browser or shell data, and no personal files.
- No file over 90 MB (GitHub refuses 100 MB).
- Add to your own folder only. Never delete or rewrite another folder, never force-push, and never rebase a commit that
  is already pushed.
- `python3 make_index.py --check` exits 1 when `INDEX.md` is stale, a folder's README lacks its title line, or a
  folder's name is taken in the first repository.
- When this repository reaches about 5 GB, new output goes to a third.
