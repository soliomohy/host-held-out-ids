#!/usr/bin/env bash
# Anomal-E run lists, one per CPU VM (31 runs on NF-CSE-CIC-IDS2018-v2; fixed 2026-11-27 before any full run).
# Each VM runs whole seeds (own, host, ctrl of the same seed together) so that protocols can be compared seed by
# seed as results arrive; the reproduction run own_s13 goes first on ids-reeval. 8 / 8 / 8 / 7 runs, about 14 h each.
# Usage:  bash anomale_runlists.sh <alias>   prints that VM's list;  without an argument, prints all four.
list() {
  case $1 in
    ids-reeval) echo "own_s13 own_s0 host_s0 ctrl_s0 own_s1 host_s1 ctrl_s1 own_s8" ;;
    reeval-6)   echo "own_s2 host_s2 ctrl_s2 own_s3 host_s3 ctrl_s3 host_s8 ctrl_s8" ;;
    reeval-7)   echo "own_s4 host_s4 ctrl_s4 own_s5 host_s5 ctrl_s5 own_s9 host_s9" ;;
    reeval-8)   echo "own_s6 host_s6 ctrl_s6 own_s7 host_s7 ctrl_s7 ctrl_s9" ;;
    *) echo "unknown VM: $1" >&2; return 1 ;;
  esac
}
if [ $# -eq 1 ]; then list "$1"; else for k in ids-reeval reeval-6 reeval-7 reeval-8; do echo "$k: $(list $k)"; done; fi
