FROM alpine:3.20
RUN apk add --no-cache dnsmasq chrony iproute2
COPY dnsmasq.conf /etc/dnsmasq.conf
COPY chrony.conf /etc/chrony/chrony.conf
COPY start.sh /start.sh
CMD ["sh", "/start.sh"]
