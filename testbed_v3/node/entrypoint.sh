# v3: route to the other subnet through the router container
[ -n "${ROUTE:-}" ] && sh -c "$ROUTE" || true
# Attack marker (labelling): every packet of a process running with group 1500 (atk) gets a source port in the reserved
# range 20000-29999. attack.py starts all attack tools under that group; benign traffic is untouched.
MYIP=$(ip -4 -o addr show eth0 | awk '{print $4}' | cut -d/ -f1)
for P in tcp udp; do
  iptables -t nat -A POSTROUTING -p $P -m owner --gid-owner 1500 -j SNAT --to-source "$MYIP:20000-29999"
done
# Gateways also run an SSH server (key-only) that admin/dashboard devices log into.
if [ "$NODE_ROLE" = "gw" ]; then
  /usr/sbin/sshd -o PasswordAuthentication=no -o PermitRootLogin=prohibit-password
fi
exec python /app/sensor.py
