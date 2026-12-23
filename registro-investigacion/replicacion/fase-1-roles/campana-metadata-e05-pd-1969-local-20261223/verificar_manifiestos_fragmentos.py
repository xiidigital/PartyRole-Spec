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
    counts = collections.Counter(r["decision_semantica"] for r in rows)
    return {
        "fragment": stem,
        **expected,
        "E1": counts["E1"],
        "P": counts["P"],
        "summary_assignable": sum(
            r.get("resumen_asignable_a_edicion", "") in {"si", "yes"} for r in rows
        ),
    }


def validate_readme_table(readme: str, fragments: list[dict[str, object]]) -> None:
    expected = {str(item["fragment"]).replace("-", "–"): item for item in fragments}
    actual: dict[str, tuple[int, int, int, int]] = {}
    total: tuple[int, int, int, int] | None = None
    for line in readme.splitlines():
        if not line.startswith("|"):
            continue
        cells = [cell.strip() for cell in line.strip().strip("|").split("|")]
        if len(cells) != 5:
            continue
        label = cells[0].replace("**", "")
        if label not in expected and label != "Total semántico":
            continue
        try:
            values = tuple(int(cell.replace("**", "").replace(".", "")) for cell in cells[1:])
        except ValueError:
            continue
        if label == "Total semántico":
            total = values
        else:
            if label in actual:
                raise AssertionError(f"README has duplicate lote row {label}")
            actual[label] = values
    if set(actual) != set(expected):
        raise AssertionError("README lote table does not contain exactly the four semantic fragments")
    for label, item in expected.items():
        wanted = (int(item["rows"]), int(item["E1"]), int(item["P"]), int(item["summary_assignable"]))
        if actual[label] != wanted:
            raise AssertionError(f"README {label} saldo {actual[label]} != artifact saldo {wanted}")
    wanted_total = tuple(sum(int(item[key]) for item in fragments) for key in ("rows", "E1", "P", "summary_assignable"))
    if total != wanted_total:
        raise AssertionError(f"README semantic total {total} != artifact total {wanted_total}")


def main() -> None:
    results = [validate(stem) for stem in FRAGMENTS]
    readme = (PKG / "README.md").read_text(encoding="utf-8")
    validate_readme_table(readme, results)
    broken = readme.replace("| L01–L05 | 500 | 48 | 452 | 248 |", "| L01–L05 | 500 | 49 | 451 | 248 |", 1)
    if broken == readme:
        raise AssertionError("README negative fixture anchor missing")
    try:
        validate_readme_table(broken, results)
    except AssertionError:
        negative = "README_row_mutation_rejected"
    else:
        raise AssertionError("README incorrect row was accepted")
    print(json.dumps({"ok": True, "fragments": results, "readme_table": "matches_csv_and_manifests", "negative_control": negative}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
