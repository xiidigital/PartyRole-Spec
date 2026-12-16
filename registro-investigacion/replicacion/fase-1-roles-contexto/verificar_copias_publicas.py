#!/usr/bin/env python3
"""Recupera temporalmente y verifica las dos copias públicas de PR-13.

Por defecto no guarda los PDFs: lee los bytes para identificar tipo, tamaño y SHA-256.
Use --guardar-en solo para conservar copias locales fuera del árbol versionado.
"""
from __future__ import annotations
import argparse
import hashlib
import json
import sys
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

SOURCES = [
    {
        "id": "SRC-0172",
        "url": "https://staff.fnwi.uva.nl/u.endriss/DALT-2006/papers/boella.pdf",
        "archivo": "SRC-0172_boella-van-der-torre-foundational-ontology-organizations-roles.pdf",
        "bytes": 100084,
        "sha256": "e0a4495eeefe9827817da2c0c03d0775176bed83f6386cbc65edf64ea8f40892",
    },
    {
        "id": "SRC-0173",
        "url": "https://steffen-zschaler.de/assets/pdf/roles_in_ontologies_2008.pdf",
        "archivo": "SRC-0173_henriksson-et-al-ontology-design-conceptual-roles.pdf",
        "bytes": 307984,
        "sha256": "ac5d5754e31e158f8a5bb2b6a7050279c390bf0fd47f045d48784c5f7b6c9904",
    },
]


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--guardar-en", type=Path, help="Directorio local opcional; no debe ser versionado ni compartido sin derechos")
    args = parser.parse_args()
    if args.guardar_en:
        args.guardar_en.mkdir(parents=True, exist_ok=True)
    stamp = datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
    rows = []
    failed = False
    for source in SOURCES:
        row = {"fuente": source["id"], "url": source["url"], "consultado_cdmx": stamp}
        request = urllib.request.Request(source["url"], headers={"User-Agent": "PartyRole-Spec-source-check/1.0"})
        try:
            with urllib.request.urlopen(request, timeout=45) as response:
                payload = response.read()
                row.update({"http": response.status, "content_type": response.headers.get("Content-Type")})
        except urllib.error.HTTPError as error:
            payload = error.read()
            row.update({"http": error.code, "content_type": error.headers.get("Content-Type") if error.headers else None})
        except urllib.error.URLError as error:
            row.update({"http": None, "error": str(error.reason)})
            rows.append(row)
            failed = True
            continue
        digest = hashlib.sha256(payload).hexdigest()
        row.update({
            "bytes": len(payload),
            "pdf_magic": payload.startswith(b"%PDF-"),
            "sha256": digest,
            "coincide_con_manifiesto": len(payload) == source["bytes"] and digest == source["sha256"] and payload.startswith(b"%PDF-"),
        })
        if args.guardar_en:
            destination = args.guardar_en / source["archivo"]
            destination.write_bytes(payload)
            local_digest = hashlib.sha256(destination.read_bytes()).hexdigest()
            row["ruta_local"] = str(destination)
            row["hash_local_coincide"] = local_digest == source["sha256"]
            row["copia_local"] = True
        else:
            row["copia_local"] = False
        failed |= not row["coincide_con_manifiesto"] or bool(args.guardar_en and not row["hash_local_coincide"])
        rows.append(row)
    print(json.dumps({"consultado_cdmx": stamp, "resultados": rows}, ensure_ascii=False, indent=2))
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
