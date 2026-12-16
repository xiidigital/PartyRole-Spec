#!/usr/bin/env python3
"""Busca metadatos de registro alternativo/DOI.org solo para 404 de Crossref."""
import hashlib
import json
import urllib.error
import urllib.parse
import urllib.request
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

ROOT = Path(__file__).parent
TZ = ZoneInfo("America/Mexico_City")


def now():
    return datetime.now(TZ).isoformat(timespec="seconds")


def get(url, accept="application/json"):
    start = now()
    req = urllib.request.Request(url, headers={"User-Agent": "PartyRole-Spec/1.0 (targeted DOI metadata lookup)", "Accept": accept})
    try:
        with urllib.request.urlopen(req, timeout=30) as r:
            body = r.read()
            return {"url": url, "http": r.status, "final_url": r.geturl(), "content_type": r.headers.get("Content-Type"), "bytes": len(body), "sha256_respuesta": hashlib.sha256(body).hexdigest(), "inicio_cdmx": start, "fin_cdmx": now(), "body": body}
    except urllib.error.HTTPError as e:
        body = e.read()
        return {"url": url, "http": e.code, "final_url": e.geturl(), "content_type": e.headers.get("Content-Type"), "bytes": len(body), "sha256_respuesta": hashlib.sha256(body).hexdigest(), "inicio_cdmx": start, "fin_cdmx": now(), "body": body}


def main():
    cross = json.loads((ROOT / "crossref-dois-pagina-1.json").read_text(encoding="utf-8"))
    misses = [r for r in cross["respuestas"] if r.get("http") == 404]
    result = {"sesion": "S-0268", "objetivo": "resolver los DOI exactos que Crossref respondió 404; no repetir la consulta por cadena", "fecha_hora_inicio_cdmx": now(), "consultas": []}
    for miss in misses:
        doi = miss["doi"]
        encoded = urllib.parse.quote(doi, safe="")
        dc = get("https://api.datacite.org/dois/" + encoded)
        item = {"doi": doi, "datacite": {k:v for k,v in dc.items() if k != "body"}}
        if dc["http"] == 200:
            data = json.loads(dc["body"].decode("utf-8"))["data"]["attributes"]
            keys = ("doi", "titles", "creators", "publisher", "publicationYear", "types", "subjects", "dates", "relatedIdentifiers", "url", "rightsList", "descriptions")
            item["datacite"]["metadatos"] = {k:data[k] for k in keys if k in data}
        if doi == "10.24655/0000005267":
            resolved = get("https://doi.org/" + doi, "application/vnd.citationstyles.csl+json")
            item["doi_org"] = {k:v for k,v in resolved.items() if k != "body"}
            if resolved["http"] == 200 and "json" in (resolved["content_type"] or ""):
                item["doi_org"]["metadatos"] = json.loads(resolved["body"].decode("utf-8"))
        result["consultas"].append(item)
    result["fecha_hora_fin_cdmx"] = now()
    out = ROOT / "otros-registros-doi-pagina-1.json"
    out.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"crossref_404": len(misses), "datacite_200": sum(x["datacite"]["http"] == 200 for x in result["consultas"]), "doi_org_extra": sum("doi_org" in x for x in result["consultas"]), "salida": str(out)}))


if __name__ == "__main__":
    main()
