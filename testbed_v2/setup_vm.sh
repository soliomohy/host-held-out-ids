#!/usr/bin/env bash
# Run ONCE as root inside the new Debian/Ubuntu VM.
set -euo pipefail
export DEBIAN_FRONTEND=noninteractive
apt-get update
apt-get install -y --no-install-recommends ca-certificates curl tcpdump libpcap0.8 libgomp1 \
    python3 python3-venv python3-pip util-linux procps
if ! command -v docker >/dev/null; then curl -fsSL https://get.docker.com | sh; fi
docker compose version
python3 -m venv /opt/nf
/opt/nf/bin/pip install -q --upgrade pip
/opt/nf/bin/pip install -q nfstream pandas numpy scikit-learn xgboost lightgbm psutil
/opt/nf/bin/python -c "import nfstream, sklearn; print('python env OK')"
echo "setup done"
