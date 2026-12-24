#!/usr/bin/env python3
"""Captura citas entrantes solo para las 43 identidades locales, corte 2026-12-12."""
from __future__ import annotations
import csv, hashlib, json, os, re, time
from datetime import datetime
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.parse import quote, urlencode
from urllib.request import Request, urlopen
from zoneinfo import ZoneInfo

ROOT = Path(__file__).resolve().parent
INPUT = ROOT / "semillas-43.csv"
OUT = ROOT / "citas-entrantes-43"
CUTOFF = "2026-12-12"
SELECT = "id,doi,title,publication_year,authorships"
RESOLVE_SELECT = "id,doi,title,publication_year"

def now(): return datetime.now(ZoneInfo("America/Mexico_City")).isoformat(timespec="seconds")
def norm_doi(s): return re.sub(r"[^a-z0-9]", "", (s or "").lower().removeprefix("https://doi.org/").removeprefix("http://doi.org/"))
def request(url, key):
    req = Request(url, headers={"Authorization": "Bearer " + key, "Accept": "application/json"})
    with urlopen(req, timeout=60) as r: return r.status, json.load(r)
def slim_result(x):
    return {"citing_openalex_id": (x.get("id") or "").rsplit("/",1)[-1], "doi": x.get("doi") or "", "title": x.get("title") or "", "publication_year": x.get("publication_year"), "authors": [(a.get("author") or {}).get("display_name", "") for a in (x.get("authorships") or [])]}
def write_json(path, data): path.write_text(json.dumps(data, ensure_ascii=False, indent=2, sort_keys=True)+"\n", encoding="utf-8")
def main():
    key = os.environ.get("OPENALEX_API_KEY")
    if not key: raise SystemExit("OPENALEX_API_KEY ausente; no se hizo ninguna solicitud.")
    with INPUT.open(encoding="utf-8-sig", newline="") as f: seeds=list(csv.DictReader(f))
    if len(seeds)!=43 or len({r["pilot_id"] for r in seeds})!=43: raise SystemExit("La entrada no contiene exactamente 43 identidades únicas.")
    OUT.mkdir(exist_ok=False)
    resolved=[]
    # The 11 DOI-only records receive one exact DOI lookup each. No title search or fallback.
    for row in seeds:
        wid=(row.get("id_openalex") or "").strip(); doi=row["doi"].strip()
        if not wid:
            start=now(); path="https://api.openalex.org/works/"+quote("https://doi.org/"+doi, safe=":/")
            url=path+"?"+urlencode({"select":RESOLVE_SELECT})
            record={"pilot_id":row["pilot_id"],"doi_requested":doi,"request_url_without_credentials":url,"started_cdmx":start,"auth":"Bearer environment credential; value omitted"}
            try:
                status,payload=request(url,key); record["http_status"]=status
                got=(payload.get("doi") or ""); exact=bool(got and norm_doi(got)==norm_doi(doi))
                record.update({"returned_openalex_id":(payload.get("id") or "").rsplit("/",1)[-1],"doi_returned":got,"identity_exact":exact,"title":payload.get("title") or "","publication_year":payload.get("publication_year"),"response_sha256":hashlib.sha256(json.dumps(payload,ensure_ascii=False,sort_keys=True,separators=(",", ":")).encode()).hexdigest()})
                if exact and record["returned_openalex_id"].startswith("W"): wid=record["returned_openalex_id"]
            except HTTPError as e: record.update({"http_status":e.code,"identity_exact":False,"error":"HTTP error; response body omitted"})
            except (URLError,TimeoutError,ValueError) as e: record.update({"http_status":None,"identity_exact":False,"error":type(e).__name__})
            record["completed_cdmx"]=now(); resolved.append(record)
            time.sleep(0.15)
        resolved.append({"pilot_id":row["pilot_id"],"doi":doi,"cohort":row["cohort"],"openalex_id":wid,"id_source":"versioned exact ID" if row.get("id_openalex") else "exact DOI response" if wid else "unresolved"})
    write_json(OUT/"resoluciones-doi.json",{"cutoff":CUTOFF,"records":[x for x in resolved if "doi_requested" in x]})
    identities=[x for x in resolved if "pilot_id" in x and "openalex_id" in x]
    # Exactly one cites query per resolved identity; continue only when OpenAlex returns a cursor.
    receipts=[]
    for ident in identities:
        wid=ident["openalex_id"]
        if not wid: receipts.append({"pilot_id":ident["pilot_id"],"seed_id":None,"status":"identity_unresolved","pages":[]}); continue
        cursor="*"; page=1; pages=[]
        while True:
            started=now(); params={"filter":f"cites:{wid},to_publication_date:{CUTOFF}","per_page":"100","cursor":cursor,"select":SELECT}
            safe={**params,"cursor":"*" if page==1 else "[cursor opaco redactado]"}
            url="https://api.openalex.org/works?"+urlencode(params)
            receipt={"seed_id":wid,"pilot_id":ident["pilot_id"],"page":page,"filter":params["filter"],"per_page":100,"select":SELECT,"request_url_without_credentials":"https://api.openalex.org/works?"+urlencode(safe),"started_cdmx":started,"auth":"Bearer environment credential; value omitted"}
            try:
                status,payload=request(url,key); meta=payload.get("meta") or {}; results=[slim_result(x) for x in payload.get("results",[])]
                compact=json.dumps({"meta":{"count":meta.get("count")},"results":results},ensure_ascii=False,sort_keys=True,separators=(",", ":")).encode()
                receipt.update({"http_status":status,"declared_total":meta.get("count"),"returned_rows":len(results),"results":results,"has_more":bool(meta.get("next_cursor")),"sanitized_page_sha256":hashlib.sha256(compact).hexdigest()})
                nxt=meta.get("next_cursor")
            except HTTPError as e: receipt.update({"http_status":e.code,"error":"HTTP error; response body omitted","has_more":False}); nxt=None
            except (URLError,TimeoutError,ValueError) as e: receipt.update({"http_status":None,"error":type(e).__name__,"has_more":False}); nxt=None
            receipt["completed_cdmx"]=now(); pages.append(receipt); write_json(OUT/f"{wid}-p{page}.json",receipt)
            if not receipt.get("has_more") or not nxt: break
            cursor=nxt; page+=1; time.sleep(0.15)
        receipts.append({"pilot_id":ident["pilot_id"],"seed_id":wid,"status":"complete" if pages and all(p.get("http_status")==200 for p in pages) and not pages[-1].get("has_more") else "partial_or_error","pages":[{k:p.get(k) for k in ("page","http_status","declared_total","returned_rows","has_more","sanitized_page_sha256")} for p in pages]})
    write_json(OUT/"manifest.json",{"cutoff":CUTOFF,"scope":"exactly 43 identity rows from semillas-43.csv; no citation expansion","input_sha256":hashlib.sha256(INPUT.read_bytes()).hexdigest(),"resolutions":sum("doi_requested" in x for x in resolved),"identities":len(identities),"receipts":receipts,"complete":sum(x["status"]=="complete" for x in receipts),"partial_or_error":sum(x["status"]!="complete" for x in receipts)})
    print(json.dumps({"identities":len(identities),"doi_resolutions":sum("doi_requested" in x for x in resolved),"complete":sum(x["status"]=="complete" for x in receipts),"partial_or_error":sum(x["status"]!="complete" for x in receipts),"pages":sum(len(x["pages"]) for x in receipts)},sort_keys=True))
if __name__=="__main__": main()
