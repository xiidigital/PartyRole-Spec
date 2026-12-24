#!/usr/bin/env python3
"""Recupera metadatos Crossref por DOI para los dudosos OpenAlex de la página 1.

No ejecuta búsquedas por cadena ni cambia la clasificación original. Las
respuestas se reducen a metadatos bibliográficos; no se guardan abstracts.
"""
import csv
import hashlib
import json
import sys
import time
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo


ROOT = Path(__file__).parent
INPUT = ROOT.parent / "fase-1-roles"
LOCAL = ZoneInfo("America/Mexico_City")


def now():
    return datetime.now(LOCAL).isoformat(timespec="seconds")


def main():
    out = Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT / "crossref-dois-pagina-1.json"
    rows = list(csv.DictReader((INPUT / "openalex-metadatos.csv").open(encoding="utf-8", newline="")))
    decisions = json.loads((INPUT / "decisiones.json").read_text(encoding="utf-8"))["openalex"]["dudoso"]
    doubtful_orders = {int(order) for group in decisions for order in group.split(",")}
    doubtful = [r for r in rows if int(r["orden"]) in doubtful_orders]
    if len(doubtful) != len(doubtful_orders):
        raise SystemExit("Las posiciones dudosas no concuerdan con la exportación archivada")

    by_doi = {}
    no_doi = []
    for row in doubtful:
        doi = row["doi"].strip().lower()
        if not doi:
            no_doi.append({"openalex_id": row["id_indice"], "titulo": row["titulo"], "motivo": "sin DOI en la exportación archivada"})
            continue
        by_doi.setdefault(doi, []).append(row["id_indice"])

    records = []
    for doi, ids in by_doi.items():
        url = "https://api.crossref.org/works/" + urllib.parse.quote(doi, safe="")
        start = now()
        req = urllib.request.Request(url, headers={"User-Agent": "PartyRole-Spec/1.0 (targeted DOI metadata lookup)"})
        try:
            with urllib.request.urlopen(req, timeout=30) as response:
                body = response.read()
                status = response.status
        except urllib.error.HTTPError as error:
            body = error.read()
            status = error.code
        except Exception as error:  # registrar fallos de red sin detener los demás DOI
            records.append({"doi": doi, "openalex_ids": ids, "url": url, "http": None, "inicio_cdmx": start, "fin_cdmx": now(), "error": type(error).__name__ + ": " + str(error)})
            time.sleep(0.2)
            continue
        rec = {"doi": doi, "openalex_ids": ids, "url": url, "http": status, "inicio_cdmx": start, "fin_cdmx": now(), "bytes": len(body), "sha256_respuesta": hashlib.sha256(body).hexdigest()}
        if status == 200:
            msg = json.loads(body.decode("utf-8"))["message"]
            keys = ("DOI", "title", "subtitle", "type", "publisher", "author", "container-title", "volume", "issue", "page", "published", "published-print", "published-online", "issued", "ISBN", "ISSN", "URL")
            rec["metadatos"] = {k: msg[k] for k in keys if k in msg}
        else:
            rec["respuesta"] = body[:500].decode("utf-8", "replace")
        records.append(rec)
        time.sleep(0.2)

    result = {
        "sesion": "S-0268",
        "fecha_hora_inicio_cdmx": records[0]["inicio_cdmx"] if records else now(),
        "fecha_hora_fin_cdmx": records[-1]["fin_cdmx"] if records else now(),
        "alcance": "consultas Crossref por DOI exacto para los dudosos OpenAlex de la página 1; no se repitió la búsqueda bibliográfica por cadena",
        "entrada": "openalex-metadatos.csv + decisiones.json, conservados sin cambios",
        "dudosos": len(doubtful),
        "dois_unicos_consultados": len(records),
        "sin_doi": no_doi,
        "respuestas": records,
    }
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"dudosos": len(doubtful), "dois_unicos_consultados": len(records), "sin_doi": len(no_doi), "http_200": sum(x.get("http") == 200 for x in records), "http_404": sum(x.get("http") == 404 for x in records), "otros_fallos": sum(x.get("http") not in (200, 404) for x in records), "salida": str(out)}))


if __name__ == "__main__":
    main()
