#!/usr/bin/env bash
# Lists GraphIDS split files that have no finished run (.done), per dataset. Read-only.
# From the Mac:  ssh the GPU host 'pct exec 300 -- bash -s' < reeval/graphids_missing.sh
for d in /opt/reeval/splits/graphids/*/; do
  n=$(basename $d); miss=""
  for f in $d*.npz; do p=$(basename $f .npz); [ -f /opt/reeval/runs/graphids/$n/$p.done ] || miss="$miss $p"; done
  echo "$n: $(ls $d*.npz | wc -l) splits, missing:${miss:- none}"
done
