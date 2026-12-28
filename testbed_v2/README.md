# Testbed v2: controlled capture for the planted-artifact study (Paper 2)

Built 2026-11-23 from the Paper 1 testbed (`../testbed/`, left unchanged). Plan: `../paper2_material/PLAN_planted_artifacts.md`.

## What changed from v1
| | v1 (Paper 1) | v2 |
|---|---|---|
| Devices | 7 benign + attack-only attacker | 40 benign (10 soil, 10 air, 6 pump, 4 cam, 4 dash, 6 gateway) + attacker that also sends normal traffic; counts set in `gen_compose.py` |
| Addresses | dynamic | fixed (172.30.0.20+), same in every session |
| Benign behaviour | MQTT + HTTP | + DNS (dnsmasq, `*.farm.lab`), NTP (chrony), firmware checks and downloads, REST polling, SSH admin sessions to gateways, idle periods |
| Campaign | random families and sources | modes `balanced` (clean base), `host_confined` (P5), `time_confined` (P6); fixed family-to-host / family-to-session assignments |
| Attack families | 6, floods at 50/s | 11: the 6 v1 families with floods lowered to 20/s, plus 5 quieter ones run longer at benign-like rates: `mqtt_exfil` (valid credentials), `slow_scan`, `ssh_bruteforce` (against gateways), `http_probe`, `dns_tunnel`; targets broker, web, gateways and the lab DNS |
| Benign look-alikes | none | failed connections to closed ports, MQTT reconnect storms, stale-credential logins, gateway discovery sweeps, NXDOMAIN lookups, gateway backups over MQTT |
| Sessions | one continuous run | numbered sessions (`SESSION` column), flow start time kept (`FLOW_START_MILLISECONDS`) |
| Checks | label counts | `smoke_check.py`: volume, only-attack sources, control window, difficulty (random vs host-grouped RF) |
Safety is unchanged: one dedicated VM, `internal: true` Docker network (no route out), attack targets restricted to
172.30.0.0/24 in `node/attack.py`, rate caps. DNS and NTP serve the lab only (no upstream). The SSH key is generated inside
the image and only used inside the isolated network. Never run this on a shared or campus network.

## 1. VM (Proxmox, as for v1 in ../RUNBOOK.md)
Suggested: 8 vCPU, 16 GB RAM, 100 GB disk (estimate; the smoke run reports what it actually uses). Then:
`sudo bash setup_vm.sh` (Docker + /opt/nf Python with nfstream, pandas, scikit-learn).

## 2. Smoke run first (about 75 minutes; 1 hour so all 11 families appear)
```
cd testbed_v2 && python3 gen_compose.py > docker-compose.yml
sudo CONTROL_MIN=3 HOURS=1 KEEP_PCAP=1 ./run_session.sh 0 balanced
```
Send back the last 30 lines. What to check: all containers running; flows per hour; only-attack sources = 0;
control-window attacks = 0; difficulty (if the random-split MCC is >= 0.995 the base is too easy and we lower attack
rates or add mimicry before the long runs); pcap size per hour (`du -sh labels/balanced_s0.pcap*`).

## 3. Real sessions (after the smoke run is reviewed)
```
# always detached (survives a closed SSH session); watch with: tail -2 s1.log
sudo setsid nohup env SEED=1 ./run_session.sh 1 balanced > s1.log 2>&1 < /dev/null &   # on different days if possible
sudo SEED=1 ./run_session.sh 2 balanced
sudo SEED=1 ./run_session.sh 3 balanced
sudo SEED=1 ./run_session.sh 1 host_confined   # P5 (one session, or more)
sudo SEED=1 ./run_session.sh 1 time_confined   # P6: run sessions 1-3 of this mode for a full time-confined set
```
Each takes CONTROL_MIN + HOURS + ~5 min. Bring back `labels/*.csv` and `labels/*.attacks.jsonl` (pcaps only if asked).

## Smoke-run history
- Smoke 1 (2026-11-23, 6 families, floods 50/s): pipeline OK, labels OK, but random-split MCC 1.0000 and host-grouped 0.9946 (too easy); no pcap written (tcpdump privilege drop; fixed with -Z root and a log).
- Smoke 2 (2026-11-24, 11 families, floods 20/s, HOURS=1): 108,440 flows in 1.08 h; attack share 0.060; only-attack sources 0; control-window attacks 0; pcap 144 MB/h-ish (snaplen 128); random-split RF MCC 0.9877, host-grouped 0.5854. Floods/scan still 93% of attack flows; dns_tunnel only 6 flows (one socket per attack). Fixed: dns_tunnel new port per query; scan/syn/udp 5/s for 15-40 s; smoke_check now prints per-family recall.
- Smoke 3: to confirm flow composition after those fixes. First attempt was cut off by a closed SSH session (run detached since); a second attempt stopped because a manual pkill hit the new capture. Leftover nfstream workers from earlier runs were found; run_session.sh now starts the capture in its own process group, stops the group, and clears leftovers at the start.
