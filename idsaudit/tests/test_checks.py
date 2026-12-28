"""Synthetic datasets with known planted defects; each check must fire on its defect and stay quiet on a clean file.
Run: python -m unittest discover -s tests -v   (from the idsaudit/ folder, with PYTHONPATH=src)"""
import tempfile, unittest, os
import numpy as np
import pandas as pd

from idsaudit import run_audit, Config


def make(n=6000, seed=0, **plant):
    rng = np.random.default_rng(seed)
    y = (rng.random(n) < 0.3).astype(int)
    d = pd.DataFrame({f"f{i}": rng.normal(size=n) + y * (0.8 if i < 3 else 0.0) for i in range(8)})   # weak real signal
    d["host"] = rng.integers(0, 60, n).astype(str)
    if plant.get("ident"):
        d["IPV4_SRC_ADDR"] = np.where(y == 1, "10.0.0.%d" % 1, "10.0.0.%d" % 2)
    if plant.get("spell"):
        d["flags"] = np.where(y == 1, "0", "0.0")
    if plant.get("sorted"):
        o = np.argsort(y, kind="stable"); d = d.iloc[o].reset_index(drop=True); y = y[o]
    if plant.get("hostleak"):
        # every host has its own signature, so random splits memorise hosts but unseen hosts look like noise
        h = d["host"].astype(int).to_numpy()
        sig = np.random.default_rng(5).normal(size=(60, 8)) * 3
        for i in range(8):
            d[f"f{i}"] = d[f"f{i}"] * 0.05 + sig[h, i] + (y * 0)  # no class signal in features beyond host
        hy = (np.random.default_rng(7).random(60) < 0.5).astype(int)
        y = np.where(np.random.default_rng(9).random(n) < 0.95, hy[h], 1 - hy[h])
    if plant.get("time") or plant.get("drift") or plant.get("datestr"):
        ts = np.arange(len(d)) * 60.0 + 1.7e9
        d["ts"] = pd.to_datetime(ts, unit="s").astype(str) if plant.get("datestr") else ts
    if plant.get("drift"):
        # the meaning of f0..f2 flips every tenth of the file; a covariate ("regime") reveals the period, so a random split can
        # learn every regime but a chronological split always meets a regime it has not seen
        p = np.arange(len(d)) / len(d)
        block = np.minimum((p * 10).astype(int), 9)
        flip = (block % 2) == 1
        for i in range(3):
            d[f"f{i}"] = rng.normal(size=len(d)) + np.where(flip, -1, 1) * y * 2.0
        d["regime"] = block + rng.normal(scale=0.01, size=len(d))
    d["Label"] = y
    return d


def audit(d, time_col=None, **kw):
    with tempfile.TemporaryDirectory() as t:
        p = os.path.join(t, "x.csv"); d.to_csv(p, index=False)
        cfg = Config(seeds=2, model_rows=6000, trees=40)
        return run_audit(p, "Label", skip=kw.pop("skip", ()), cfg=cfg, time_col=time_col, **kw)


def status(rep, cid):
    return next(r["status"] for r in rep["results"] if r["id"] == cid)


class T(unittest.TestCase):
    def test_clean(self):
        r = audit(make(), group_col="host")
        for c in ("C1", "C2", "C3"):
            self.assertEqual(status(r, c), "PASS", c)

    def test_identifier(self):
        self.assertEqual(status(audit(make(ident=True), skip=("C4", "C5")), "C1"), "FAIL")

    def test_spelling(self):
        r = audit(make(spell=True), skip=("C4", "C5"))
        self.assertEqual(status(r, "C2"), "FAIL")
        row = next(r_ for r_ in next(x for x in r["results"] if x["id"] == "C2")["evidence"] if r_["column"] == "flags")
        self.assertGreater(row["bacc_raw"], 0.99); self.assertLess(row["bacc_canon"], 0.55)

    def test_sorted(self):
        self.assertEqual(status(audit(make(sorted=True), skip=("C4", "C5")), "C3"), "FAIL")

    def test_group_gap(self):
        r = audit(make(hostleak=True), group_col="host", skip=("C5",))
        self.assertIn(status(r, "C4"), ("WARN", "FAIL"))

    def test_group_skipped_without_column(self):
        self.assertEqual(status(audit(make(), skip=("C5",)), "C4"), "SKIP")

    def test_group_skipped_few_groups(self):
        d = make(); d["host"] = (np.arange(len(d)) % 5).astype(str)
        self.assertEqual(status(audit(d, group_col="host", skip=("C5",)), "C4"), "SKIP")

    def test_time_gap_detected(self):
        r = audit(make(drift=True), time_col="ts", skip=("C5",))
        self.assertIn(status(r, "C4"), ("WARN", "FAIL"))
        self.assertIn("[time]", next(x for x in r["results"] if x["id"] == "C4")["summary"])

    def test_time_stationary_passes(self):
        r = audit(make(time=True), time_col="ts", skip=("C5",))
        self.assertEqual(status(r, "C4"), "PASS")

    def test_time_date_strings_parse(self):
        r = audit(make(time=True, datestr=True), time_col="ts", skip=("C5",))
        self.assertEqual(status(r, "C4"), "PASS")

    def test_time_unusable_skipped(self):
        d = make(); d["ts"] = ["abc%d" % (i % 7) for i in range(len(d))]
        self.assertEqual(status(audit(d, time_col="ts", skip=("C5",)), "C4"), "SKIP")

    def test_time_constant_skipped(self):
        d = make(); d["ts"] = 5.0
        self.assertEqual(status(audit(d, time_col="ts", skip=("C5",)), "C4"), "SKIP")

    def test_time_and_group_columns_excluded_from_model_features(self):
        from idsaudit import checks as C
        from idsaudit.io import feature_columns, label_vector
        d = make(time=True).astype(str); y = label_vector(d, "Label")
        cfg = Config(); fc = feature_columns(d, {"Label"})
        ctx = dict(cfg=cfg, d=d, y=y, feature_cols=fc, group_col="host", time_col="ts")
        ctx["table"] = C.single_column_table(d, y, fc, cfg)
        _, kept, excluded = C._model_matrix(ctx)
        self.assertNotIn("ts", kept); self.assertNotIn("host", kept)
        self.assertIn("f0", kept)

    def test_headerless_multifile_with_names(self):
        d = make(); names = list(d.columns)
        with tempfile.TemporaryDirectory() as t:
            h = len(d) // 2
            p1, p2, pn = (os.path.join(t, x) for x in ("a.csv", "b.csv", "names.csv"))
            d.iloc[:h].to_csv(p1, index=False, header=False); d.iloc[h:].to_csv(p2, index=False, header=False)
            pd.DataFrame({"No.": range(len(names)), "Name": names}).to_csv(pn, index=False)
            from idsaudit.io import read_names
            r = run_audit([p1, p2], "Label", names=read_names(pn), skip=("C4", "C5"), cfg=Config())
            self.assertEqual(r["rows"], len(d)); self.assertEqual(status(r, "C1"), "PASS")

    def test_identifier_names_recognised(self):
        from idsaudit.io import ID_PAT
        for n in ["srcip", "dstip", "saddr", "daddr", "src_ip", "sport", "dsport", "Stime", "ltime", "pkSeqID", "IPV4_SRC_ADDR", "id"]:
            self.assertTrue(ID_PAT.search(n), n)
        for n in ["sbytes", "sttl", "ct_srv_src", "dur", "proto", "state", "tcprtt"]:
            self.assertFalse(ID_PAT.search(n), n)

    def test_tiny_minority_block_flagged_as_sorted(self):
        d = make(); y = np.zeros(len(d), int); y[3000:3040] = 1; d["Label"] = y      # 40 attack rows in one block
        r = audit(d, skip=("C4", "C5"))
        self.assertEqual(status(r, "C3"), "FAIL"); self.assertTrue(r["notes"])

    def test_protocol_skipped_when_minority_tiny(self):
        d = make(); y = np.zeros(len(d), int); y[::600] = 1; d["Label"] = y      # 10 positives
        self.assertEqual(status(audit(d, skip=("C4",)), "C5"), "SKIP")

    def test_protocol_reports_interval_and_per_seed(self):
        with tempfile.TemporaryDirectory() as td:
            pth = os.path.join(td, "x.csv"); make().to_csv(pth, index=False)
            r = run_audit(pth, "Label", skip=("C1", "C2", "C3", "C4"), cfg=Config(seeds=4, model_rows=6000, trees=30))
        c5 = r["results"][0]
        self.assertEqual(len(c5["per_seed"]), 4)
        self.assertTrue(any("95% half-width" in e["measure"] and e["value"] is not None for e in c5["evidence"]))

    def test_matched_random_control_caps_and_matches(self):
        from idsaudit import checks as C
        d = make(n=4000); y = d["Label"].to_numpy(); X = d[[f"f{i}" for i in range(8)]].to_numpy(np.float32)
        cfg = Config(trees=20)
        mcc, capped = C._matched_random_mcc(X, y, {0: 500, 1: 200}, {0: 200, 1: 100}, 0, cfg)
        self.assertFalse(capped); self.assertFalse(np.isnan(mcc))
        _, capped = C._matched_random_mcc(X, y, {0: 10**6, 1: 200}, {0: 200, 1: 100}, 0, cfg)
        self.assertTrue(capped)                                  # asked for more training rows than the pool holds

    def test_protocol_runs(self):
        r = audit(make(), skip=("C4",))
        self.assertIn(status(r, "C5"), ("PASS", "WARN", "FAIL"))


if __name__ == "__main__":
    unittest.main()
