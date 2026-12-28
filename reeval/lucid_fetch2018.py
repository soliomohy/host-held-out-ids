"""Fetch only the victim's pcap members from the public CSE-CIC-IDS2018 Wednesday-21-02-2018 pcap.zip (A9).

The zip is 53.5 GB. Python's zipfile reads it through HTTP Range requests, so only the central directory and the
two members are transferred (about 2.3 GB compressed, 20.4 GB unpacked). Standard library only.

Usage (on the lab VM, in an empty folder):
  python3 lucid_fetch2018.py --out /data/lucid/cse2018            # fetch both members, then write SHA256SUMS
  python3 lucid_fetch2018.py --list                               # list the members only
  python3 lucid_fetch2018.py --out DIR --test                     # read 50 MB of part 2 and check the pcap header
"""
import argparse
import hashlib
import io
import os
import sys
import time
import urllib.request
import zipfile

URL = ("https://cse-cic-ids2018.s3.ca-central-1.amazonaws.com/Original%20Network%20Traffic%20and%20Log%20data/"
       "Wednesday-21-02-2018/pcap.zip")
MEMBERS = ["pcap/UCAP172.31.69.28 part 1", "pcap/UCAP172.31.69.28 part 2"]
PCAP_MAGIC = {b"\xd4\xc3\xb2\xa1", b"\xa1\xb2\xc3\xd4", b"\x4d\x3c\xb2\xa1", b"\xa1\xb2\x3c\x4d", b"\x0a\x0d\x0d\x0a"}


class HttpRangeFile(io.RawIOBase):
    """Seekable read-only file over HTTP Range requests, with retries."""

    def __init__(self, url):
        self.url, self.pos = url, 0
        req = urllib.request.Request(url, method="HEAD")
        with urllib.request.urlopen(req, timeout=60) as r:
            self.size = int(r.headers["Content-Length"])

    def readable(self):
        return True

    def seekable(self):
        return True

    def tell(self):
        return self.pos

    def seek(self, off, whence=0):
        self.pos = {0: off, 1: self.pos + off, 2: self.size + off}[whence]
        return self.pos

    def readinto(self, b):
        if self.pos >= self.size:
            return 0
        end = min(self.pos + len(b), self.size) - 1
        for attempt in range(8):
            try:
                req = urllib.request.Request(self.url, headers={"Range": f"bytes={self.pos}-{end}"})
                with urllib.request.urlopen(req, timeout=120) as r:
                    data = r.read()
                break
            except Exception as e:                          # network hiccup: back off and retry
                if attempt == 7:
                    raise
                print(f"  retry {attempt + 1} at byte {self.pos}: {e}", file=sys.stderr)
                time.sleep(5 * (attempt + 1))
        n = len(data)
        b[:n] = data
        self.pos += n
        return n


def open_zip():
    raw = HttpRangeFile(URL)
    return zipfile.ZipFile(io.BufferedReader(raw, buffer_size=16 * 1024 * 1024)), raw.size


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--out", default=".")
    ap.add_argument("--list", action="store_true")
    ap.add_argument("--test", action="store_true")
    a = ap.parse_args()
    z, size = open_zip()
    info = {i.filename: i for i in z.infolist()}
    print(f"zip size {size / 1e9:.2f} GB, {len(info)} members")
    for m in MEMBERS:
        i = info[m]
        print(f"  {m}: {i.compress_size / 1e9:.2f} GB zipped, {i.file_size / 1e9:.2f} GB unpacked, crc {i.CRC:08x}")
    if a.list:
        return
    if a.test:
        with z.open(MEMBERS[1]) as f:
            head = f.read(50 * 1024 * 1024)
        ok = head[:4] in PCAP_MAGIC
        print(f"test: read {len(head)} bytes of {MEMBERS[1]}; pcap magic {head[:4].hex()} -> {'OK' if ok else 'NOT A PCAP'}")
        sys.exit(0 if ok else 1)
    os.makedirs(a.out, exist_ok=True)
    sums = []
    for m in MEMBERS:
        dst = os.path.join(a.out, m.split("/")[-1].replace(" ", "_") + ".pcap")
        if os.path.exists(dst) and os.path.getsize(dst) == info[m].file_size:
            print(f"skip {dst} (complete)")
        else:
            t0, done, h = time.time(), 0, hashlib.sha256()
            with z.open(m) as src, open(dst + ".part", "wb") as out:   # zipfile checks the CRC at the end
                while True:
                    chunk = src.read(16 * 1024 * 1024)
                    if not chunk:
                        break
                    out.write(chunk)
                    done += len(chunk)
                    if done % (1024 ** 3) < len(chunk):
                        print(f"  {m}: {done / 1e9:.1f} / {info[m].file_size / 1e9:.1f} GB, "
                              f"{done / 1e6 / (time.time() - t0):.0f} MB/s", flush=True)
            os.replace(dst + ".part", dst)
        h = hashlib.sha256()
        with open(dst, "rb") as f:
            for chunk in iter(lambda: f.read(16 * 1024 * 1024), b""):
                h.update(chunk)
        sums.append(f"{h.hexdigest()}  {os.path.basename(dst)}")
        print(sums[-1], flush=True)
    with open(os.path.join(a.out, "SHA256SUMS"), "w") as f:
        f.write("\n".join(sums) + "\n")
    print("done; CRC checked by zipfile, SHA-256 in SHA256SUMS")


if __name__ == "__main__":
    main()
