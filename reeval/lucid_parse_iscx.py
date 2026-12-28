"""ISCX2012-Tue15 labels for LUCID's parser (amendment A9b, dataset D3). The released code has no ISCX2012 labels.

Two steps:
  labels  read the ISCX2012 labelled-flow XML file(s) for Tuesday; keep flows with Tag = Attack; write their exact
          (source, destination) address pairs and counts to a JSON file (the consistency check against Table III:
          37,378 DDoS flows of 571,698 is printed, not tuned)
  parse   run the code's step-1 parser unchanged, with dataset type 'DOS2012' resolved to those pairs (both
          directions): parse_labels is replaced at run time for DOS2012 only; every other type uses the original
Usage (on the VM, from the lucid-ddos folder):
  python lucid_parse_iscx.py labels --xml /data/lucid/iscx2012/TestbedTueJun15-*.xml --out iscx2012_pairs.json
  python lucid_parse_iscx.py parse --pairs iscx2012_pairs.json -- --dataset_type DOS2012 \
      --dataset_folder /data/lucid/iscx2012/pcap/ --packets_per_flow 100 --dataset_id DOS2012 --traffic_type all \
      --time_window 100
"""
import argparse
import collections
import glob
import json
import sys
import xml.etree.ElementTree as ET

TABLE3 = {"flows": 571698, "benign": 534320, "ddos": 37378}


def field(el, *names):
    for n in names:
        x = el.find(n)
        if x is not None and x.text is not None:
            return x.text.strip()
    return None


def cmd_labels(a):
    files = sorted(f for p in a.xml for f in glob.glob(p))
    if not files:
        raise SystemExit("no XML file matched")
    tags, pairs, n = collections.Counter(), collections.Counter(), 0
    for f in files:
        for _, el in ET.iterparse(f, events=("end",)):
            tag = field(el, "Tag")
            if tag is None:                                  # not a flow element
                continue
            n += 1
            tags[tag] += 1
            if tag.lower() == "attack":
                src = field(el, "source", "Source")
                dst = field(el, "destination", "Destination")
                pairs[(src, dst)] += 1
            el.clear()
    if any(s is None or d is None for s, d in pairs):     # field names assumed from the ISCX XML; stop if absent
        raise SystemExit("attack flows without source/destination fields: check the XML element names")
    out = {"files": files, "flows": n, "tags": dict(tags), "n_attack_flows": int(sum(pairs.values())),
           "n_pairs": len(pairs), "n_sources": len({s for s, _ in pairs}), "n_destinations": len({d for _, d in pairs}),
           "pairs": [[s, d, c] for (s, d), c in sorted(pairs.items())], "table3": TABLE3}
    json.dump(out, open(a.out, "w"), indent=1)
    print(f"{len(files)} file(s), {n} flows, tags {dict(tags)}")
    print(f"attack flows {out['n_attack_flows']} (Table III DDoS {TABLE3['ddos']}); all flows {n} "
          f"(Table III {TABLE3['flows']}); {out['n_pairs']} pairs, {out['n_sources']} sources, "
          f"{out['n_destinations']} destinations -> {a.out}")


def cmd_parse(a, rest):
    pairs = json.load(open(a.pairs))["pairs"]
    labels = {}
    for s, d, _ in pairs:
        labels.setdefault((s, d), 1)
        labels.setdefault((d, s), 1)
    sys.path.insert(0, ".")
    import lucid_dataset_parser as P
    original = P.parse_labels

    def parse_labels(dataset_type=None, attackers=None, victims=None, label=1):
        if dataset_type == "DOS2012":
            return {k: label for k in labels}
        return original(dataset_type, attackers, victims, label)
    P.parse_labels = parse_labels                        # module global used by P.main; forked workers inherit it
    print(f"DOS2012: {len(labels)} directed address pairs labelled DDoS", flush=True)
    sys.argv = ["lucid_dataset_parser.py"] + rest       # the code's main reads sys.argv itself
    P.main(sys.argv)


def main():
    argv = sys.argv[1:]
    rest = []
    if "--" in argv:
        i = argv.index("--")
        argv, rest = argv[:i], argv[i + 1:]
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    l = sub.add_parser("labels")
    l.add_argument("--xml", nargs="+", required=True)
    l.add_argument("--out", required=True)
    p = sub.add_parser("parse")
    p.add_argument("--pairs", required=True)
    a = ap.parse_args(argv)
    cmd_labels(a) if a.cmd == "labels" else cmd_parse(a, rest)


if __name__ == "__main__":
    main()
