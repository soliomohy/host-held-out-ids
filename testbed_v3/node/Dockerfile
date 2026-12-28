FROM python:3.12-slim
# v3: standard attack tools (all used only inside the isolated lab networks) + iptables for the marker-port SNAT
RUN apt-get update && apt-get install -y --no-install-recommends \
      hping3 nmap iproute2 iputils-ping procps openssh-server openssh-client iptables util-linux \
      hydra dirb slowhttptest mosquitto-clients iodine dnsutils curl && \
    rm -rf /var/lib/apt/lists/* && \
    pip install --no-cache-dir paho-mqtt==2.1.0 requests==2.32.3 paramiko==3.5.0 && \
    groupadd -g 1500 atk && \
    mkdir -p /run/sshd /root/.ssh && \
    ssh-keygen -q -t ed25519 -N "" -f /root/.ssh/id_ed25519 && \
    cp /root/.ssh/id_ed25519.pub /root/.ssh/authorized_keys && \
    printf "Host *\n  StrictHostKeyChecking no\n  UserKnownHostsFile /dev/null\n  LogLevel ERROR\n" > /root/.ssh/config
# lab-only key shared by every device (built once for the image); never leaves the isolated network
WORKDIR /app
COPY sensor.py attack.py entrypoint.sh wordlists/ /app/
CMD ["sh", "/app/entrypoint.sh"]
