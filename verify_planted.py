"""Compare the MD5 of every planted file with the recorded one. Usage: python verify_planted.py v2|nfstream|zeek"""
import csv, hashlib, pathlib, sys
c = sys.argv[1]; bad = n = 0
for r in csv.DictReader(open("expected/planted_md5.csv")):
    if r["capture"] != c: continue
    p = pathlib.Path(f"work/planted_{c}/{r['file']}"); h = hashlib.md5()
    if p.exists():
        with open(p, "rb") as f:
            for b in iter(lambda: f.read(1 << 20), b""): h.update(b)
    ok = p.exists() and h.hexdigest() == r["md5"]; n += 1; bad += not ok
    if not ok: print("DIFFERENT" if p.exists() else "MISSING", p)
print(f"{n - bad} of {n} files identical"); sys.exit(bool(bad) or n == 0)
