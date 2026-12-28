#!/usr/bin/env bash
# Split parsing (A9 note, 2026-12-01): editcap -i 100 pieces -> the code's step-1 parser, unchanged, on batches of
# pieces in parallel -> lucid_merge.py. Resumable: a batch with its .data file is skipped.
#   bash lucid_parse_split.sh <pcap dir> <work dir> <DOS2018|DOS2017> [files per batch, default 12]
# Output: <work dir>/100t-100n-<TYPE>-preprocess.data
set -euo pipefail
SRC=$1; W=$2; TYPE=$3; B=${4:-12}
PY=~/miniconda3/envs/lucid/bin/python; L=~/reeval/lucid-ddos; R=~/reeval
mkdir -p "$W"
if [ ! -f "$W/split.done" ]; then
  mkdir -p "$W/pieces"
  for f in "$SRC"/*.pcap; do
    echo "$(date -u +%T) splitting $(basename "$f")"
    editcap -i 100 -F pcap "$f" "$W/pieces/$(basename "$f" .pcap).pcap" 2>&1 | tail -2 || true
  done
  # batches of similar sizes (largest first), so one batch's time is not set by a single big piece
  i=0; ls -S "$W"/pieces/*.pcap | while read -r p; do
    b=$(printf "%03d" $((i / B))); mkdir -p "$W/batch_$b"; mv "$p" "$W/batch_$b/"; i=$((i + 1)); done
  touch "$W/split.done"
fi
echo "$(date -u +%T) $(ls -d "$W"/batch_* | wc -l) batches of up to $B pieces"
for d in "$W"/batch_*; do
  out="$d/100t-100n-$TYPE-preprocess.data"
  [ -f "$out" ] && { echo "skip $(basename "$d")"; continue; }
  echo "$(date -u +%T) parsing $(basename "$d") ($(ls "$d"/*.pcap | wc -l) pieces, $(du -sh "$d" | cut -f1))"
  ( cd "$L" && $PY lucid_dataset_parser.py --dataset_type "$TYPE" --dataset_folder "$d/" --packets_per_flow 100 \
      --dataset_id "$TYPE" --traffic_type all --time_window 100 ) > "$d/parse.log" 2>&1
  grep "flows (tot,ben,ddos)" "$d/parse.log" | sed 's/| options.*//' || { echo "no summary in $d/parse.log"; exit 1; }
done
echo "$(date -u +%T) merging"
$PY "$R/lucid_merge.py" --out "$W/100t-100n-$TYPE-preprocess.data" "$W"/batch_*/100t-100n-"$TYPE"-preprocess.data
echo "$(date -u +%T) ALL DONE"
