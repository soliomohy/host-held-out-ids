#!/usr/bin/env bash
# Run ONCE as root inside the new Debian/Ubuntu VM (testbed v3).
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y --no-install-recommends ca-certificates curl tcpdump libpcap0.8 libgomp1 wireshark-common \
    python3 python3-venv python3-pip util-linux procps
if ! command -v docker >/dev/null; then curl -fsSL https://get.docker.com | sh; fi
docker compose version
# v3: the router container forwards between the two internal Docker networks; bridged packets must not go through
# the host's iptables (Docker's isolation rules would drop routed lab traffic). Both networks stay internal: nothing
# is routed outside, and run_session.sh checks that before every session.
modprobe br_netfilter || true
cat > /etc/sysctl.d/90-ids-testbed3.conf <<'C'
net.bridge.bridge-nf-call-iptables = 0
net.bridge.bridge-nf-call-ip6tables = 0
C
sysctl --system >/dev/null
sysctl net.bridge.bridge-nf-call-iptables
modprobe tun || true; ls -l /dev/net/tun
python3 -m venv /opt/nf
/opt/nf/bin/pip install -q --upgrade pip
/opt/nf/bin/pip install -q nfstream pandas numpy scikit-learn xgboost lightgbm psutil
/opt/nf/bin/python -c "import nfstream, sklearn; print('python env OK')"
docker pull zeek/zeek:lts && docker run --rm --network none zeek/zeek:lts zeek --version
echo "setup done"
