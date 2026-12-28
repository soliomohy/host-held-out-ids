"""Reading a labelled CSV as raw strings (formatting differences stay visible) and building a numeric feature matrix."""
from __future__ import annotations
import re
import numpy as np
import pandas as pd

MISSING = {"", "nan", "none", "null", "na", "n/a", "-", "?", "inf", "-inf"}
ID_PAT = re.compile(r"(^|[._ ])(ip|addr|address|port|srcport|dstport|time|timestamp|seq|id|mac|host)([._ ]|$)"
                    r"|ipv4|l4_(src|dst)|frame\.time"
                    r"|^(src|dst|s|d)_?(ip|addr)$|^(sa|da)ddr$|^[sd]s?port$|^[sl]time$|seq(uence)?_?id$|^pk_?seq|^id$", re.I)
LABEL_LIKE = {"attack", "attack_type", "attack_label", "attack_cat", "dataset", "label_text"}


def _count_lines(path: str) -> int:
    n = 0
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 22), b""):
            n += chunk.count(b"\n")
    return n


def read_names(path: str) -> list[str]:
    """Column names from a features file: a CSV with a 'Name' column (e.g. UNSW-NB15's NUSW-NB15_features.csv) or one name per line."""
    t = pd.read_csv(path, dtype=str, keep_default_na=False, encoding="latin-1")
    col = next((c for c in t.columns if c.strip().lower() == "name"), t.columns[0])
    return [x.strip() for x in t[col] if x.strip()]


def read_raw(path, sep: str = ",", max_rows: int = 0, seed: int = 0, names: list[str] | None = None) -> pd.DataFrame:
    """Read every column as a string. `path` may be one file or a list (concatenated in the order given; files with a header
    row each, or none at all when `names` is given). If max_rows>0 and the data is longer, keep a uniform random subset of rows
    (original order preserved, so the file-order check stays valid)."""
    paths = [path] if isinstance(path, (str, bytes)) or hasattr(path, "__fspath__") else list(path)
    counts = [_count_lines(p) for p in paths]
    total = sum(counts)
    frac = max_rows / total if (max_rows and max_rows > 0 and total > max_rows * 1.05) else 1.0
    rng = np.random.default_rng(seed)
    parts = []
    for p, n in zip(paths, counts):
        skip = None
        if frac < 1.0:
            keep = rng.random(n + 1) <= frac
            skip = (lambda i, keep=keep, n=n: (i > 0 or names is not None) and not keep[min(i, n)])
        kw = dict(dtype=str, keep_default_na=False, sep=sep, skiprows=skip, encoding="utf-8-sig", encoding_errors="replace")
        if names is not None:
            kw.update(header=None, names=names)
        parts.append(pd.read_csv(p, **kw))
    d = pd.concat(parts, ignore_index=True) if len(parts) > 1 else parts[0]
    d.columns = [str(c).strip() for c in d.columns]
    return d


def label_vector(d: pd.DataFrame, label: str, positive: str | None = None) -> np.ndarray:
    """Binary label (1 = attack). Numeric labels: nonzero = attack. Text labels: everything except `positive`-complement.
    If `positive` is given it names the *benign* value for text labels (default: benign/normal/0/false)."""
    s = d[label].str.strip()
    num = pd.to_numeric(s, errors="coerce")
    if num.notna().mean() > 0.99:
        return (num.fillna(0).to_numpy() != 0).astype(int)
    benign = {positive.lower()} if positive else {"benign", "normal", "0", "false", "legitimate", "background"}
    return (~s.str.lower().isin(benign)).astype(int).to_numpy()


def feature_columns(d: pd.DataFrame, drop: set[str]) -> list[str]:
    return [c for c in d.columns if c not in drop and c.lower() not in LABEL_LIKE]


def numeric_matrix(d: pd.DataFrame, cols: list[str], min_share: float = 0.95):
    """Numeric parse of the columns that are mostly numbers; returns (X float32, kept column names, dropped names)."""
    kept, dropped, arrs = [], [], []
    for c in cols:
        num = pd.to_numeric(d[c].str.strip(), errors="coerce")
        if num.notna().mean() >= min_share and num.nunique() > 1:
            a = num.fillna(0).to_numpy(dtype=float)
            arrs.append(np.clip(np.nan_to_num(a, posinf=1e18, neginf=-1e18), -1e18, 1e18))
            kept.append(c)
        else:
            dropped.append(c)
    X = np.column_stack(arrs).astype(np.float32) if arrs else np.zeros((len(d), 0), dtype=np.float32)
    return X, kept, dropped
