# Third-party software

Nothing below is copied into this repository as a whole. Parts of `reeval/` derive from, patch or call it, and follow its license.

| Software | License | How it is used here |
|---|---|---|
| leakdepth 0.1.3, github.com/Aksamha/leakdepth, commit c5c7e0399d97 | MIT | fetched by `setup.sh`, called by `planting/ld_one.py` |
| DataBadSmells, github.com/DataBadSmells/DataBadSmells, commit 88f3278a30ff | none stated in the repository | fetched by `setup.sh`, run as a program |
| GraphIDS, github.com/lorenzo9uerra/GraphIDS | Apache-2.0 | `reeval/graphids_*.patch` change a few of its lines (file splits, score dump) |
| Anomal-E (Caville et al.) | Apache-2.0 | `reeval/anomale_reeval.py` adapts the published notebook |
| E-GraphSAGE (Lo et al.) | Apache-2.0 | `reeval/egraphsage_reeval.py` adapts the published notebook |
| LUCID (Doriguzzi-Corin et al.) | Apache-2.0 | `reeval/lucid_*.py` call and adapt its code |
| FlowTransformer (Manocchio et al.) | AGPL-3.0 | `reeval/ft_reeval.py` imports its framework; **this file is distributed under AGPL-3.0**, not MIT |
