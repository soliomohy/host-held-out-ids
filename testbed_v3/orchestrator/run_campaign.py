"""Labelled attack campaign for testbed v3 (one capture session per call; copied from v2, see BUILD_PLAN.md).

v3 changes: two subnets (device addresses read from docker-compose.yml), eight roles, servers on 172.31.2.x, slow_conn
(slowloris, slowhttptest) targets the web server instead of the broker. Families, rate caps, durations and the
scheduling rules are unchanged from v2, so results are comparable family by family.

Modes (Paper 2 planted-artifact study):
  balanced       every attack family appears in every session, launched from randomly chosen sources (dedicated attacker
                 with probability --p-attacker, otherwise any benign device): the CLEAN BASE.
  host_confined  each family is launched only from a fixed set of --hosts-per-family hosts (same set in every session):
                 planted problem P5.
  time_confined  each family runs only in the session(s) it is assigned to (--sessions in total): planted problem P6.
Family-to-host and family-to-session assignments depend only on --assign-seed, so they are identical across sessions.
Ground truth is appended to --labels as JSON lines with mode and session. --dry-run prints the schedule without docker.
"""
import argparse
import json
import random
import subprocess
import time
from pathlib import Path

TYPES = {  # attack -> (target roles, rate cap, duration range in s). Floods lowered from v1 (50/s) to 20/s; the five quieter
    # families run longer at benign-like rates so they produce enough flows (planted-artifact study, smoke run 1 was too easy)
    # smoke run 2: scan/syn/udp floods (one flow per packet) were still 93% of attack flows -> 5/s and 15-40 s
    "scan": (["broker", "web"], 5, (15, 40)), "synflood": (["broker", "web"], 5, (15, 40)),
    "udpflood": (["broker"], 5, (15, 40)), "mqtt_flood": (["broker"], 40, (30, 90)),
    "mqtt_bruteforce": (["broker"], 40, (30, 90)), "slow_conn": (["web"], 0, (30, 90)),   # v3: slowloris -> web
    "mqtt_exfil": (["broker"], 20, (120, 300)), "slow_scan": (["broker", "web", "gw"], 0, (120, 300)),
    "ssh_bruteforce": (["gw"], 0, (120, 300)), "http_probe": (["web"], 0, (120, 300)),
    "dns_tunnel": (["infra"], 0, (120, 300)),
}
IPS = {"broker": "172.31.2.10", "web": "172.31.2.11", "infra": "172.31.2.12"}
PROJECT = "ids-testbed3"
ROLES = ("soil", "air", "pump", "valve", "weather", "cam", "dash", "gw")


def addresses():
    """Service name -> address for every device in the generated compose file (attacker included)."""
    out = {}
    for line in open(Path(__file__).resolve().parents[1] / "docker-compose.yml"):
        s = line.strip()
        if ": {<<: *node" in s and "ipv4_address:" in s:
            out[s.split(":")[0]] = s.split("ipv4_address:")[1].strip(" }")
    return out


ADDR = None


def devices():
    """Benign device service names (attacker excluded), in compose order."""
    global ADDR
    ADDR = ADDR or addresses()
    return [n for n in ADDR if n.startswith(ROLES)]


def gateway_ips():
    global ADDR
    ADDR = ADDR or addresses()
    return [ip for n, ip in ADDR.items() if n.startswith("gw")]


def assignments(devs, families, mode, hosts_per_family, sessions, assign_seed):
    r = random.Random(assign_seed)
    host_of = {f: r.sample(devs, hosts_per_family) for f in families} if mode == "host_confined" else {}
    order = families[:]; r.shuffle(order)
    session_of = {f: (i % sessions) + 1 for i, f in enumerate(order)} if mode == "time_confined" else {}
    return host_of, session_of


def plan(mode, session, sessions, hours, seed, assign_seed, hosts_per_family, p_attacker, gaps, durs, devs, gws=None):
    """Deterministic list of (gap_before_s, family, source, duration_s, target_ip) for one session. `durs` is unused
    (kept for compatibility); each family has its own duration range in TYPES."""
    families = list(TYPES)
    host_of, session_of = assignments(devs, families, mode, hosts_per_family, sessions, assign_seed)
    allowed = [f for f in families if mode != "time_confined" or session_of[f] == session]
    rnd = random.Random(seed * 1000 + session)
    out, t, cycle, used = [], 0.0, [], {}
    gws = gws or gateway_ips()
    while True:
        if not cycle:                                    # balanced draws: every allowed family once per cycle
            cycle = allowed[:]; rnd.shuffle(cycle)
        fam = cycle[-1]
        roles, _, (d0, d1) = TYPES[fam]
        gap = rnd.uniform(*gaps); dur = rnd.randint(d0, d1)
        if t + gap + dur > hours * 3600:
            break
        cycle.pop()
        role = rnd.choice(roles)
        if mode == "host_confined":
            # rotate through the family's assigned hosts so that all of them are used (a random choice left 1-2 of 4
            # unused in a 4-h session, dry run 2026-11-25); the start offset is random
            if fam not in used:
                used[fam] = rnd.randrange(len(host_of[fam]))
            k = used[fam]
            src = host_of[fam][k % len(host_of[fam])]
            used[fam] = k + 1
        else:
            src = "attacker" if rnd.random() < p_attacker else rnd.choice(devs)
        # never let a gateway target itself (addresses from the compose file, v3)
        own = (ADDR or addresses()).get(src)
        dst = rnd.choice([g for g in gws if g != own] or gws) if role == "gw" else IPS[role]
        out.append((gap, fam, src, dur, dst)); t += gap + dur
    return out, host_of, session_of


def container_ip(name):
    return subprocess.check_output(["docker", "inspect", "-f", "{{range .NetworkSettings.Networks}}{{.IPAddress}}{{end}}",
                                    f"{PROJECT}-{name}-1"], text=True).strip()


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--mode", choices=["balanced", "host_confined", "time_confined"], default="balanced")
    ap.add_argument("--session", type=int, default=1)
    ap.add_argument("--sessions", type=int, default=3)
    ap.add_argument("--hours", type=float, default=4.0)
    ap.add_argument("--seed", type=int, default=1)
    ap.add_argument("--assign-seed", type=int, default=7)
    ap.add_argument("--hosts-per-family", type=int, default=1)
    ap.add_argument("--p-attacker", type=float, default=0.2)
    ap.add_argument("--gap", type=int, nargs=2, default=[20, 120], help="benign-only seconds before each attack")
    ap.add_argument("--dur", type=int, nargs=2, default=[20, 90])
    ap.add_argument("--labels", default="labels/attacks.jsonl")
    ap.add_argument("--dry-run", action="store_true")
    a = ap.parse_args()
    devs = devices()
    sched, host_of, session_of = plan(a.mode, a.session, a.sessions, a.hours, a.seed, a.assign_seed,
                                      a.hosts_per_family, a.p_attacker, a.gap, a.dur, devs, gateway_ips())
    print(f"mode={a.mode} session={a.session}/{a.sessions} devices={len(devs)} attacks planned={len(sched)}")
    if host_of: print("family -> hosts:", host_of)
    if session_of: print("family -> session:", session_of)
    if a.dry_run:
        from collections import Counter
        print("families:", dict(Counter(f for _, f, _, _, _ in sched)))
        print("targets:", dict(Counter(d for _, _, _, _, d in sched)))
        print("distinct sources:", len({s for _, _, s, _, _ in sched}), "| from attacker:", sum(s == "attacker" for _, _, s, _, _ in sched))
        print("attack time share: %.2f" % (sum(d for _, _, _, d, _ in sched) / (a.hours * 3600)))
        return
    Path(a.labels).parent.mkdir(parents=True, exist_ok=True)
    ips = {n: container_ip(n) for n in set(devs) | {"attacker"}}
    for gap, fam, src, dur, dst in sched:
        time.sleep(gap)
        rate = TYPES[fam][1]
        t0 = time.time()
        subprocess.run(["docker", "exec", f"{PROJECT}-{src}-1", "python", "/app/attack.py", fam, dst, str(dur)]
                       + ([str(rate)] if rate else []), check=False)
        rec = {"start": t0, "end": time.time(), "type": fam, "src": src, "src_ip": ips[src], "dst_ip": dst,
               "mode": a.mode, "session": a.session}
        with open(a.labels, "a") as f:
            f.write(json.dumps(rec) + "\n")
        print(rec, flush=True)


if __name__ == "__main__":
    main()
