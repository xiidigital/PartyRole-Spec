#!/usr/bin/env python3
"""Verifica offline los manifiestos, input hashes y el cruce exacto de aristas."""
from __future__ import annotations

import csv
import hashlib
import json
import subprocess
import sys
from pathlib import Path

import construir_cruce as cc


def main() -> None:
    cc.OLD.joinpath("verificar_recibos.py").exists() or sys.exit("Falta verificador histórico de #340")
    subprocess.run([sys.executable, str(cc.OLD / "verificar_recibos.py")], cwd=cc.ROOT, check=True)
    rows, summary = cc.create_rows()
    actual = list(csv.DictReader((cc.OUT / "cruce-27.csv").open(encoding="utf-8", newline="")))
    if actual != rows:
        raise SystemExit("cruce-27.csv no coincide con respuestas y registros exactos")
    m = json.loads((cc.OUT / "manifest.json").read_text(encoding="utf-8"))
    if m.get("crosswalk_sha256") != hashlib.sha256((cc.OUT / "cruce-27.csv").read_bytes()).hexdigest():
        raise SystemExit("SHA del cruce diverge")
    for rel, rec in m["inputs"].items():
        p = cc.ROOT / rel
        if p.stat().st_size != rec["bytes"] or hashlib.sha256(p.read_bytes()).hexdigest() != rec["sha256"]:
            raise SystemExit(f"Entrada modificada: {rel}")
    checks = {
        "receipt_edge_rows": 27,
        "receipt_edges_from_340": 26,
        "receipt_edges_from_new_query": 1,
        "unique_citing_works": 27,
        "exact_identity_matches": 5,
        "no_exact_identity_match": 22,
        "ambiguous_identity_matches": 0,
        "selection_changes": 0,
    }
    for k, v in checks.items():
        if summary[k] != v or m[k] != v:
            raise SystemExit(f"Balance no coincide: {k}")
    if sum(m["current_pending_breakdown"].values()) != 1673:
        raise SystemExit("El desglose pendiente no suma a 1.673")
    by_citer = {r["citante_w"]: r for r in actual}
    expected = {
        "W7166551830": ("W7166551830", "piloto:E1/"),
        "W2592577169": ("W2592577169", "saldo:MATRIZ/SIN_FILA_DEFINITIVA"),
        "W41333509": ("W41333509", "saldo:MATRIZ/SIN_FILA_DEFINITIVA"),
        "W7147015376": ("W7147015376", "saldo:MATRIZ/SIN_FILA_DEFINITIVA"),
        "W4403793624": ("W4403793624", "saldo:NO_ASIGNABLE/SIN_FILA_DEFINITIVA"),
    }
    for wid, (identity, state) in expected.items():
        if by_citer[wid]["identidad_exacta"] != identity or by_citer[wid]["estado_en_registro"] != state:
            raise SystemExit(f"Match/estado histórico divergente: {wid}")
    if by_citer["W7233603299"]["identidad_exacta"]:
        raise SystemExit("El citante nuevo no tiene match exacto; no asignar por parecido")
    print("OK: respuestas, filtros, pares, cruces, estados, inputs y manifiesto verificados offline.")


if __name__ == "__main__":
    main()
