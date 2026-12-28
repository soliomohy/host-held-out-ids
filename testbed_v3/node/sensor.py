"""Benign smart-agriculture device behaviour for testbed v3 (copied from v2; MQTT, HTTP/REST, DNS, NTP, OTA, SSH).

v3 changes: NODE_ROLE names the device (topic, OTA image) while BEHAV selects the behaviour (valve -> pump,
weather -> air); every timer and the publish interval are scaled by PERIOD_SCALE; gateways sweep the field subnet;
the per-device random stream is seeded differently from v2.

Compared with v1: names are resolved through the lab DNS (*.farm.lab), devices sync time with the lab NTP server,
check for and occasionally download firmware (OTA), gateways aggregate and expose SSH, dashboards poll a REST status
endpoint and log into gateways, and every device has idle periods. Benign look-alikes (failed connections, reconnect
storms, stale-credential logins, gateway discovery sweeps, NXDOMAIN lookups, gateway backups) make some normal traffic
resemble attacks, as in real networks. All timing is jittered and seeded per device.
"""
import json
import os
import random
import socket
import struct
import subprocess
import time

import paho.mqtt.client as mqtt
import requests

ROLE = os.environ.get("NODE_ROLE", "idle")
BEHAV = os.environ.get("BEHAV", ROLE)
SCALE = float(os.environ.get("PERIOD_SCALE", "1.0"))
NID = os.environ.get("NODE_ID", "node")
BROKER, WEB, NTP = "broker.farm.lab", "web.farm.lab", "ntp.farm.lab"
USER, PWD = "sensor", "T3stbed-Only-Passw0rd!"
rnd = random.Random("v3-" + os.environ.get("SEED", "1") + NID)


def client():
    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"{NID}-{rnd.randint(0, 9999)}")
    c.username_pw_set(USER, PWD)
    c.connect(BROKER, 1883, keepalive=rnd.choice([30, 60, 120]))
    c.loop_start()
    return c


def reading():
    return {
        "soil": lambda: {"moisture": round(rnd.uniform(10, 60), 1), "temp": round(rnd.uniform(12, 30), 1)},
        "air": lambda: {"temp": round(rnd.uniform(5, 40), 1), "hum": round(rnd.uniform(20, 95), 1)},
        "pump": lambda: {"state": rnd.choice(["on", "off"]), "flow": round(rnd.uniform(0, 12), 2)},
        "cam": lambda: {"frame": "x" * rnd.randint(200, 4000)},
        "dash": lambda: {"q": "status"},
        "gw": lambda: {"zone": rnd.randint(1, 6), "devices": rnd.randint(3, 12)},
    }.get(BEHAV, lambda: {})()


def sntp():
    """One SNTP request to the lab NTP server (UDP 123)."""
    s = socket.socket(socket.AF_INET, socket.SOCK_DGRAM); s.settimeout(2)
    s.sendto(b"\x1b" + 47 * b"\0", (NTP, 123))
    try:
        s.recvfrom(48)
    finally:
        s.close()


def ota():
    """Check the firmware manifest; sometimes download an image."""
    m = requests.get(f"http://{WEB}/ota/manifest.json", timeout=5).json()
    if rnd.random() < 0.15:
        requests.get(f"http://{WEB}/ota/{m.get(ROLE, m['default'])}", timeout=60)


def rest():
    requests.get(f"http://{WEB}/api/status.json", params={"node": NID}, timeout=5)


def ssh_admin():
    gws = [ip for ip in os.environ.get("GATEWAY_IPS", "").split(",") if ip]
    if gws:
        subprocess.run(["ssh", "-o", "ConnectTimeout=3", f"root@{rnd.choice(gws)}",
                        rnd.choice(["uptime", "df -h /", "cat /proc/loadavg", "ip -s link"])],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)


# ---------------------------------------------------------------- benign look-alikes (normal events that resemble attacks)
def failed_conn():
    """Connection to a closed port (TLS port not enabled, stale config): SYN answered by RST, like a scan probe."""
    host, port = rnd.choice([(BROKER, 8883), (WEB, 8080), (WEB, 443), (BROKER, 1884)])
    for _ in range(rnd.choice([1, 1, 2, 3])):
        s = socket.socket(); s.settimeout(1)
        try:
            s.connect((host, port))
        except Exception:
            pass
        finally:
            s.close()
        time.sleep(rnd.uniform(0.2, 2))


def reconnect_storm():
    """Burst of short MQTT reconnects with valid credentials (after a radio drop or broker restart)."""
    for _ in range(rnd.randint(5, 15)):
        try:
            c = client(); time.sleep(rnd.uniform(0.02, 0.2)); c.loop_stop(); c.disconnect()
        except Exception:
            pass
        time.sleep(rnd.uniform(0.05, 0.5))


def stale_credential():
    """One login with an outdated password (rejected), then a normal login: looks like a guess."""
    c = mqtt.Client(mqtt.CallbackAPIVersion.VERSION2, client_id=f"{NID}-{rnd.randint(0, 9999)}")
    c.username_pw_set(USER, "old-" + PWD[:6])
    try:
        c.connect(BROKER, 1883, keepalive=10); c.loop_start(); time.sleep(0.2); c.loop_stop(); c.disconnect()
    except Exception:
        pass
    c = client(); time.sleep(0.1); c.loop_stop(); c.disconnect()


def discovery():
    """Gateway inventory sweep: TCP connects to a few devices on management ports, like a slow scan."""
    n = int(os.environ.get("N_FIELD", "47"))
    for _ in range(rnd.randint(5, 15)):
        s = socket.socket(); s.settimeout(0.5)
        try:
            s.connect((f"172.31.1.{20 + rnd.randrange(n)}", rnd.choice([22, 80, 1883, 502])))
        except Exception:
            pass
        finally:
            s.close()
        time.sleep(rnd.uniform(0.1, 1.0))


def nx_lookup():
    """Lookup of a name that does not exist (typo, stale config): an NXDOMAIN query, like DNS tunnelling noise."""
    label = "".join(rnd.choice("abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(rnd.randint(6, 20)))
    try:
        # v3: some lookups fall under t.farm.lab, which the resolver forwards to the tunnel server, so resolver-to-
        # tunnel-server traffic is not attack-only in the clean base
        zone = "t.farm.lab" if rnd.random() < 0.3 else "farm.lab"
        socket.getaddrinfo(f"{label}.{zone}", 80)
    except Exception:
        pass


def backup_sync():
    """Gateway uploads a configuration or log backup over MQTT: large payload on an unusual topic, like exfiltration."""
    c = client()
    for i in range(rnd.randint(1, 4)):
        c.publish(f"farm/backup/{NID}", json.dumps({"part": i, "data": "b" * rnd.randint(2000, 8000)}), qos=1)
        time.sleep(rnd.uniform(0.1, 0.5))
    c.loop_stop(); c.disconnect()


# ---------------------------------------------------------------- v3 round-2 look-alikes (2026-11-30, after session 1:
# random-split RF MCC 0.9952 >= 0.995, the rule fixed in README before the session). Session 1's diagnosis: http_probe,
# ssh_bruteforce, mqtt_flood, synflood and scan flows had NO benign flow in the same (port, protocol, flags, packet
# counts) cells. Each event below is a normal operations task that produces such flows. Standard tools (curl, ssh,
# mosquitto_pub) are used, as the attacks use tools, so the client implementation is not a shortcut either.
def link_check():
    """Dashboard/gateway link checker: one short request per page, some pages missing (404), like path probing."""
    pages = ["index.html", "snapshot.txt", "api/status.json", "ota/manifest.json", "favicon.ico", "robots.txt",
             "status", "health", "api/v1/zones", "old/index.html", "dashboard/", "metrics"]
    for page in rnd.sample(pages, rnd.randint(3, 8)):
        head = ["-I"] if rnd.random() < 0.3 else []
        subprocess.run(["curl", "-s", "-o", "/dev/null", "-m", "5", *head, f"http://{WEB}/{page}"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=10)
        time.sleep(rnd.uniform(0.3, 3))


def ssh_wrong_user():
    """Admin script with a stale inventory: SSH as a user that does not exist on the gateway (key rejected)."""
    gws = [ip for ip in os.environ.get("GATEWAY_IPS", "").split(",") if ip]
    if gws:
        subprocess.run(["ssh", "-o", "BatchMode=yes", "-o", "ConnectTimeout=3",
                        f"{rnd.choice(['pi', 'admin', 'ubuntu', 'farm'])}@{rnd.choice(gws)}", "uptime"],
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)


def bulk_forward():
    """Store-and-forward after an uplink outage: buffered readings sent in bulk with mosquitto_pub, several batches."""
    for _ in range(rnd.randint(2, 6)):
        lines = "\n".join(json.dumps({"seq": i, "zone": rnd.randint(1, 6), "buf": "r" * rnd.randint(80, 520)})
                          for i in range(rnd.randint(8, 30))) + "\n"
        subprocess.run(["mosquitto_pub", "-h", BROKER, "-u", USER, "-P", PWD, "-i", f"{NID}-fwd{rnd.randint(0, 9999)}",
                        "-t", f"farm/buffer/{NID}", "-q", str(rnd.choice([0, 1])), "-l"], input=lines.encode(),
                       stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, timeout=20)
        time.sleep(rnd.uniform(0.2, 2))


def tcp_health():
    """Liveness probe: open a TCP connection to a service and abort it (RST, no data), as load balancers do."""
    host, port = rnd.choice([(BROKER, 1883), (BROKER, 1883), (WEB, 80)])
    for _ in range(rnd.randint(1, 3)):
        s = socket.socket(); s.settimeout(1)
        s.setsockopt(socket.SOL_SOCKET, socket.SO_LINGER, struct.pack("ii", 1, 0))   # close -> RST
        try:
            s.connect((host, port))
        except Exception:
            pass
        finally:
            s.close()
        time.sleep(rnd.uniform(0.1, 1))


def port_inventory():
    """Asset inventory: TCP connects to a list of common service ports on one ops server, like a connect scan."""
    target = rnd.choice([BROKER, WEB, "infra.farm.lab"])
    ports = [21, 22, 23, 25, 53, 80, 110, 123, 143, 443, 502, 1883, 3306, 5432, 6379, 8080, 8443, 8883, 9000, 9090]
    for port in rnd.sample(ports, rnd.randint(6, 14)):
        s = socket.socket(); s.settimeout(0.5)
        try:
            s.connect((target, port))
        except Exception:
            pass
        finally:
            s.close()
        time.sleep(rnd.uniform(0.05, 0.6))


class Every:
    """Fire an action at jittered intervals (mean seconds)."""
    def __init__(self, mean):
        mean *= SCALE                                   # v3: per-role schedule scaling
        self.mean, self.next = mean, time.time() + rnd.uniform(0, mean)

    def due(self):
        if time.time() >= self.next:
            self.next = time.time() + rnd.uniform(0.5, 1.5) * self.mean
            return True
        return False


def main():
    if BEHAV == "idle":
        while True:
            time.sleep(3600)
    topic = f"farm/{ROLE}/{NID}"
    t_http, t_ntp, t_ota = Every(rnd.uniform(4, 10)), Every(rnd.uniform(300, 900)), Every(rnd.uniform(600, 1800))
    t_rest = Every(rnd.uniform(20, 60)) if BEHAV in ("dash", "gw") else None
    t_ssh = Every(rnd.uniform(300, 1200)) if BEHAV == "dash" else None
    # benign look-alikes (rates are per device; all roles unless noted)
    t_fail, t_storm, t_nx = Every(rnd.uniform(300, 900)), Every(rnd.uniform(1800, 5400)), Every(rnd.uniform(600, 1800))
    t_stale = Every(rnd.uniform(1200, 3600)) if BEHAV in ("dash", "gw") else None
    t_disc = Every(rnd.uniform(300, 900)) if BEHAV == "gw" else None
    t_backup = Every(rnd.uniform(600, 1200)) if BEHAV == "gw" else None
    # round-2 look-alikes (ops roles; field devices do not run admin tooling)
    ops = BEHAV in ("dash", "gw")
    t_link = Every(rnd.uniform(300, 900)) if ops else None
    t_sshbad = Every(rnd.uniform(600, 1800)) if ops else None
    t_bulk = Every(rnd.uniform(900, 2700)) if BEHAV == "gw" else None
    t_health = Every(rnd.uniform(120, 360)) if ops else None
    t_inv = Every(rnd.uniform(900, 2700)) if ops else None
    if BEHAV in ("dash", "gw"):                      # keep one subscription open
        sub = client(); sub.subscribe("farm/#" if BEHAV == "dash" else f"farm/+/+")
    while True:
        try:
            if rnd.random() < 0.01:                  # idle period (maintenance, low battery, radio off)
                time.sleep(rnd.uniform(120, 600))
            c = client()
            for _ in range(rnd.choice([1, 1, 2, 3])):
                c.publish(topic, json.dumps(reading()), qos=rnd.choice([0, 1]))
                time.sleep(rnd.uniform(0.05, 0.4))
            c.loop_stop(); c.disconnect()
            if t_http.due():
                requests.get(f"http://{WEB}/{rnd.choice(['index.html', 'snapshot.txt'])}", timeout=5)
            if t_ntp.due():
                sntp()
            if t_ota.due():
                ota()
            if t_rest and t_rest.due():
                rest()
            if t_ssh and t_ssh.due():
                ssh_admin()
            for timer, action in ((t_fail, failed_conn), (t_storm, reconnect_storm), (t_nx, nx_lookup),
                                  (t_stale, stale_credential), (t_disc, discovery), (t_backup, backup_sync),
                                  (t_link, link_check), (t_sshbad, ssh_wrong_user), (t_bulk, bulk_forward),
                                  (t_health, tcp_health), (t_inv, port_inventory)):
                if timer and timer.due():
                    try:
                        action()
                    except Exception:
                        pass
        except Exception:
            time.sleep(2)
        time.sleep(rnd.expovariate(1 / (SCALE * {"cam": 1.0, "dash": 3, "gw": 2.5}.get(BEHAV, 2))))


if __name__ == "__main__":
    main()
