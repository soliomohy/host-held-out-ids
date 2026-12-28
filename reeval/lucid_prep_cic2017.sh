#!/usr/bin/env bash
# CIC-IDS2017 Friday for LUCID (A9): find the time zone, cut to 3.30-5.00 PM local, count, parse. On reeval-4.
#   bash lucid_prep_cic2017.sh inspect <Friday pcap>          # read-only: capture range + attacker packets in UTC
#   bash lucid_prep_cic2017.sh cut <Friday pcap> <UTC offset>  # e.g. -3; only after the offset is recorded (A9)
#   bash lucid_prep_cic2017.sh parse                           # single or split parse, by A9's 2-day rule
# The code labels DDoS as traffic between 172.16.0.1 and 192.168.10.50 (IDS2017_DDOS_FLOWS).
# Output: ~/lucid_data/cic2017_parse/100t-100n-DOS2017-preprocess.data (the queue's default CIC path)
set -euo pipefail
W=~/lucid_data/cic2017_parse; R=~/reeval; L=$R/lucid-ddos; PY=~/miniconda3/envs/lucid/bin/python
ATK=172.16.0.1; VIC=192.168.10.50; RATE=580          # packets/s of the code's parser per file (smoke test, A9 note)
export TZ=UTC LC_ALL=C
case "${1:-}" in
inspect)
  P=$2
  echo "== capture"; capinfos -M -c -a -e -u "$P" | sed 1d
  echo "== packets $ATK -> $VIC (UTC)"
  if command -v tcpdump >/dev/null; then
    tcpdump -n -tt -r "$P" "src host $ATK and dst host $VIC" 2>/dev/null | awk '{print $1}' > /tmp/atk_times.txt
  else
    tshark -r "$P" -Y "ip.src==$ATK && ip.dst==$VIC" -T fields -e frame.time_epoch 2>/dev/null > /tmp/atk_times.txt
  fi
  $PY - /tmp/atk_times.txt <<'PYEOF'
import collections, sys, datetime as dt
t = [float(x) for x in open(sys.argv[1]) if x.strip()]
f = lambda x, p: dt.datetime.fromtimestamp(x, dt.timezone.utc).strftime(p)
print(f"packets: {len(t)}")
if t:
    print(f"first {f(min(t), '%F %T')} UTC, last {f(max(t), '%F %T')} UTC")
    for h, c in sorted(collections.Counter(f(x, '%F %H:00') for x in t).items()):
        print(f"  {h} UTC: {c}")
    m = sorted(k for k, c in collections.Counter(f(x, '%H:%M') for x in t).items() if c > 1000)
    print(f"minutes with > 1,000 attacker packets (UTC): {m[0]} to {m[-1]} ({len(m)} minutes)" if m else "no minute > 1,000")
PYEOF
  ;;
cut)
  P=$2; OFF=$3                                       # local = UTC + OFF  ->  UTC = local - OFF
  T0=$(capinfos -a -S -T -r "$P" | awk -F'\t' '{print int($2)}')       # first packet, epoch seconds
  read D A B < <($PY -c "
import datetime as dt, sys
off = int(sys.argv[2]); t0 = dt.datetime.fromtimestamp(int(sys.argv[1]), dt.timezone.utc).replace(tzinfo=None) + dt.timedelta(hours=off)
d = t0.date()                                      # the capture's local date
a = dt.datetime.combine(d, dt.time(15, 30)) - dt.timedelta(hours=off)
b = dt.datetime.combine(d, dt.time(17, 0)) - dt.timedelta(hours=off)
print(d, a.strftime('%Y-%m-%dT%H:%M:%S'), b.strftime('%Y-%m-%dT%H:%M:%S'))" "$T0" "$OFF")
  A=${A/T/ }; B=${B/T/ }
  echo "cut: $D 15:30-17:00 local (UTC$OFF) = $A to $B UTC"
  mkdir -p $W; [ -e $W/cic2017_cut.pcap ] && { echo "$W/cic2017_cut.pcap exists; remove it to cut again"; exit 1; }
  editcap -F pcap -A "$A" -B "$B" "$P" $W/cic2017_cut.pcap
  capinfos -M -c -a -e -u $W/cic2017_cut.pcap | sed 1d
  n=$(tcpdump -n -r $W/cic2017_cut.pcap "src host $ATK and dst host $VIC" 2>/dev/null | wc -l || echo "?")
  echo "attacker packets kept in the cut: $n"
  sha256sum $W/cic2017_cut.pcap | tee $W/SHA256SUMS
  ;;
parse)
  C=$W/cic2017_cut.pcap; [ -s $C ] || { echo "no $C; run cut first"; exit 1; }
  n=$(capinfos -c -M $C | awk -F': *' '/Number of packets/{print $2}')
  hours=$(( n / RATE / 3600 ))
  echo "$n packets: about $hours h for one parse at $RATE packets/s"
  if [ "$hours" -gt 48 ]; then                       # A9: split only if one parse would take more than ~2 days
    echo "split parse (A9 rule)"
    mkdir -p ~/lucid_data/cic2017_src && mv $C ~/lucid_data/cic2017_src/
    bash $R/lucid_parse_split.sh ~/lucid_data/cic2017_src $W DOS2017
  else
    echo "$(date -u +%T) single parse"
    ( cd $L && $PY lucid_dataset_parser.py --dataset_type DOS2017 --dataset_folder $W/ --packets_per_flow 100 \
        --dataset_id DOS2017 --traffic_type all --time_window 100 ) > $W/parse.log 2>&1
    grep "flows (tot,ben,ddos)" $W/parse.log | sed 's/| options.*//'
  fi
  ls -l $W/100t-100n-DOS2017-preprocess.data && echo "$(date -u +%T) PARSE DONE"
  ;;
*) sed -n 2,7p "$0"; exit 1;;
esac
