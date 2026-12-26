#!/usr/bin/env python3
import argparse, csv, json, hashlib, pathlib, re, urllib.parse
root=pathlib.Path(__file__).resolve().parent
run=json.loads((root/"run.json").read_text(encoding="utf-8"))
expected={"W3003391406","W2098162728","W2166117557","W3003503245","W2108234081"}
assert {q["seed_id"] for q in run["queries"]}==expected
assert len(run["queries"])==5
all_edges=[]
for q in run["queries"]:
    assert q["page"]==1 and q["per_page"]==100 and q["http_status"]==200
    u=urllib.parse.urlsplit(q["request_url_without_credentials"]); qs=urllib.parse.parse_qs(u.query)
    assert u.netloc=="api.openalex.org" and u.scheme=="https" and u.path=="/works"
    assert set(qs)=={"filter","page","per_page","select"}
    assert qs["filter"]==["cites:"+q["seed_id"]+",to_publication_date:2026-12-12"]==[q["filter_literal"]]
    assert qs["page"]==["1"] and qs["per_page"]==["100"]
    assert qs["select"]==["id,doi,title,publication_year,authorships"]
    raw_path=root/q["projection_file"]
    body=raw_path.read_bytes()
    assert hashlib.sha256(body).hexdigest()==q["projection_sha256"]
    raw=json.loads(body)
    assert not any(k in raw.get("meta",{}) for k in ("next_cursor","cursor"))
    assert set(raw)=={"meta","results"} and set(raw["meta"])=={"count","page","per_page"}
    results=raw.get("results",[])
    for x in results:
        assert set(x)=={"id","doi","title","publication_year","authorships"}
        assert all(set(a)=={"author"} and set(a["author"])=={"display_name"} for a in x["authorships"])
    assert len(results)==q["returned_rows"]
    assert q["declared_total"]==raw.get("meta",{}).get("count")
    assert raw["meta"]["page"]==q["provider_page"]==1 and raw["meta"]["per_page"]==q["provider_per_page"]==100
    assert len(body)==q["projection_bytes"]
    assert q["next_page_available"]==(q["declared_total"]>q["returned_rows"])
    assert q["returned_rows"]<=100
    for x in results:
        wid=(x.get("id") or "").rstrip("/").split("/")[-1]
        assert re.fullmatch(r"W[0-9]+",wid)
        assert x.get("publication_year") is None or x["publication_year"]<=2026
        authors="; ".join(a.get("author",{}).get("display_name","") for a in x.get("authorships",[]) if isinstance(a,dict))
        year=x.get("publication_year")
        all_edges.append([q["seed_id"],wid,x.get("doi") or "",x.get("title") or "",str(year) if year is not None else "",authors])
with (root/"citing-pairs.csv").open(encoding="utf-8",newline="") as f:
    saved=list(csv.reader(f)); saved=saved[1:]
assert saved==all_edges
assert len(all_edges)==181
assert len({(r[0],r[1]) for r in all_edges})==181
assert len({r[1] for r in all_edges})==173
assert [q["returned_rows"] for q in run["queries"]]==[5,39,34,3,100]
assert run["queries"][-1]["declared_total"]==1361 and run["queries"][-1]["next_page_available"] is True
for p in (root/"run.json", *(root/"proyeccion").glob("*.json")):
    assert b"api_key=" not in p.read_bytes().lower()
assert sum(not q["next_page_available"] for q in run["queries"])==4
a=argparse.ArgumentParser();a.add_argument("--snapshot-dir",type=pathlib.Path);args=a.parse_args()
if args.snapshot_dir:
    path=args.snapshot_dir/"registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl"
    b=path.read_bytes();assert hashlib.sha1(b"blob "+str(len(b)).encode()+b"\0"+b).hexdigest()=="79875855b25c73aecfe463475dea9e38cecc441e"
    lines=b.decode().splitlines()
    rows=list(csv.DictReader((root/"seed-identities.csv").open(encoding="utf-8",newline="")))
    assert len(rows)==5 and {r["seed_id"] for r in rows}==expected
    for r in rows:
        j=json.loads(lines[int(r["identity_source"].rsplit(":",1)[1])-1]);w=j["citing_work"]
        assert j["seed_id"]=="W2038429440" and w["openalex_id"].split("/")[-1]==r["seed_id"]
        assert w["title"]==r["title"] and w["doi"]==r["doi"] and str(w["publication_year"])==r["publication_year"]
print("Verificado: cinco semillas, 181 pares dirigidos únicos, 173 W citantes, cuatro páginas terminales y W2108234081 parcial 100/1361; huellas públicas y aristas coinciden.")
