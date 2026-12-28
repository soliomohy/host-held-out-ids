#!/usr/bin/env bash
# One labelled capture session of testbed v3. Run as root from testbed_v3/ inside the dedicated lab VM.
#   ./run_session.sh <session-number> <mode>        mode: balanced | host_confined | time_confined
# Run it detached so it survives a closed SSH session:
#   sudo setsid nohup env HOURS=4 ./run_session.sh 1 balanced > s1.log 2>&1 < /dev/null &
# Env: CONTROL_MIN (30)  HOURS (4)  SEED (1)  SESSIONS (3)  HOSTS_PER_FAMILY (1)  P_ATTACKER (0.2)  KEEP_PCAP (1)
# v3: full packet capture on the ops bridge, then two exporters offline (nfstream and Zeek), both labelled the same way.
# Output: labels/<mode>_s<session>.nfstream.csv and .zeek.csv (+ attacks .jsonl, logs, pcap kept by default).
set -euo pipefail
S=${1:?session number}; MODE=${2:?mode}
CONTROL_MIN=${CONTROL_MIN:-30}; HOURS=${HOURS:-4}; SEED=${SEED:-1}; SESSIONS=${SESSIONS:-3}
HPF=${HOSTS_PER_FAMILY:-1}; PA=${P_ATTACKER:-0.2}; KEEP_PCAP=${KEEP_PCAP:-1}
PY=/opt/nf/bin/python
ZEEK_IMAGE=${ZEEK_IMAGE:-zeek/zeek:lts}
cd "$(dirname "$0")"
TAG=${MODE}_s${S}; mkdir -p labels
rm -f labels/$TAG.*

echo "[1/8] resources: $(nproc) CPUs, $(free -g | awk '/Mem/{print $2}') GB RAM, $(df -BG --output=avail . | tail -1) free"
[ "$(sysctl -n net.bridge.bridge-nf-call-iptables 2>/dev/null || echo 0)" = 0 ] || \
  { echo "net.bridge.bridge-nf-call-iptables must be 0 (see setup_vm.sh), or the router cannot forward"; exit 1; }
for r in soil air pump valve weather cam dash gw generic; do  # firmware images for OTA downloads (1-5 MB random, lab only)
  [ -s web/ota/fw-$r.bin ] || head -c $(( (RANDOM % 5 + 1) * 1048576 )) /dev/urandom > web/ota/fw-$r.bin
done
[ -s docker-compose.yml ] || python3 gen_compose.py > docker-compose.yml

echo "[2/8] build and start"
docker compose up -d --build
sleep 60
EXPECTED=$(docker compose config --services | wc -l)
RUNNING=$(docker compose ps --status running --services | wc -l)
echo "containers running: $RUNNING / $EXPECTED"
[ "$RUNNING" -eq "$EXPECTED" ] || { docker compose ps; echo "not all containers are running"; exit 1; }
ip link show idsbr_o >/dev/null

echo "[3/8] routing and isolation checks"
P=ids-testbed3
docker exec $P-soil1-1 ping -c 2 -W 2 172.31.2.11 >/dev/null || { echo "FAIL: field -> ops (web) not reachable"; exit 1; }
docker exec $P-gw1-1 ping -c 2 -W 2 172.31.1.20 >/dev/null || { echo "FAIL: ops -> field not reachable"; exit 1; }
if docker exec $P-soil1-1 ping -c 2 -W 2 1.1.1.1 >/dev/null 2>&1 || docker exec $P-gw1-1 ping -c 2 -W 2 1.1.1.1 >/dev/null 2>&1; then
  echo "FAIL: a lab device reaches an outside address; stopping"; docker compose down; exit 1
fi
docker exec $P-attacker-1 iptables -t nat -S POSTROUTING | grep -q "gid-owner 1500" || { echo "FAIL: marker SNAT rule missing"; exit 1; }
echo "routing OK (field <-> ops), no route outside, marker rule present"

echo "[4/8] capture on idsbr_o (ops bridge; all field-to-ops traffic is routed through it)"
tcpdump -i idsbr_o -n -s 0 -C 1000 -W 500 -Z root -w labels/$TAG.pcap > labels/$TAG.tcpdump.log 2>&1 &
TCPD=$!
sleep 10; kill -0 $TCPD || { cat labels/$TAG.tcpdump.log; exit 1; }

echo "[5/8] benign-only control window: ${CONTROL_MIN} min"
date +%s > labels/$TAG.control_start; sleep $((CONTROL_MIN*60)); date +%s > labels/$TAG.control_end

echo "[6/8] campaign: mode=$MODE session=$S/$SESSIONS hours=$HOURS"
$PY orchestrator/run_campaign.py --mode $MODE --session $S --sessions $SESSIONS --hours $HOURS --seed $SEED \
    --hosts-per-family $HPF --p-attacker $PA --labels labels/$TAG.attacks.jsonl

echo "[7/8] flush, stop capture, export twice, label"
sleep 150
kill -INT $TCPD; sleep 5
docker compose down
ls labels/$TAG.pcap* | sort -V > labels/$TAG.pcaplist
mergecap -F pcap -w labels/$TAG.merged.pcap $(cat labels/$TAG.pcaplist)
du -sh labels/$TAG.merged.pcap
touch labels/$TAG.attacks.jsonl
# exporter 1: nfstream (same settings as v2, offline from the pcap)
$PY capture/flows.py --pcap labels/$TAG.merged.pcap --out labels/$TAG.nfstream_raw.csv > labels/$TAG.nfstream.log 2>&1
# exporter 2: Zeek (offline, no network), conn.log as JSON
mkdir -p labels/zeek_$TAG
docker run --rm --network none -v "$PWD/labels:/data" -w /data/zeek_$TAG $ZEEK_IMAGE \
    sh -c "zeek --version && zeek -C -r /data/$TAG.merged.pcap LogAscii::use_json=T" > labels/$TAG.zeek.log 2>&1
$PY capture/zeek_flows.py labels/zeek_$TAG/conn.log labels/$TAG.zeek_raw.csv
for X in nfstream zeek; do
  echo "--- label ($X)"
  $PY capture/label_flows.py --flows labels/$TAG.${X}_raw.csv --attacks labels/$TAG.attacks.jsonl \
      --out labels/$TAG.$X.csv --session $S --seed $SEED
  $PY smoke_check.py labels/$TAG.$X.csv --control labels/$TAG.control_start labels/$TAG.control_end
done
[ "$KEEP_PCAP" = 1 ] || rm -f labels/$TAG.pcap* labels/$TAG.merged.pcap

echo "[8/8] DONE -> labels/$TAG.nfstream.csv and labels/$TAG.zeek.csv"
