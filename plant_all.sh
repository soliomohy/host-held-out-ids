#!/usr/bin/env bash
# Plant every problem into one capture (seed 0). Usage: bash plant_all.sh v2|nfstream|zeek   -> work/planted_<capture>
set -eu
cd "$(dirname "$0")"
C=${1:?v2, nfstream or zeek}; PY=${PY:-.venv/bin/python}; O=work/planted_$C; mkdir -p "$O"
if [ "$C" = v2 ]; then D=data/testbed_v2; X=""; A=()
else D=data/testbed_v3; X=.$C
  A=(--p2-addr=172.31.1.250 --p8-addrs=172.31.1.240,172.31.1.241,172.31.1.242,172.31.1.243
     '--device-re=172\.31\.1\.(2\d|[3-5]\d|6[0-6])|172\.31\.2\.(2\d|3[0-3])'); fi
for f in balanced_s1 balanced_s2 balanced_s3 host_confined_s4 host_confined_s5; do
  [ -s "$D/$f$X.csv" ] || gzip -dk "$D/$f$X.csv.gz"
done
$PY planting/plant.py --base $D/balanced_s1$X.csv $D/balanced_s2$X.csv $D/balanced_s3$X.csv --out "$O" --seed 0 \
  --captured P5_h1=$D/host_confined_s4$X.csv:hosts_per_family=1 P5_h4=$D/host_confined_s5$X.csv:hosts_per_family=4 ${A[@]+"${A[@]}"}
