# Gateways also run an SSH server (key-only) that admin/dashboard devices log into.
if [ "$NODE_ROLE" = "gw" ]; then
  /usr/sbin/sshd -o PasswordAuthentication=no -o PermitRootLogin=prohibit-password
fi
exec python /app/sensor.py
