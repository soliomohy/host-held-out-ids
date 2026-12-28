# Testbed v3: second capture for Paper 2's planted-problem study (U2, option C)

Built 2026-11-29 from testbed v2 (`../testbed_v2/`, unchanged). What differs and why: `BUILD_PLAN.md`.
In short: two subnets joined by a router container, 60 devices in 8 roles, attacks produced by standard tools (nmap,
hping3, mosquitto clients, slowhttptest, hydra, dirb, iodine), full packet capture on the ops bridge, and two flow
exporters run offline (nfstream as in v2, and Zeek), both labelled with the same marker-port rule.

Safety (unchanged in principle): one dedicated VM; both Docker networks `internal: true`; attack targets restricted to
172.31.1.0/24 and 172.31.2.0/24 in `node/attack.py`; rate caps; DNS, NTP and the DNS-tunnel server serve the lab only.
`run_session.sh` refuses to run a session unless field<->ops routing works and no device reaches an outside address.
Never run this on a shared or campus network.

## 1. VM
A NEW dedicated VM (not the v2 one, so v2 stays reproducible): 8 vCPU, 16 GB RAM, 150 GB disk (full pcaps are kept).
Then, as root, from this folder: `bash setup_vm.sh` (Docker, tcpdump, mergecap, the nfstream venv, the Zeek image, and
the bridge setting the router needs).

## 2. Smoke run first (about 1.5 h)
```
cd testbed_v3 && python3 gen_compose.py > docker-compose.yml
sudo setsid nohup env CONTROL_MIN=3 HOURS=1 ./run_session.sh 0 balanced > s0.log 2>&1 < /dev/null &
tail -f s0.log      # Ctrl+C stops watching, not the run
```
Send back the end of `s0.log`. What to check: the routing/isolation line; all 11 families labelled in BOTH exporters;
only-attack sources = 0; control-window attacks = 0; the random-split RF MCC (difficulty); pcap size per hour.

## 3. Real sessions (after the smoke run is reviewed), on different days
```
sudo setsid nohup env SEED=1 ./run_session.sh 1 balanced > s1.log 2>&1 < /dev/null &   # day 1
sudo setsid nohup env SEED=2 ./run_session.sh 2 balanced > s2.log 2>&1 < /dev/null &   # day 2
sudo setsid nohup env SEED=3 ./run_session.sh 3 balanced > s3.log 2>&1 < /dev/null &   # day 3
sudo setsid nohup env SEED=4 HOSTS_PER_FAMILY=1 ./run_session.sh 4 host_confined > s4.log 2>&1 < /dev/null &   # day 4
sudo setsid nohup env SEED=5 HOSTS_PER_FAMILY=4 ./run_session.sh 5 host_confined > s5.log 2>&1 < /dev/null &   # day 5
```
Each takes CONTROL_MIN + HOURS + export time (about 5 h). Bring back `labels/*.nfstream.csv`, `labels/*.zeek.csv`
and `labels/*.attacks.jsonl`.

## VM used (2026-11-29)
One dedicated virtual machine: 8 vCPU, 16 GB of memory, 150 GB of disk, Debian 12.

## Smoke-run history
- Smoke 1 (2026-11-29, HOURS=1): images built (device image base python:3.12-slim is now Debian trixie); 66/66
  containers; routing field<->ops OK, no route outside, marker rule present. 169,515 nfstream / 169,532 Zeek flows in
  1.07 h; all 11 families in both; only-attack sources 0; control-window attacks 0; marker ports on benign 0; pcap
  758 MB/h. Problems: ssh_bruteforce 15,387 flows (91% of attacks: hydra quit at once because sshd offers no password
  login, and the loop restarted it); dns_tunnel 3 / 1 flows (iodine keeps one socket); random-split RF MCC 0.9993 /
  0.9989 (too easy, driven by the ssh flood). Fixed: one guess per hydra run + 2-8 s pause; iodine restarted every
  20-40 s. Smoke 2 to confirm composition and difficulty.
- Smoke 2 (2026-11-30, HOURS=1, after the ssh/dns fixes): 155,329 nfstream / 154,897 Zeek flows in 1.07 h; all 11
  families in both exporters with identical attack counts (ssh_bruteforce 91, dns_tunnel 8); only-attack sources 0;
  control-window attacks 0; marker ports on benign 0; attack share 0.010; random-split RF MCC 0.9958 (nfstream) /
  0.9884 (Zeek). For comparison, v2's real 4-h sessions: attack share 0.021-0.023, RF MCC 0.931-0.936; v2's own
  smoke 2 was 0.9877, so 1-h smokes run easier than 4-h sessions (more of the quiet families accumulate). v3 has more
  benign devices (60 vs 40) at the same attack rates, hence the lower attack share. Decision: run session 1 and judge
  difficulty on the real 4-h data; if its RF MCC is >= 0.995, add look-alikes / lower flood rates before sessions 2-3.

## Session history
- Session 1, round 1 (2026-11-30, balanced, 4.51 h; kept as a PILOT, not used in the study): 632,257 nfstream /
  630,209 Zeek flows; attack 7,591 (share 0.012), all 11 families; only-attack sources 0; control-window attacks 0;
  marker ports on benign 0. Random-split RF MCC **0.9952** (nfstream) / 0.9923 (Zeek); host-grouped 0.9922 / 0.9947.
  The nfstream value meets the rule fixed above (>= 0.995), so the look-alike change is triggered.
  Diagnosis (local RF on the nfstream labels, 9 features): http_probe, ssh_bruteforce, mqtt_flood, synflood, scan,
  udpflood and dns_tunnel flows share NO (dst port, protocol, L7, flags, in/out packets) cell with any benign flow;
  mqtt_bruteforce and mqtt_exfil share all of theirs, slow_conn 53%, slow_scan 33%. Most important features: IN_BYTES,
  duration, IN_PKTS.
- Change (round 2, 2026-11-30, before any further session): five benign look-alikes on the ops roles, each a normal
  operations task that produces flows in the empty cells (node/sensor.py): link_check (curl, short requests, some
  404s; dash+gw, every 5-15 min), ssh_wrong_user (stale inventory, key rejected; dash+gw, 10-30 min), bulk_forward
  (store-and-forward with mosquitto_pub -l; gw, 15-45 min), tcp_health (connect + RST to 1883/80; dash+gw, 2-6 min),
  port_inventory (connect to 6-14 common ports on one ops server; dash+gw, 15-45 min). curl added to the node image.
  No attack rate changed (floods are already 5/s). udpflood and dns_tunnel get no look-alike (no realistic benign
  counterpart in this network); reported as such.
- Rule for round 2 (fixed now, before the run): session 1 is re-run with the round-2 configuration and sessions 2-3
  and the host-confined ones use the same configuration. There is NO further tuning round: whatever difficulty the
  re-run gives is reported, with the pilot and this change described in the paper.
- Session 1, round 2 (started 2026-11-30 evening, SEED=1, same attack schedule as the pilot; THIS is session 1 of the
  study): 636,702 nfstream / 634,698 Zeek flows in 4.50 h; attack 7,691 (share 0.012), all 11 families; only-attack
  sources 0; control-window attacks 0; marker ports on benign 0. Random-split RF MCC **0.9889** (nfstream) / **0.9885**
  (Zeek); host-grouped 0.9863 / 0.9858. Below the 0.995 rule; per the rule fixed before the run, no further tuning.
  Attack-flow counts differ slightly from the pilot (e.g. http_probe 298 vs 189, scan 805 vs 790): the tools' own
  timing and attack.py's random choices are not seeded; the campaign schedule (family, source, target, time) is.
  Effect of the look-alikes (exact (port, protocol, L7, flags, in/out packets) cells shared with benign): mqtt_flood
  0 -> 100%, slow_scan 33 -> 57%. The others land ONE PACKET away from the attack cells rather than in them:
  ssh_wrong_user 13/11 packets vs hydra 12/10; curl link_check 6/4 vs dirb 6/5; tcp_health 3/1 (SYN, ACK, RST) vs
  hping synflood 2/1 (SYN, RST). scan (random high ports) and udpflood, dns_tunnel still have no benign neighbour.
  Recorded as a property of v3 (attack tools leave tool-specific packet counts), not tuned further.
- Session 2 (started 2026-12-01 ~00:40 UTC, SEED=2, round-2 configuration; began about one hour after session 1 ended,
  so "different day" holds only by calendar date; actual start times will be reported): 633,760 nfstream / 631,780
  Zeek flows in 4.48 h; 75 attacks planned, attack flows 8,399 (share 0.013), all 11 families; only-attack sources 0;
  control-window attacks 0. Random-split RF MCC **0.9949** (nfstream) / **0.9956** (Zeek); host-grouped 0.9930 /
  0.9954. Higher than session 1 (0.9889 / 0.9885); reported as session-to-session variation (different seed, so
  different attack sources and timing); no tuning, per the rule fixed before session 1's re-run.
  One label error found by the stray-marker check (1 flow, both exporters): a DNS reply from the resolver (172.31.2.12:53)
  to the attacker's iodine port 29417, 18.3 s after that dns_tunnel window ended (outside the 2 s slack), so labelled
  benign. Kept as labelled by the stated rule; documented as 1 of 633,760 flows (session 1 had 0).
- Session 3 (started 2026-12-02 ~00:07 UTC, SEED=3, balanced, round-2 configuration): 66/66 containers; routing OK, no route outside, marker rule present; capture on idsbr_o; control window 30 min. Ended with [8/8] DONE (checked 2026-12-02 from the backup of ~13:40 UTC): 641,404 nfstream / 639,489 Zeek flows in 4.53 h; 73 attacks planned, attack flows 7,853 nfstream (share 0.012), all 11 families (slow_scan 96, dns_tunnel 50 the smallest); only-attack sources 0; control-window attacks 0 (72,040 / 71,833 control flows); marker-range ports on benign flows 0 (both exporters). Random-split RF MCC **0.9924** (nfstream) / **0.9945** (Zeek), below the 0.995 limit; host-grouped 0.9900 / 0.9873. slow_scan recall 0 on both splits (as in earlier sessions, a known hard family; not tuned).
- Session 4 (started 2026-12-03 ~00:54 UTC, SEED=4, host_confined, HOSTS_PER_FAMILY=1 = P5_h1): 66/66 containers;
  routing OK, no route outside, marker rule present; capture on idsbr_o; control window 30 min (00:54:42-01:24:42).
  Ended with [8/8] DONE at 05:31 UTC; backed up to the Mac 2026-12-03 (sizes equal to the VM's). Checked 2026-12-03
  (smoke_check.py on the backup; its role section needs docker-compose.yml, which is only on the VM, and is in s4.log):
  643,640 nfstream / 641,604 Zeek flows in 4.57 h; 80 attacks planned; attack flows 8,564 in both (share 0.013), all
  11 families (dns_tunnel 40 the smallest, slow_scan 90); every family from exactly one planned source host
  (attacks.jsonl); only-attack sources 0; control-window attacks 0 (71,999 / 71,792 control flows); marker-range
  ports on benign flows 0 (both exporters, s4.log). Random-split RF MCC **0.9955** (nfstream) / **0.9917** (Zeek):
  nfstream is above the 0.995 limit, reported as session-to-session variation, no tuning (rule fixed before session
  1's re-run). Host-grouped RF MCC -0.0004 / -0.0005, one draw: only slow_conn's and slow_scan's hosts fell on the
  test side, neither family seen in training, recall 0; the other nine families have no test flows. This one draw
  is not the P5 measurement (impact.py's host splits are).
  Found in this check, true of every session: Zeek writes one flow per udpflood attack with the target as source
  (172.31.2.10:1883 -> attacker, UDP), 7 per session in sessions 1-4 (7 udpflood attacks each); nfstream has none.
  The labeller matches either direction, so these are correct attack labels; but a host-grouped split by
  IPV4_SRC_ADDR puts them in the web server's group, so in Zeek udpflood has 2 source groups (1 attacker + the
  server). Kept as Zeek's orientation (not changed); stated with the P5 results.
- Session 5 scheduled 2026-12-03 ~20:30 UTC as a one-off systemd timer on ids-testbed3 (launch mechanism only; script,
  settings and mode unchanged): `sudo systemd-run --unit=testbed-s5 --on-calendar="2026-12-04 00:05:00 UTC"
  --working-directory=$HOME/testbed_v3 --setenv=SEED=5 --setenv=HOSTS_PER_FAMILY=4 /bin/bash -c "./run_session.sh 5
  host_confined > s5.log 2>&1 < /dev/null"`. Checked: timer next Fri 2026-12-04 00:05:00 UTC; unit has
  WorkingDirectory=~/testbed_v3, SEED=5, HOSTS_PER_FAMILY=4. VM had 96 GB free (session 4 used ~8 GB).
- Session 5 (started by the timer 2026-12-04 00:05:00 UTC, SEED=5, host_confined, HOSTS_PER_FAMILY=4 = P5_h4):
  66/66 containers; routing OK, no route outside, marker rule present; capture on idsbr_o; control window 30 min
  (control_start 00:06, control_end 00:36 file times). Ended with [8/8] DONE at 04:40 UTC (Zeek CSV 04:42); the
  transient unit is gone after exit, as expected; journal: "Deactivated successfully" at 04:42:09 (exit 0). Backed up to the Mac 2026-12-04 (backup_runs.sh; label and attack
  file sizes equal to the VM's). Checked 2026-12-04 (smoke_check.py on the backup; role section in s5.log):
  644,580 nfstream / 642,549 Zeek flows in 4.55 h; 75 attacks planned and 75 in attacks.jsonl; attack flows 7,801
  in both (share 0.012), all 11 families (dns_tunnel 38 the smallest, slow_scan 103); every family from exactly
  4 planned source hosts, all 4 used, 0 attacks outside the plan (attacks.jsonl); only-attack sources 0;
  control-window attacks 0 (72,044 / 71,845 control flows). Random-split RF MCC **0.9945** (nfstream) / **0.9925**
  (Zeek), both below the 0.995 limit. Host-grouped RF MCC 0.9989 / 0.9978, one draw (families with test flows were
  all seen in training; five families had no test flows); not the P5 measurement. Zeek udpflood shows 5 source
  groups (4 attackers + the server orientation noted under session 4).
  Stray-marker check 1 (both exporters), the same kind as session 2's: a DNS query from soil10 (172.31.1.29:22506,
  a marker-range port) to the resolver 172.31.2.12:53, 37.6 s after soil10's dns_tunnel window ended (outside the
  2 s slack), so labelled benign. Kept as labelled by the stated rule; documented as 1 of 644,580 flows.

## Settings for sessions 4-5 (fixed 2026-12-02, before either session; session 3 running)
- Seeds: sessions 1-3 were run with SEED = session number (1, 2, 3), not SEED=1 as first written above; the commands
  above now show what was run. Sessions 4 and 5 continue this: SEED=4 and SEED=5. The attack schedule's random stream
  is `Random(SEED * 1000 + session)` (run_campaign.py), so every session's schedule is distinct and stated.
- Host confinement (P5): session 4 HOSTS_PER_FAMILY=1 (P5_h1), session 5 HOSTS_PER_FAMILY=4 (P5_h4), as in strand E.
  The family-to-host assignment depends only on --assign-seed (default 7, unchanged), not on SEED; hosts are drawn
  from the benign devices, and with 4 hosts the sources rotate so that all four are used.
- Everything else as sessions 1-3 (round-2 configuration, CONTROL_MIN 30, HOURS 4, P_ATTACKER unused in this mode).
  One session per calendar day: session 4 on 2026-12-03 at the earliest, session 5 the day after.

## Analysis settings for v3 (fixed 2026-12-02, before any planting, detection or impact run on v3)
Strand E's procedure, unchanged, on the v3 clean base = balanced sessions 1-3 pooled in time order (session 0, the
smoke run, is not part of it), once per exporter: nfstream (`labels/balanced_s{1,2,3}.nfstream.csv`) and Zeek
(`labels/balanced_s{1,2,3}.zeek.csv`). P5 comes from sessions 4-5 (captured) when they exist. Only what the v3
addressing forces is adapted; each is the v2 rule restated for v3's subnets:
- P2 address 172.31.1.250 (v2: 172.30.0.250): inside the lab's field subnet, never assigned; plant.py refuses it if
  it occurs in the base.
- P8 tag addresses 172.31.1.240-243 (v2: 172.30.0.240-243), same check.
- P4 donor rule (lab devices + attacker, no servers or router; v2: 172.30.0.20-60):
  `172\.31\.1\.(2\d|[3-5]\d|6[0-6])|172\.31\.2\.(2\d|3[0-3])` (61 addresses, all seen as sources in both exporters).
- Roles for the role-stratified host split and per-role false alarms: `planting/testbed_v3_roles.json`, written from
  gen_compose.py's role lists and addressing (67 addresses; every source of both exporters is in it).
- Code (defaults unchanged, so v2 and A-lite reproduce): plant.py `--p2-addr`, `--p8-addrs`; impact.py `--roles`;
  run_detect_local.sh reads BASE / PL / OUT / PLANT_ARGS from the environment.
- Outputs: data/testbed_v3/planted_{nfstream,zeek}/ and results_planted_v3/{nfstream,zeek}/. Nothing from v3 goes into
  the paper before sessions 4-5 are captured and the whole v3 analysis has run.

## XGBoost amendment X1 (2026-12-05)
xgb runs with base_score=0.5 for v2 and v3 alike, all reruns on the Mac; see planting/README.md (Amendment X1) and
results_planted_v3/XGB_DIVERGENCE_NOTES.md.
- Run 2026-12-05 01:03-05:36 UTC on the Mac (compute/run_x1_mac.sh, logs results_x1_logs/): re-planted files identical
  to the manifests (v2 29, v3 Zeek 27; nfstream md5-checked); records v2 1,510 + P5 100, v3 nfstream 1,510, Zeek 1,510;
  no errors. Outputs impact_xgb_x1.jsonl / impact_xgb_p5_x1.jsonl; pre-X1 records kept unchanged.
- Pre-fixed check (xgb AUC < 0.65 where rf AUC > 0.9, records scored by both), before -> after:
  v2 1 -> 0 of 1,010; v2 P5 0 -> 0 of 100; v3 nfstream 308 -> 0 of 1,480; v3 Zeek 158 -> 0 of 1,480.
- Correction (2026-12-05, found while running the L1 check): the v2 counts quoted for X1 and L1 were computed against
  results_planted/impact_rf.jsonl only (1,040 of v2's 1,610 rf records; the second rf stream impact_rf_b.jsonl and
  impact_rf_p5.jsonl were left out). Against all rf records (1,580 scored by both): xgb before X1 7, after 0 (not
  1 -> 0 of 1,010); lgbm before L1 11 (not 0). v3 counts are unaffected (one rf file per exporter). The check's
  definition is unchanged; only its v2 inputs were incomplete.
- Summaries: summary_x1/ beside summary/ (pre-X1, kept; the old v2 summary was first rebuilt from its inputs, rf, rf_b,
  xgb, lgbm and the P5 files, and matched byte for byte, two long tables up to row order). Pooled impact verdicts that
  change: v2 9 of 126 (|impact change| median 0.04, max 4.69 MCC points), v3 nfstream 29 of 116, Zeek 23 of 116 (median
  CI half-width 6.13 -> 0.12 and 4.28 -> 0.08). Gap-change verdicts that change: v2 3 of 33 (P4_t10/t30/t60),
  nfstream 4 of 31, Zeek 5 of 31.
- v2-v3 comparison redone: results_planted_v3/IMPACT_COMPARISON_X1.{md,_impact.csv,_gap.csv} (pre-X1 kept). Impact
  same/differs/missing nfstream 82/34/10 (pre-X1 75/41/10), Zeek 85/31/10 (75/41/10); gap change nfstream 27/4/2
  (21/10/2), Zeek 28/3/2 (20/11/2). Missing = P5, not yet run on v3.
- v3 P5 impact runs (2026-12-05, compute/run_impact_v3_p5.sh): rf and lgbm on the VMs that ran the main v3 rf/lgbm
  (ids-reeval nfstream, reeval-6 Zeek), xgb with X1 on the Mac; 100 records per classifier and exporter, none failed.
  Planted P5 files identical on VMs and Mac (md5 nfstream 44fb7f01.../ad42f61b..., Zeek 2ee67e8f.../98ec4d91...).
  Pre-fixed check on P5: xgb 0 / 0 (nfstream / Zeek) of 100; lgbm low-AUC 0 / 0.
- summary_x1/ rebuilt with P5 (4,830 records each); comparison with v2 now complete: impact same/differs/missing
  nfstream 87/39/0, Zeek 90/36/0; gap change 29/4/0, 30/3/0. P5_h1 host split: v2 -54.5 +/- 20.1, nfstream -61.3 +/- 19.9,
  Zeek -49.0 +/- 14.8 (same); P5_h4 host split not distinguishable on any base. The P5 "differs" rows are random and
  control splits where every base is within 1.3 points of zero (v2 slightly negative and distinguishable, v3 slightly
  positive or not distinguishable).
- Not for the paper until the whole v3 analysis is reviewed.
- Still open: lgbm's low-AUC records on P6/P6c k1 (undiagnosed, unchanged by X1); Paper 2's v2 tables that pool xgb
  are to be refilled from summary_x1/ with the change stated.

## Zeek TCP_FLAGS fix (2026-12-02, before session 4 and before any impact run on v3; after v3 detection had run once)
- Found while explaining a v3 detection difference (results_planted_v3/DETECTION_NOTES.md, P7_c3): `zeek_flows.py`
  ORed flags over Zeek's `history` letters for every protocol, so UDP flows (history D/d) got TCP_FLAGS 8 (PSH);
  nfstream and the NF datasets write 0 for non-TCP. Not a documented approximation; a mapping error.
- Fix: TCP_FLAGS from `history` for TCP only, 0 otherwise (zeek_flows.py). Sessions 4-5 use the fixed converter
  (copy it to the VM before session 4). Sessions 1-3: the labelled Zeek CSVs are corrected with
  `capture/fix_zeek_tcpflags.py` (non-TCP rows' TCP_FLAGS -> 0, every other byte unchanged; equivalent to
  re-running the converter and the labeller, which does not read TCP_FLAGS), written to data/testbed_v3/zeek_fixed/
  (md5 74c7e550..., eed0508c..., d250d770...; originals 469b73cb..., cb4200d1..., 3f4047be... stay in the backup).
  Changed rows: 420,207 / 417,734 / 423,353; checked: all other columns and all TCP rows identical.
- The v3 Zeek analysis is redone on the corrected files; the first Zeek detection run is kept as
  results_planted_v3/zeek_pre_fix/ and disclosed. The session-log Zeek difficulty numbers above (RF MCC) were computed
  before the fix; they are recomputed on the corrected files and reported beside them.
- Recomputed on the corrected Zeek files (smoke_check.py, 2026-12-02): random-split RF MCC s1 0.9885 (before 0.9885),
  s2 0.9950 (0.9956), s3 0.9945 (0.9945); host-grouped 0.9858 / 0.9954 / 0.9873 (s1 before: see session 1 entry;
  s2 0.9954; s3 0.9873). The fix moves no session across the 0.995 line that was not already at it (s2 Zeek was
  above it before and is at it now; reported as before, no tuning).
- Fixed zeek_flows.py copied to ids-testbed3 on 2026-12-02 (md5 6e82faf5ab5ca8860c7c8eb37616fde0), before session 4.

## Amendment L1 (LightGBM boost_from_average=False), 2026-12-06
Results, checks and claim changes: planting/README.md (Amendment L1, RESULT). v3 summaries: results_planted_v3/<ex>/impact/summary_l1/;
comparison IMPACT_COMPARISON_L1.*. Paper 2's second-capture table now comes from summary_l1.
