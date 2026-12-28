#!/usr/bin/env bash
# One labelled capture session of testbed v2. Run as root from testbed_v2/ inside the dedicated lab VM.
#   ./run_session.sh <session-number> <mode>        mode: balanced | host_confined | time_confined
# Run it detached so it survives a closed SSH session:
#   sudo setsid nohup env HOURS=4 ./run_session.sh 1 balanced > s1.log 2>&1 < /dev/null &
# Env: CONTROL_MIN (30)  HOURS (4)  SEED (1)  SESSIONS (3)  HOSTS_PER_FAMILY (1)  P_ATTACKER (0.2)  KEEP_PCAP (0)
# Output: labels/<mode>_s<session>.csv (+ .jsonl ground truth, capture log, optional pcaps), summary printed at the end.
set -euo pipefail
S=${1:?session number}; MODE=${2:?mode}
CONTROL_MIN=${CONTROL_MIN:-30}; HOURS=${HOURS:-4}; SEED=${SEED:-1}; SESSIONS=${SESSIONS:-3}
HPF=${HOSTS_PER_FAMILY:-1}; PA=${P_ATTACKER:-0.2}; KEEP_PCAP=${KEEP_PCAP:-0}
PY=/opt/nf/bin/python
cd "$(dirname "$0")"
TAG=${MODE}_s${S}; mkdir -p labels
rm -f labels/$TAG.*

echo "[1/7] resources: $(nproc) CPUs, $(free -g | awk '/Mem/{print $2}') GB RAM, $(df -BG --output=avail . | tail -1) free"
for r in soil air pump cam dash gw generic; do      # firmware images for OTA downloads (1-5 MB, random bytes, lab only)
  [ -s web/ota/fw-$r.bin ] || head -c $(( (RANDOM % 5 + 1) * 1048576 )) /dev/urandom > web/ota/fw-$r.bin
done
[ -s docker-compose.yml ] || python3 gen_compose.py > docker-compose.yml

echo "[2/7] build and start"
docker compose up -d --build
sleep 45
EXPECTED=$(docker compose config --services | wc -l)
RUNNING=$(docker compose ps --status running --services | wc -l)
echo "containers running: $RUNNING / $EXPECTED"
[ "$RUNNING" -eq "$EXPECTED" ] || { docker compose ps; echo "not all containers are running"; exit 1; }
ip link show idsbr0 >/dev/null

echo "[3/7] capture on idsbr0"
# leftovers from an interrupted run (nfstream worker processes survive their parent) would keep capturing
pkill -f "capture/flows.py" 2>/dev/null || true; sleep 1
# own process group, so that stopping it also stops nfstream's worker processes
setsid $PY capture/flows.py --iface idsbr0 --out labels/$TAG.flows_raw.csv > labels/$TAG.capture.log 2>&1 &
CAP=$!
# -Z root: Debian's tcpdump otherwise drops to user "tcpdump", which cannot write into the root-owned labels/ folder
if [ "$KEEP_PCAP" = 1 ]; then tcpdump -i idsbr0 -n -s 128 -C 500 -W 200 -Z root -w labels/$TAG.pcap > labels/$TAG.tcpdump.log 2>&1 & TCPD=$!; fi
sleep 10; kill -0 $CAP || { cat labels/$TAG.capture.log; exit 1; }
if [ "$KEEP_PCAP" = 1 ] && ! kill -0 $TCPD 2>/dev/null; then echo "WARNING: tcpdump stopped:"; cat labels/$TAG.tcpdump.log; fi

echo "[4/7] benign-only control window: ${CONTROL_MIN} min"
date +%s > labels/$TAG.control_start; sleep $((CONTROL_MIN*60)); date +%s > labels/$TAG.control_end

echo "[5/7] campaign: mode=$MODE session=$S/$SESSIONS hours=$HOURS"
$PY orchestrator/run_campaign.py --mode $MODE --session $S --sessions $SESSIONS --hours $HOURS --seed $SEED \
    --hosts-per-family $HPF --p-attacker $PA --labels labels/$TAG.attacks.jsonl

echo "[6/7] flush, stop capture, label"
sleep 150
kill -INT -- -$CAP 2>/dev/null || kill -INT $CAP 2>/dev/null || true; [ "$KEEP_PCAP" = 1 ] && kill -INT $TCPD 2>/dev/null || true
# wait (up to 120 s) until the exporter and all its workers have exited, so the flow file is complete before labelling
# (smoke 3: workers kept writing flows_raw.csv after the labelled file had been produced)
for i in $(seq 120); do pgrep -g $CAP >/dev/null 2>&1 || pgrep -f "capture/flows.py --iface idsbr0 --out labels/$TAG" >/dev/null || break; sleep 1; done
pkill -TERM -f "capture/flows.py --iface idsbr0 --out labels/$TAG" 2>/dev/null && { echo "WARNING: exporter workers had to be terminated"; sleep 3; } || true
[ "$KEEP_PCAP" = 1 ] && { du -sh labels/$TAG.pcap* 2>/dev/null || echo "no pcap written; see labels/$TAG.tcpdump.log"; }
touch labels/$TAG.attacks.jsonl
$PY capture/label_flows.py --flows labels/$TAG.flows_raw.csv --attacks labels/$TAG.attacks.jsonl \
    --out labels/$TAG.csv --session $S --seed $SEED
$PY smoke_check.py labels/$TAG.csv --control labels/$TAG.control_start labels/$TAG.control_end

echo "[7/7] stop"
docker compose down
echo "DONE -> labels/$TAG.csv"
