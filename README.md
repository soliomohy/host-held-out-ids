# Host-held-out evaluation of intrusion detectors: code and results

Code and result files for the paper *Host-Held-Out Evaluation of Network Intrusion Detectors: What Unseen Hosts Cost, and
What Audits Report* (M. Mohy-eddine, K. Bella, A. Guezzaz, M. Azrour). The testbed captures are a separate data archive
(https://doi.org/10.5281/zenodo.25728636); unpack it so that its folders sit in `data/`.

**What you can do with it**
- test an auditing tool against files whose problems are known: `plant_all.sh` writes 29 files per capture;
- rerun the three auditing tools of the paper and compare with our decisions;
- recompute the paper's summaries from the recorded runs, or repeat the runs.

## Quick start (Linux or macOS, about 16 GB of memory; on Windows, use WSL2)
```bash
bash setup.sh                         # three Python environments, two third-party tools at fixed commits
bash plant_all.sh v2                  # first capture: 29 files, about 3 GB, in work/planted_v2
.venv/bin/python verify_planted.py v2 # every file must have the MD5 we recorded
bash detect_all.sh v2                 # the three tools on every file (about an hour), then the decisions
```
`v2` is the first capture; `nfstream` and `zeek` are the two exports of the second (about 4 GB each).
`detect_all.sh` ends by comparing its table with ours, cell by cell.

## Folders
| Path | Content |
|---|---|
| `idsaudit/` | our screening tool (source and tests) |
| `planting/` | planting (`plant.py`), detection (`detect.py`), effect on scores (`impact.py`, `impact_summary.py`) |
| `testbed_v2/`, `testbed_v3/` | the first and second testbed: containers, traffic generators, attack schedule, export, labeling |
| `src/`, `compute/`, `repro/paper2/` | experiments on the public files; `repro/README.md` gives the run order |
| `hostcv/`, `edge_session/` | the warning without training, and the check without session fields, each with its protocol |
| `reeval/` | split preparation, wrappers and patches for the published detectors |
| `results_*/` | recorded runs and summaries |
| `expected/` | MD5 of every planted file, and our detection tables |

The impact numbers in the paper come from `summary_l1/`. `summary/` and `summary_x1/` are the earlier versions, before the
XGBoost and LightGBM corrections explained in `planting/README.md` (amendments X1 and L1); they are kept so that the effect
of each correction can be checked. `results_planted_v3/zeek_pre_fix/` is the first Zeek detection run, before a flag error
was corrected.

## Not included
- **The public files** (NetFlow versions, ToN-IoT, UNSW-NB15, Bot-IoT, Edge-IIoTset, CIC-IDS2017, IoT-23). Get them from their
  publishers; `repro/README.md` names the inputs.
- **The compared tools and published detectors.** `setup.sh` fetches the two tools; `THIRD_PARTY.md` lists the sources.
- **The planted files**, because they are rebuilt byte for byte from the captures.

Some notes and scripts keep the paths and machine names of our own runs. They are records, not instructions. "Paper 2" in the
notes is this paper; scripts that write to `paper2_material/` need that folder to exist (`mkdir -p paper2_material/figures`).

## Safety
The testbeds contain working attack tools. They are rate-capped and refuse any target outside the lab subnets. Run them only
on a dedicated virtual machine without a route to other networks. The passwords in the testbed files exist only there.

## License and citation
Our code is under the MIT License (`LICENSE`); see `THIRD_PARTY.md` for the parts that follow other licenses. Please cite the
paper (`CITATION.cff`).
