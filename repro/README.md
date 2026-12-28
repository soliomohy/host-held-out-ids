# Reproducing Paper 2

All paths are relative to the project root. Environments: `.venv` (idsaudit, runner, figures), `third_party/venv_ld`
(leakdepth 0.1.3, commit c5c7e0399d97), `third_party/venv_dbs` (DataBadSmells, commit 88f3278a30ff, pinned requirements).
VM steps run in `~/ids-compute-bundle` on the compute VM (see `compute/`).

## Paper 2 — run order
| Step | Command | Produces | Used for |
|---|---|---|---|
| 1 | `.venv/bin/python repro/paper2/s1_make_cmp_samples.py` | `third_party/cmp_data/{NF-ToN-IoT,NF-UNSW-NB15,ToN-raw,Edge-raw}.csv` | tool comparison, file checks |
| 2 | `.venv/bin/python repro/paper2/s2_make_dbs_inputs.py` | `third_party/cmp_meta/*.json`, `cmp_data/Edge-small.csv`, `Edge-50k.csv` | DataBadSmells runs |
| 3 | `.venv/bin/python repro/paper2/s3_make_cic2017_sample.py` | `data/audit_new/cic2017/cic2017_sample400k.csv`, `cmp_data/CIC2017-100k.csv`, its metadata | external check |
| 4 | `bash repro/paper2/s4_run_tools.sh` | `results_audit/{cmp,ton_raw,unsw_raw,botiot_raw_full,c4ctl,cic2017,leakdepth}/`, `third_party/cmp_results/` | Sections 5.1-5.4, Tables tab:overlap, tab:tools |
| 5 | `.venv/bin/python repro/paper2/s5_nfunsw_perclass_check.py` | printed | NF-UNSW explanation (Section 5.4) |
| 6-7 | called from step 4 (`s6_leakdepth_dedup_check.py`, `s7_leakdepth_cic2017.py`) | printed / `results_audit/leakdepth/CIC2017-sample.json` | twins after dedup; CIC-IDS2017 |
| VM | `compute/run_batch6.sh`, `compute/run_batch7.sh` (bundles `batch6_bundle.tgz`, `batch7_bundle.tgz`) | `results_step2/A_group_*`, `results_ctrl/` | host experiments |
| 8 | `.venv/bin/python src/group10_ctrl_table.py` | `paper2_material/tab_group10_ctrl.tex` | Table tab:group10ctrl |
| 8b | `bash repro/paper2/s8_twinfree_host_mac.sh` (NF-ToN, NF-UNSW) + VM `compute/run_batch8.sh` (bundle `batch8_bundle.tgz`; NF-CSE, Edge) | `results_twinhost/A_twin_*.jsonl` | twin-free host experiment |
| 8c | `.venv/bin/python src/twinhost_table.py` | `paper2_material/tab_twinhost.tex` | Table tab:twinhost |
| 9 | `.venv/bin/python src/make_figures_paper2.py` | `paper2_material/figures/*.pdf,png` | Figures 2-6 (Fig 1 is TikZ) |
| 10 | `cd paper2_material && pdflatex main && bibtex main && pdflatex main && pdflatex main` | `main.pdf` | the draft |

**Verified 2026-11-23:** steps 1-3 regenerate all 15 data/metadata files byte-for-byte (MD5) when run into an empty
directory (`python s1_... /tmp/x`, `s2_... /tmp/x /tmp/y`, `s3_... /tmp/z`). Step 4 was not re-run end to end; its
commands are the ones used, collected from the session.

Inputs that must be downloaded by hand: NF-* NetFlow files (UQ), `data/audit_new/{ton,unsw,botiot}` (UNSW SharePoint),
`data/new/DNN-EdgeIIoT-dataset.csv`, `data/audit_new/cic2017/GeneratedLabelledFlows.zip`
(CIC; MD5 5ca3f8f69e3514950681615824149973).

**Known gaps:** the full 61-column DataBadSmells Edge run (in `third_party/run_dbs.sh`) crashed after ~2 h because its
metadata listed text columns from the first 50,000 rows only; it was replaced by the 20-column, 50,000-row run.
The raw Edge C1-C3 run and the NF-CSE / CIC-IoT-2023 C1/C2 runs were done on the VM (commands in step 4's comments).

