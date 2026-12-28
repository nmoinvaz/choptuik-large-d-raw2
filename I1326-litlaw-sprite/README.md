# I1326-litlaw-sprite: reference checks of the prior work for the period law

Machine: a Fly sprite (x86-64 Linux).
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326

`reflist.csv` and `reflist.out`: `solver/lit/ref_list_check.py`, 27 works against INSPIRE and Crossref (exit 0).
`reflist_planted.csv`: the same with a planted wrong entry (exit 1). `bib1.csv`, `bib2.csv`: `solver/lit/bib_check.py`.
