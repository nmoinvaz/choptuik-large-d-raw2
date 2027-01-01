# I1326-polelit-m3: searches and checks behind the prior-work note on the reversals

Machine: m3
Issue: https://github.com/nmoinvaz/choptuik-large-d/issues/1326
Code branch: wip/i1326-polelit, the addendum of 2027-01-01 in notes/LIT_REVIEW.md.

Downloaded texts and abstracts are not kept here. The scripts were run from a work folder with an `api/` subfolder.

    python3 search5.py > search5.log      # arXiv and INSPIRE since 2024; writes api/search5.tsv
    python3 screen5.py > screen5.log      # word screen of those records
    python3 search_cites.py > search_cites.log   # what cites the two sigma-model papers, and three arXiv words
    python3 bib.py api/bib.json           # bibliographic records from INSPIRE and Crossref
    python3 kasner_check.py               # sympy; exit 0
    python3 kasner_check.py --mutate=q    # exit 1

| file | holds |
|---|---|
| search5.log | each query and its number of hits |
| search5_ids.tsv | query key and arXiv id or INSPIRE record of every hit |
| screen5_titles.log | the records the screen kept, id and title |
| search_cites.log | its hits |
| bib.json | the records checked |
| kasner.log, kasner_mut.log | the Kasner values check and its planted fault |
