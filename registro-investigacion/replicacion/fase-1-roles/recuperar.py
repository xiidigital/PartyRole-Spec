#!/usr/bin/env python3
"""Recuperar metadata por índice; no guarda texto completo, claves ni resúmenes."""
import argparse
import csv
import json
import os
import re
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

CORTE = "2026-12-12"
CAMPOS = ["orden", "id_indice", "doi", "titulo", "anio", "autor_inicial"]

def doi(x):
    return re.sub(r"^(?:https?://(?:dx\.)?doi\.org/|doi:\s*)", "", (x or "").strip(), flags=re.I).lower()

def consultar(indice, cadena, cursor, directorio):
    ahora = datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
    if indice == "openalex":
        base = "https://api.openalex.org/works"
        params = {
            "filter": f"to_publication_date:{CORTE},title_and_abstract.search:{cadena}",
            "per_page": 100,
            "cursor": cursor,
        }
    else:
        base = "https://api.crossref.org/works"
        params = {"query.title": cadena, "filter": f"until-pub-date:{CORTE}",
                  "rows": 100, "cursor": cursor, "sort": "score", "order": "desc"}
    url_publica = base + "?" + urlencode(params)
    headers = {"Accept": "application/json", "User-Agent": "PartyRole-Spec literature retrieval/1.0"}
    key = os.environ.get("OPENALEX_API_KEY") if indice == "openalex" else None
    if key:
        # Keep credentials out of query strings, process output, and saved URLs.
        headers["Authorization"] = f"Bearer {key}"
    log = {"indice": indice, "cadena": cadena, "url_sin_credenciales": url_publica,
           "inicio_cdmx": ahora, "autenticacion_de_entorno": bool(key),
           "esquema_autenticacion": "Authorization: Bearer (valor omitido)" if key else None}
    datos = []
    try:
        req = Request(url_publica, headers=headers)
        with urlopen(req, timeout=22) as r:
            log["http"] = r.status
            j = json.load(r)
        if indice == "openalex":
            m = j["meta"]
            log.update(total_declarado=m["count"], siguiente_cursor=m.get("next_cursor"))
            for i, it in enumerate(j["results"], 1):
                au = ((it.get("authorships") or [{}])[0].get("author") or {}).get("display_name")
                datos.append([i, (it.get("id") or "").split("/")[-1], doi(it.get("doi")),
                              it.get("title") or it.get("display_name"), it.get("publication_year"), au])
        else:
            m = j["message"]
            log.update(total_declarado=m["total-results"], siguiente_cursor=m.get("next-cursor"))
            for i, it in enumerate(m["items"], 1):
                au = (it.get("author") or [{}])[0]
                name = au.get("name") or " ".join(filter(None, [au.get("given"), au.get("family")]))
                fechas = (it.get("published") or {}).get("date-parts") or [[]]
                year = fechas[0][0] if fechas[0] else None
                d = doi(it.get("DOI"))
                datos.append([i, d, d, (it.get("title") or [""])[0], year, name])
        log.update(recuperados=len(datos), resultado="ok")
        with (directorio / f"{indice}.csv").open("w", newline="", encoding="utf-8") as h:
            w = csv.writer(h, lineterminator="\n")
            w.writerow(CAMPOS)
            w.writerows(datos)
    except HTTPError as e:
        log.update(http=e.code, recuperados=None, resultado="fallo_http")
        body = e.read(16000).decode("utf-8", "replace").lower()
        if indice == "openalex" and ("api_key" in body or "api key" in body):
            log["indicio_proveedor"] = "respuesta menciona clave API"
    except URLError as e:
        log.update(recuperados=None, resultado="fallo_transporte")
        match = re.search(r"(?:Tunnel connection failed: )([1-5]\d\d)", str(e.reason))
        if match:
            log["http_connect"] = int(match[1])
    except (TimeoutError, KeyError, ValueError) as e:
        log.update(recuperados=None, resultado="respuesta_no_utilizable", tipo=type(e).__name__)
    log["fin_cdmx"] = datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
    (directorio / f"{indice}.json").write_text(json.dumps(log, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({**log, "siguiente_cursor": bool(log.get("siguiente_cursor"))}, ensure_ascii=False))

def main():
    p = argparse.ArgumentParser()
    p.add_argument("indice", choices=["openalex", "crossref"])
    p.add_argument("destino", type=Path)
    p.add_argument("--cursor", default="*")
    p.add_argument("--cadena", default='"social roles" ontology')
    args = p.parse_args()
    args.destino.mkdir(parents=True, exist_ok=False)
    consultar(args.indice, args.cadena, args.cursor, args.destino)

if __name__ == "__main__":
    main()
