"""Benign smart-agriculture device behaviour for testbed v2 (MQTT, HTTP/REST, DNS, NTP, OTA, SSH), role-driven.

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
NID = os.environ.get("NODE_ID", "node")
BROKER, WEB, NTP = "broker.farm.lab", "web.farm.lab", "ntp.farm.lab"
USER, PWD = "sensor", "T3stbed-Only-Passw0rd!"
rnd = random.Random(os.environ.get("SEED", "1") + NID)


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
    }.get(ROLE, lambda: {})()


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
    n = int(os.environ.get("N_DEVICES", "40"))
    for _ in range(rnd.randint(5, 15)):
        s = socket.socket(); s.settimeout(0.5)
        try:
            s.connect((f"172.30.0.{20 + rnd.randrange(n)}", rnd.choice([22, 80, 1883, 502])))
        except Exception:
            pass
        finally:
            s.close()
        time.sleep(rnd.uniform(0.1, 1.0))


def nx_lookup():
    """Lookup of a name that does not exist (typo, stale config): an NXDOMAIN query, like DNS tunnelling noise."""
    label = "".join(rnd.choice("abcdefghijklmnopqrstuvwxyz0123456789") for _ in range(rnd.randint(6, 20)))
    try:
        socket.getaddrinfo(f"{label}.farm.lab", 80)
    except Exception:
        pass


def backup_sync():
    """Gateway uploads a configuration or log backup over MQTT: large payload on an unusual topic, like exfiltration."""
    c = client()
    for i in range(rnd.randint(1, 4)):
        c.publish(f"farm/backup/{NID}", json.dumps({"part": i, "data": "b" * rnd.randint(2000, 8000)}), qos=1)
        time.sleep(rnd.uniform(0.1, 0.5))
    c.loop_stop(); c.disconnect()


class Every:
    """Fire an action at jittered intervals (mean seconds)."""
    def __init__(self, mean):
        self.mean, self.next = mean, time.time() + rnd.uniform(0, mean)

    def due(self):
        if time.time() >= self.next:
            self.next = time.time() + rnd.uniform(0.5, 1.5) * self.mean
            return True
        return False


def main():
    if ROLE == "idle":
        while True:
            time.sleep(3600)
    topic = f"farm/{ROLE}/{NID}"
    t_http, t_ntp, t_ota = Every(rnd.uniform(4, 10)), Every(rnd.uniform(300, 900)), Every(rnd.uniform(600, 1800))
    t_rest = Every(rnd.uniform(20, 60)) if ROLE in ("dash", "gw") else None
    t_ssh = Every(rnd.uniform(300, 1200)) if ROLE == "dash" else None
    # benign look-alikes (rates are per device; all roles unless noted)
    t_fail, t_storm, t_nx = Every(rnd.uniform(300, 900)), Every(rnd.uniform(1800, 5400)), Every(rnd.uniform(600, 1800))
    t_stale = Every(rnd.uniform(1200, 3600)) if ROLE in ("dash", "gw") else None
    t_disc = Every(rnd.uniform(300, 900)) if ROLE == "gw" else None
    t_backup = Every(rnd.uniform(600, 1200)) if ROLE == "gw" else None
    if ROLE in ("dash", "gw"):                       # keep one subscription open
        sub = client(); sub.subscribe("farm/#" if ROLE == "dash" else f"farm/+/+")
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
                                  (t_stale, stale_credential), (t_disc, discovery), (t_backup, backup_sync)):
                if timer and timer.due():
                    try:
                        action()
                    except Exception:
                        pass
        except Exception:
            time.sleep(2)
        time.sleep(rnd.expovariate(1 / {"cam": 1.0, "dash": 3, "gw": 2.5}.get(ROLE, 2)))


if __name__ == "__main__":
    main()
