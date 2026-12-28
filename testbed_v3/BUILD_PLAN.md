# Testbed v3 (U2, option C): what changes from v2 and why

Purpose: repeat Paper 2's planted-problem study (strand E) on a second base that differs from v2 on the axes the
threats section concedes. Same safety design: one dedicated VM, Docker networks with `internal: true` (no route out),
attack targets restricted to the lab subnets, rate caps.

| Axis | v2 | v3 |
|---|---|---|
| Topology | one /24 (172.30.0.0/24) | two subnets: field 172.31.1.0/24 (sensors, actuators, cameras, attacker) and ops 172.31.2.0/24 (servers, gateways, dashboards), joined by a router container; capture on the ops bridge (every field-to-ops flow is routed through it) |
| Devices | 40, 6 roles | 60, 8 roles: soil 14, air 10, pump 6, valve 6, weather 4, cam 6 (field); dash 6, gw 8 (ops); valve/weather reuse pump/air behaviour with their own topics and schedules |
| Benign schedules | v2 defaults | every role's timers scaled per role (PERIOD_SCALE), different seed |
| Attack code | Python generators (`attack.py`) + nmap/hping3 | standard tools wherever one exists: nmap (scan, slow_scan -T1 connect scan), hping3 (syn/udp floods), mosquitto_pub/sub (mqtt_flood, mqtt_bruteforce, mqtt_exfil), slowhttptest (slow_conn, slowloris against the web server), hydra (ssh_bruteforce), nikto (http_probe), iodine (dns_tunnel, real DNS tunnel to an iodined server) |
| Attack labelling | marker source ports 20000-29999 set in our code | same marker, applied by iptables: attack tools run as user `atk`, and an owner-matched SNAT rewrites their source ports into 20000-29999; nmap/hping3 set ports explicitly as in v2. Marker ports are re-randomised after labelling, as in v2 |
| Flow export | nfstream live on the bridge | pcap on the ops bridge, then two exporters offline: nfstream (as v2) and Zeek conn.log mapped to the same twelve NetFlow fields; both labelled the same way |
| Sessions | 3 balanced a few hours apart + 2 host-confined | 3 balanced on 3 different days + 2 host-confined |

Families and their durations/rate caps are the same eleven as v2 (`orchestrator/run_campaign.py` TYPES), so results
are comparable family by family; only how each attack is produced changes.

Known approximations, to report: Zeek's TCP_FLAGS come from its connection `history` letters (S, H, A, D, F, R; D
mapped to PSH); Zeek's timeouts differ from nfstream's, so flows are split differently (that is part of the point).
VM requirement added in v3: bridged traffic must bypass iptables (`net.bridge.bridge-nf-call-iptables=0`) so the
router can forward between the two internal networks; `run_session.sh` checks that field-to-ops traffic works and
that nothing reaches outside (a ping to a public address must fail) before every session.
