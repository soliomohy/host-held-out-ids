"""Render an audit result as Markdown and JSON."""
from __future__ import annotations
import json
from pathlib import Path

ICON = {"PASS": "PASS", "WARN": "WARN", "FAIL": "FAIL", "SKIP": "SKIP"}


def to_markdown(rep: dict) -> str:
    L = [f"# idsaudit report", "",
         f"- file: `{rep['file']}`  ({rep['rows']:,} rows, {rep['columns']} candidate columns, attack share {rep['attack_share']})",
         f"- label column: `{rep['label']}`; group column: `{rep['group_col']}`; time column: `{rep.get('time_col')}`; seed {rep['seed']}; {rep['seconds']} s",
         f"- **overall: {rep['overall']}**", *[f"- NOTE: {n}" for n in rep.get("notes", [])], "", "| check | status | finding |", "|---|---|---|"]
    for r in rep["results"]:
        L.append(f"| {r['id']} {r['title']} | {ICON[r['status']]} | {r['summary']} |")
    for r in rep["results"]:
        L += ["", f"## {r['id']} {r['title']} ({r['status']})", "", r["summary"], ""]
        if r["evidence"]:
            keys = list(r["evidence"][0].keys())
            L.append("| " + " | ".join(keys) + " |"); L.append("|" + "---|" * len(keys))
            for row in r["evidence"]:
                L.append("| " + " | ".join("" if row[k] is None else str(row[k]) for k in keys) + " |")
            L.append("")
        if r["advice"]:
            L += [f"**Action:** {r['advice']}", ""]
    L += ["---", rep["note"], ""]
    return "\n".join(L)


def write(rep: dict, outdir: str | Path) -> Path:
    out = Path(outdir); out.mkdir(parents=True, exist_ok=True)
    (out / "report.json").write_text(json.dumps(rep, indent=1, default=str))
    (out / "report.md").write_text(to_markdown(rep))
    return out
