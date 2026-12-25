#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib, io, json, subprocess
from pathlib import Path

BASE = "33ea1a9534f08bba2f3ba694bbb3b1e5b408f34c"
PKG = "registro-investigacion/replicacion/fase-1-roles/recibos-111219300-1594773397-20261225"
TARGETS = {
    "W111219300": ("10.1007/978-3-642-40972-1_30", "SRC-0261", 3),
    "W1594773397": ("10.1007/978-3-319-11245-9_14", "SRC-0262", 13),
}
FIELDS = ["citant_openalex_id", "citant_doi", "citant_titulo", "citant_anio", "cited_openalex_id", "citant_autores"]

def sha(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()

def csv_rows(data: bytes) -> list[dict[str,str]]:
    return list(csv.DictReader(io.StringIO(data.decode("utf-8-sig"))))

def base_file(repo: Path, path: str) -> bytes:
    return subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{path}"])

def expected_pairs(payloads: dict[str,dict]) -> list[dict[str,str]]:
    out=[]
    for wid in TARGETS:
        for work in payloads[wid].get("results", []):
            out.append({
                "citant_openalex_id": work.get("id","").rsplit("/",1)[-1],
                "citant_doi": work.get("doi") or "",
                "citant_titulo": work.get("title") or "",
                "citant_anio": str(work.get("publication_year") or ""),
                "cited_openalex_id": wid,
                "citant_autores": "; ".join(a.get("author",{}).get("display_name","") for a in work.get("authorships", [])),
            })
    return out

def validate(repo: Path, edges_override=None, ledger_override=None, manifest_override=None) -> list[str]:
    errors=[]
    pkg=repo/PKG
    try:
        pilot=csv_rows(base_file(repo,"registro-investigacion/piloto.csv"))
        sources=csv_rows(base_file(repo,"02-bibliografia/fuentes.csv"))
    except subprocess.CalledProcessError:
        return ["no se pudo leer piloto/fuentes del main congelado"]
    pilot_by={r.get("id",""):r for r in pilot}
    sources_by={r.get("id",""):r for r in sources}
    for wid,(doi,src,_) in TARGETS.items():
        if pilot_by.get(wid,{}).get("etapa2")!="I": errors.append(f"piloto base: falta I para {wid}")
        sr=sources_by.get(src,{})
        if sr.get("doi","").casefold()!=doi.casefold(): errors.append(f"catálogo base: DOI distinto para {src}")
    try:
        ledger=json.loads((pkg/"ledger.json").read_text(encoding="utf-8")).get("ledger",[]) if ledger_override is None else ledger_override
        manifest=json.loads((pkg/"manifest.json").read_text(encoding="utf-8")) if manifest_override is None else manifest_override
        edges=csv_rows((pkg/"pares-entrantes.csv").read_bytes()) if edges_override is None else edges_override
    except (OSError,json.JSONDecodeError,UnicodeDecodeError) as e:
        return errors+[f"archivo de entrada inválido: {type(e).__name__}"]
    if len(ledger)!=2 or {x.get("id") for x in ledger}!=set(TARGETS): errors.append("ledger: conjunto exacto de dos semillas incorrecto")
    if manifest.get("base_main")!=BASE: errors.append("manifiesto: base main distinta")
    expected_targets=[{"openalex_id":wid,"doi":TARGETS[wid][0],"source_id":TARGETS[wid][1]} for wid in TARGETS]
    if manifest.get("targets")!=expected_targets: errors.append("manifiesto: ID/DOI/SRC de los destinos no coincide")
    if manifest.get("queries")!=ledger: errors.append("manifiesto: consultas no coinciden con el ledger")
    if manifest.get("results",{}).get("receipt_terminal_count")!=2: errors.append("manifiesto: total de recibos terminales incorrecto")
    if manifest.get("coverage_after_321_before_this_package")!={"confirmed":151,"denominator":154,"pending":["ECGI","W111219300","W1594773397"]}: errors.append("manifiesto: cobertura base posterior a #321 distinta")
    if manifest.get("coverage_projected_after_this_package")!={"confirmed":153,"denominator":154,"pending":["ECGI"]}: errors.append("manifiesto: proyección de cobertura distinta")
    payloads={}
    by_id={x.get("id"):x for x in ledger}
    for wid,(doi,src,total) in TARGETS.items():
        entry=by_id.get(wid,{})
        expected_filter=f"cites:{wid},to_publication_date:2026-12-12"
        expected_raw=f"{wid}-p001.json"
        if (entry.get("filter"),entry.get("per_page"),entry.get("select"),entry.get("cursor"),entry.get("raw_file"),entry.get("auth"))!=(expected_filter,100,"id,doi,title,publication_year,authorships","*",expected_raw,"none (public unauthenticated)"):
            errors.append(f"ledger: solicitud o ruta incorrecta para {wid}")
        if entry.get("http_status")!=200 or entry.get("has_more") is not False or entry.get("next_cursor") is not None:
            errors.append(f"ledger: respuesta no terminal/HTTP 200 para {wid}")
        if "api_key" in entry.get("request_url_without_credentials","").casefold() or "mailto=" in entry.get("request_url_without_credentials","").casefold():
            errors.append(f"ledger: URL incluye credencial para {wid}")
        raw_path=pkg/"raw"/expected_raw
        try: body=raw_path.read_bytes()
        except OSError:
            errors.append(f"falta JSON bruto {expected_raw}"); continue
        if len(body)!=entry.get("response_bytes") or sha(body)!=entry.get("response_sha256"):
            errors.append(f"bytes/SHA no concuerdan para {wid}")
        try: payload=json.loads(body)
        except json.JSONDecodeError:
            errors.append(f"JSON bruto inválido para {wid}"); continue
        payloads[wid]=payload
        results=payload.get("results",[])
        if payload.get("meta",{}).get("count")!=total or len(results)!=total or entry.get("declared_total")!=total or entry.get("returned_rows")!=total:
            errors.append(f"total declarado/recibido distinto para {wid}")
    if len(payloads)==2:
        expected=expected_pairs(payloads)
        if len(edges)!=16 or len(expected)!=16: errors.append("pares: se esperaban exactamente 16")
        pair=lambda r:(r.get("citant_openalex_id"),r.get("cited_openalex_id"))
        if len({pair(r) for r in edges})!=len(edges): errors.append("pares: hay duplicados")
        actual_map={pair(r):r for r in edges}; expected_map={pair(r):r for r in expected}
        if set(actual_map)!=set(expected_map): errors.append("pares: conjunto origen/destino no coincide con JSON")
        else:
            for key in expected_map:
                if any(actual_map[key].get(f,"")!=expected_map[key].get(f,"") for f in FIELDS):
                    errors.append(f"pares: metadatos distintos para {key[0]}->{key[1]}")
        if len({r.get("citant_openalex_id") for r in expected})!=16: errors.append("pares: no son 16 citantes distintos")
        summary=manifest.get("results",{})
        if summary.get("citation_pairs")!=len(expected) or summary.get("unique_citing_ids")!=len({r.get("citant_openalex_id") for r in expected}): errors.append("manifiesto: conteos de pares/citantes distintos")
        if summary.get("counts_by_target")!={w:TARGETS[w][2] for w in TARGETS}: errors.append("manifiesto: conteos por destino distintos")
    if list(pkg.rglob("*.pdf")): errors.append("paquete: se encontró un binario PDF no requerido")
    sums=pkg/"SHA256SUMS"
    if sums.exists():
        declared={}
        try:
            for line in sums.read_text(encoding="utf-8").splitlines(): digest,name=line.split("  ",1); declared[name]=digest
            actual={p.relative_to(pkg).as_posix() for p in pkg.rglob("*") if p.is_file() and p!=sums}
            if set(declared)!=actual: errors.append("SHA256SUMS: conjunto de archivos distinto")
            for name,digest in declared.items():
                if not (pkg/name).is_file() or sha((pkg/name).read_bytes())!=digest: errors.append(f"SHA256SUMS: huella distinta para {name}")
        except (ValueError,OSError): errors.append("SHA256SUMS: formato/lectura inválidos")
    else: errors.append("falta SHA256SUMS")
    return errors

def main() -> int:
    p=argparse.ArgumentParser(); p.add_argument("--repo",type=Path,default=Path.cwd()); p.add_argument("--self-test",action="store_true"); a=p.parse_args(); repo=a.repo.resolve(); pkg=Path(__file__).resolve().parent
    errors=validate(repo)
    if errors: print("FALLÓ:\n"+"\n".join("- "+x for x in errors)); return 1
    print("OK: dos recibos públicos terminales; 16 pares dirigidos, 16 citantes únicos")
    if not a.self_test: return 0
    edges=csv_rows((pkg/"pares-entrantes.csv").read_bytes())
    bad=[dict(r) for r in edges]; bad[0]["cited_openalex_id"]="W0000000000"
    if not validate(repo,edges_override=bad): print("FALLÓ: destino sustituido aceptado"); return 1
    if not validate(repo,edges_override=edges[1:]): print("FALLÓ: omisión aceptada"); return 1
    if not validate(repo,edges_override=edges+[dict(edges[0])]): print("FALLÓ: duplicado aceptado"); return 1
    print("OK: tres controles negativos rechazaron sustitución, omisión y duplicación")
    return 0
if __name__=="__main__": raise SystemExit(main())
