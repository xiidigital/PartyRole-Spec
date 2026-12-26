#!/usr/bin/env python3
"""Valida offline las respuestas conservadas de los 12 W exactos de #338."""
from __future__ import annotations

import csv
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
TARGETS = [
    "W4381888725", "W7215567094", "W2766479452", "W7239690225",
    "W7161129002", "W7213994258", "W127870036", "W2106046707",
    "W4235234849", "W4283727054", "W4399357471", "W4391660785",
]
LOST = "W4381888725"
CUTOFF = "2026-12-12"


def fail(message: str) -> None:
    raise ValueError(message)


def digest(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def main() -> None:
    with (ROOT / "ledger.csv").open(encoding="utf-8", newline="") as f:
        rows = list(csv.DictReader(f))
    if not rows or rows[0]["target_w"] != LOST or rows[0]["http_status"] != "unknown" or rows[0]["raw_file"]:
        fail("el intento no archivado debe quedar explícito y sin cuerpo inventado")
    if len([r for r in rows if r["target_w"] == LOST]) != 1:
        fail("el intento perdido no es único")
    if {r["target_w"] for r in rows} != set(TARGETS):
        fail("el ledger no corresponde exactamente a los 12 W permitidos")

    terminal: set[str] = set()
    works: set[str] = set()
    pairs = 0
    files: set[str] = {"ledger.csv"}
    per_target_pages: dict[str, list[dict[str, str]]] = {}
    for row in rows:
        target = row["target_w"]
        if not row["raw_file"]:
            continue
        rel = Path(row["raw_file"])
        if rel.is_absolute() or ".." in rel.parts:
            fail("ruta de respuesta fuera del paquete")
        raw_path = ROOT / rel
        if not raw_path.is_file():
            fail(f"falta el cuerpo registrado: {rel}")
        raw = raw_path.read_bytes()
        if len(raw) != int(row["raw_bytes"]) or digest(raw) != row["raw_sha256"]:
            fail(f"tamaño o huella divergente: {rel}")
        files.add(rel.as_posix())
        if row["http_status"] != "200":
            continue
        obj = json.loads(raw)
        expected_filter = [
            {"column_id": "referenced_works", "value": target},
            {"column_id": "to_publication_date", "value": CUTOFF},
        ]
        if obj.get("meta", {}).get("x_query", {}).get("oqo", {}).get("filter_rows") != expected_filter:
            fail(f"filtro registrado no concuerda con el objetivo: {rel}")
        results = obj.get("results", [])
        edge_count = 0
        for item in results:
            wid = item.get("id", "").rstrip("/").split("/")[-1]
            if wid:
                works.add(wid)
            if f"https://openalex.org/{target}" not in item.get("referenced_works", []):
                fail(f"resultado no contiene el destino exacto: {rel}")
            edge_count += 1
        if edge_count != int(row["exact_edges"]):
            fail(f"conteo de aristas difiere del ledger: {rel}")
        pairs += edge_count
        per_target_pages.setdefault(target, []).append(row)
        if row["terminal"] == "true":
            if obj.get("meta", {}).get("next_cursor"):
                fail(f"página marcada terminal conserva cursor siguiente: {rel}")
            terminal.add(target)
    if len(terminal) != 11 or LOST in terminal:
        fail("esperadas 11 terminales y un intento desconocido no repetido")
    if pairs != 26:
        fail("esperadas 26 aristas exactas")

    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    if manifest.get("terminal_targets") != sorted(terminal) or manifest.get("terminal_count") != 11:
        fail("manifest terminal no coincide")
    if manifest.get("attempted_targets") != sorted(TARGETS) or manifest.get("attempted_response_not_archived") != [LOST]:
        fail("manifest de intentos no coincide")
    if manifest.get("exact_edges") != 26 or manifest.get("unique_citing_work_ids") != len(works):
        fail("conteos del manifest no coinciden con respuestas")
    if manifest.get("receipt_coverage_candidate") != "175/193; 18 pendientes; W4381888725 desconocido/no reintentado":
        fail("cobertura del manifest no coincide")
    files.add("manifest.json")
    checks = {}
    for line in (ROOT / "SHA256SUMS").read_text(encoding="utf-8").splitlines():
        expected, rel = line.split("  ", 1)
        path = ROOT / rel
        if not path.is_file() or digest(path.read_bytes()) != expected:
            fail(f"SHA256SUMS divergente: {rel}")
        checks[rel] = expected
    if set(checks) != files | {"consultar_exactos.py", "finalizar_recibos.py", "verificar_recibos.py", "README.md"}:
        fail("SHA256SUMS no cubre exactamente los archivos del paquete")
    print(f"OK: 11/12 W terminales, 26 aristas exactas, {len(works)} citantes únicos; el primer intento quedó desconocido y no se repitió.")


if __name__ == "__main__":
    try:
        main()
    except Exception as exc:
        raise SystemExit(f"ERROR: {exc}") from exc
