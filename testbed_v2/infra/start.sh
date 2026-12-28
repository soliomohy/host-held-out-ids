chronyd -d -f /etc/chrony/chrony.conf &
exec dnsmasq -k -C /etc/dnsmasq.conf
