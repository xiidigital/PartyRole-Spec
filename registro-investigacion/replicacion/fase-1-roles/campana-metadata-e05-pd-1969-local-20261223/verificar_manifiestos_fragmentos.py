#!/usr/bin/env python3
"""Verify semantic fragment manifests against their current CSV bytes."""

from __future__ import annotations

import collections
import csv
import hashlib
import json
from pathlib import Path


PKG = Path(__file__).resolve().parent
FRAGMENTS = ("L01-L05", "L06-L10", "L11-L14", "L15-L18")


def validate(stem: str) -> dict[str, object]:
    csv_path = PKG / f"adjudicacion-semantica-{stem}.csv"
    manifest_path = PKG / f"adjudicacion-semantica-{stem}-manifest.json"
    rows = list(csv.DictReader(csv_path.open(encoding="utf-8-sig", newline="")))
    manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
    decisions = dict(sorted(collections.Counter(r["decision_semantica"] for r in rows).items()))
    categories = dict(sorted(collections.Counter(
        r.get("reason_category") or r.get("categoria_motivo") or "" for r in rows
    ).items()))
    digest = hashlib.sha256(csv_path.read_bytes()).hexdigest()
    expected = {
        "rows": len(rows),
        "output_sha256": digest,
        "decision_semantica_counts": decisions,
        "categoria_counts": categories,
    }
    for key, value in expected.items():
        if manifest.get(key) != value:
            raise AssertionError(f"{stem}: manifest field {key} does not match CSV")
    if len({(r.get("cohorte"), r.get("identidad")) for r in rows}) != len(rows):
        raise AssertionError(f"{stem}: duplicate identity keys")
    if "e1_ids" in manifest:
        e1_ids = sorted(r["identidad"] for r in rows if r["decision_semantica"] == "E1")
        if manifest["e1_ids"] != e1_ids:
            raise AssertionError(f"{stem}: e1_ids does not match CSV")
    if "summary_assignable_decisions" in manifest:
        counts = collections.Counter(
            (r["decision_semantica"], r.get("resumen_asignable_a_edicion", "")) for r in rows
        )
        assignable = {d: counts[(d, "si")] + counts[(d, "yes")] for d in ("P", "E1")}
        title_only = {d: counts[(d, "no")] for d in ("P", "E1")}
        if manifest["summary_assignable_decisions"] != assignable:
            raise AssertionError(f"{stem}: summary_assignable_decisions does not match CSV")
        if manifest.get("title_only_decisions") != title_only:
            raise AssertionError(f"{stem}: title_only_decisions does not match CSV")
    return {"fragment": stem, **expected}


def main() -> None:
    results = [validate(stem) for stem in FRAGMENTS]
    print(json.dumps({"ok": True, "fragments": results}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
