#!/usr/bin/env python3
"""Verificación offline de filas y recibos del paquete E-05 PR-12."""
import csv, json, pathlib, sys
ROOT = pathlib.Path(__file__).parent / "datos"
errors=[]; total=0
for receipt_path in sorted(ROOT.glob("*.json")):
    receipt=json.loads(receipt_path.read_text(encoding="utf-8"))
    csv_path=ROOT / (receipt_path.stem + ".csv")
    if not csv_path.exists():
        errors.append(f"{receipt_path.name}: falta CSV"); continue
    with csv_path.open(encoding="utf-8", newline="") as f:
        rows=list(csv.DictReader(f))
    pages=receipt.get("paginas", [])
    if len(rows) != sum(p["bruto"] for p in pages):
        errors.append(f"{receipt_path.name}: filas CSV != bruto acumulado")
    if [int(r["ordinal"]) for r in rows] != list(range(1,len(rows)+1)):
        errors.append(f"{receipt_path.name}: ordinales no consecutivos")
    if any(r["clasificacion"] not in {"PERTINENTE_TITULO","DUDOSO_TITULO","AJENO_TITULO"} for r in rows):
        errors.append(f"{receipt_path.name}: clasificación inválida")
    for p in pages:
        found=sum(1 for r in rows if int(r["pagina"])==p["pagina"])
        if found != p["bruto"]:
            errors.append(f"{receipt_path.name}: página {p['pagina']} declara {p['bruto']} y tiene {found}")
    total += len(rows)
    print(f"{receipt_path.stem}: páginas={len(pages)} filas={len(rows)} estado={receipt.get('estado','en curso')} parada={receipt.get('condicion_parada','pendiente')}")
if errors:
    print("ERRORES:", *errors, sep="\n- "); sys.exit(1)
print(f"VERIFICADO: {total} filas; errores=0")
