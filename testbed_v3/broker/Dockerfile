FROM eclipse-mosquitto:2.0.18
# Strong credential for real devices; the brute-force scenario tries a short
# wordlist against a different (non-existent) account.
RUN mosquitto_passwd -b -c /mosquitto/config/passwd sensor 'T3stbed-Only-Passw0rd!'
COPY mosquitto.conf /mosquitto/config/mosquitto.conf
