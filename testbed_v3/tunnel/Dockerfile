FROM debian:bookworm-slim
RUN apt-get update && apt-get install -y --no-install-recommends iodine iproute2 && rm -rf /var/lib/apt/lists/*
# iodined serves t.farm.lab for the dns_tunnel attack family (lab-only password; the tunnel network 10.53.0.0/27 is
# internal to the testbed and has no route out)
CMD ["sh", "-c", "sh -c \"$ROUTE\"; exec iodined -f -c -P Lab-Only-Tunnel 10.53.0.1/27 t.farm.lab"]
