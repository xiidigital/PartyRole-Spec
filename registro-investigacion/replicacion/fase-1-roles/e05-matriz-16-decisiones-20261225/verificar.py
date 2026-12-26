#!/usr/bin/env python3
"""Verificador E-05 con identidad exacta, integridad de prefijos y negativos offline."""
from __future__ import annotations
import csv, hashlib, json, re, shutil, subprocess, tempfile
from pathlib import Path
import construir

PACKAGE = construir.PACKAGE

def fail(message: str) -> None:
    raise ValueError(message)

def norm_doi(value: str) -> str:
    return re.sub(r"^https?://(?:dx\.)?doi\.org/", "", value.strip(), flags=re.I).lower()

def bib_keys(raw: bytes) -> list[str]:
    return re.findall(r"(?im)^\s*@\w+\s*[({]\s*([^,\s]+)\s*,", raw.decode("utf-8"))

def validate_bibliography(base_bib: bytes, delta_bib: bytes, source_delta) -> None:
    expected={r["id"].replace("-", "") for r in source_delta}
    keys=bib_keys(delta_bib)
    if len(keys)!=16 or len(set(keys))!=16 or set(keys)!=expected:
        fail("el delta BibTeX debe tener una clave única por cada una de las 16 fuentes")
    base_keys=bib_keys(base_bib)
    if any(key in base_keys for key in expected):
        fail("una clave BibTeX del delta ya existe en la bibliografía base")
    combined=bib_keys(base_bib+b"\n"+delta_bib)
    if any(combined.count(key)!=1 for key in expected):
        fail("el maestro BibTeX no conserva exactamente una entrada por fuente")

def validate_candidate_masters(candidate_pilot: bytes, candidate_catalog: bytes, candidate_bib: bytes,
                               expected_pilot: bytes, expected_catalog: bytes, expected_bib: bytes) -> None:
    for label,current,expected in [("piloto",candidate_pilot,expected_pilot),
                                   ("fuentes",candidate_catalog,expected_catalog),
                                   ("bibliografía",candidate_bib,expected_bib)]:
        if current!=expected:
            fail(f"{label}: el maestro no coincide byte a byte con el candidato reproducido")

def validate_tables(decisions, pilot_delta, source_delta, preflight, repo: Path) -> None:
    expected_keys=set(construir.DECISION_OUTCOMES)
    keys=[r["identidad_historica"] for r in decisions]
    if len(keys)!=16 or len(set(keys))!=16 or set(keys)!=expected_keys:
        fail("decisiones.csv debe contener exactamente 16 identidades únicas")
    by_dec={r["identidad_historica"]:r for r in decisions}
    source_ids=[r["id"] for r in source_delta]
    if len(source_ids)!=16 or len(set(source_ids))!=16 or set(source_ids)!={x[2] for x in construir.IDENTITY_MAP.values()}:
        fail("fuentes_delta.csv no tiene exactamente 16 IDs SRC únicos")
    by_src={r["id"]:r for r in source_delta}
    for key, outcome in construir.DECISION_OUTCOMES.items():
        row=by_dec[key]
        oa,doi,sid=construir.IDENTITY_MAP[key]
        required=("titulo","version_y_acceso","localizadores","evidencia_y_alcance","limite","referencia")
        if row["decision_etapa1"]!="P" or row["decision_etapa2"]!=outcome:
            fail(f"decisión de etapa no autorizada para {key}")
        if row["openalex_id"]!=oa or norm_doi(row["doi"])!=norm_doi(doi) or row["source_id"]!=sid:
            fail(f"identidad, DOI o fuente sustituida para {key}")
        if any(not row[x].strip() for x in required):
            fail(f"evidencia/localizador incompleto para {key}")
        s=by_src[sid]
        if norm_doi(s["doi"])!=norm_doi(doi) or not s["url"].strip() or key not in s["notes"]:
            fail(f"referencia primaria o correspondencia de fuente incorrecta para {key}")
        status="Incluida etapa 2" if outcome=="I" else "Excluida etapa 2 (E2)"
        if s["status"]!=status:
            fail(f"estado del catálogo incorrecto para {key}")
    if sum(r["decision_etapa2"]=="I" for r in decisions)!=15 or sum(r["decision_etapa2"]=="E2" for r in decisions)!=1:
        fail("el bloque debe tener 15 I parciales y una E2")
    pilot_keys=[r["id"] for r in pilot_delta]
    expected_pilot=expected_keys-{"W4381888725"}
    if len(pilot_keys)!=15 or len(set(pilot_keys))!=15 or set(pilot_keys)!=expected_pilot:
        fail("piloto_delta.csv debe agregar las 15 identidades nuevas, sin duplicar Witt")
    by_pilot={r["id"]:r for r in pilot_delta}
    if any(r["etapa1"]!="P" or r["etapa2"]!=construir.DECISION_OUTCOMES[r["id"]] or r["pendiente"] or r["duplicado_de"] for r in pilot_delta):
        fail("etapa 1, etapa 2, P/A/D o campos de duplicado incorrectos")
    for r in pilot_delta:
        if not r["motivo"].strip() or not r["motivo_etapa2"].strip():
            fail(f"motivo de piloto incompleto para {r['id']}")
        d=by_dec[r["id"]]
        if d["localizadores"] not in r["motivo_etapa2"]:
            fail(f"el piloto pierde localizador de {r['id']}")
    # Preflight must match the fixed saldo and exact base, and prove no exact collision.
    pkeys=[r["identidad"] for r in preflight]
    if len(pkeys)!=15 or len(set(pkeys))!=15 or set(pkeys)!=expected_pilot:
        fail("preflight no contiene las 15 altas nuevas exactas")
    base_pilot=list(csv.DictReader(__import__("io").StringIO(construir.git_bytes(repo,f"{construir.BASE}:{construir.PILOT}").decode("utf-8-sig"))))
    base_pilot_ids={r["id"] for r in base_pilot}
    base_catalog=list(csv.DictReader(__import__("io").StringIO(construir.git_bytes(repo,f"{construir.BASE}:{construir.CATALOG}").decode("utf-8-sig"))))
    base_dois={norm_doi(r["doi"]) for r in base_catalog if r.get("doi")}
    saldo_path=repo/"registro-investigacion/replicacion/fase-1-roles/frontera7f-admin304-20261225/saldo-historico-1749.csv"
    saldo={r["identidad"]:r for r in csv.DictReader(saldo_path.open(encoding="utf-8-sig",newline=""))}
    by_pre={r["identidad"]:r for r in preflight}
    for key in expected_pilot:
        pr=by_pre[key];d=by_dec[key];oa,doi,sid=construir.IDENTITY_MAP[key]
        hist=saldo.get(key)
        expected_category = "OTRAS" if key in {"SRC-S-0196", "SRC-S-0246"} else "MATRIZ"
        if not hist or pr["categoria"]!=expected_category or hist["categoria_documental"]!=expected_category or pr["estado_saldo"]!=hist["decision_origen_inventario"]:
            fail(f"categoría o estado histórico del saldo discrepante para {key}")
        if pr["openalex_id"]!=oa or norm_doi(pr["doi"])!=norm_doi(doi):
            fail(f"preflight W/DOI discordante para {key}")
        if pr["base_piloto"]!="SIN_FILA" or key in base_pilot_ids:
            fail(f"la identidad {key} ya tiene fila en la base")
        alias_status="EXISTE" if oa and oa in base_pilot_ids else ("SIN_FILA" if oa else "")
        if pr["alias_en_piloto"]!=alias_status:
            fail(f"estado de alias W en piloto base incorrecto para {key}")
        doi_status="EXISTE" if doi and norm_doi(doi) in base_dois else ("SIN_FILA" if doi else "SIN_DOI")
        if pr["doi_catalogo"]!=doi_status or doi_status=="EXISTE":
            fail(f"DOI duplicado o estado de catálogo incorrecto para {key}")
    srcdoi=[norm_doi(r["doi"]) for r in source_delta if r["doi"]]
    if len(srcdoi)!=len(set(srcdoi)):
        fail("hay DOI duplicado dentro del delta")
    if any(x in base_dois for x in srcdoi):
        fail("un DOI del delta ya está en el catálogo base")
    # Reprint/manifestation traps must remain explicit and separate.
    if by_pre["SRC-S-0282"]["openalex_id"] or by_pre["SRC-S-0282"]["w_relacionado_sin_colapsar"]!="W101632592":
        fail("la reimpresión SRC-S-0282 debe conservar W101632592 como relación no colapsada")
    if by_pre["SRC-S-0314"]["openalex_id"]:
        fail("no se debe inventar un OpenAlex ID para SRC-S-0314")
    if by_pre["SRC-S-0136"]["openalex_id"]!="W7215567094":
        fail("alias W de SRC-S-0136 debe quedar explícito y sin sustituir identidad")
    # Two exact outcomes from the earlier package remain P in stage 1 and distinct.
    if by_pilot["SRC-S-0246"]["etapa2"]!="E2" or by_pilot["SRC-S-0196"]["etapa2"]!="I":
        fail("dictámenes del paquete precedente cambiados")

def check_transition(base_pilot: bytes, transition: dict) -> bytes:
    before=json.loads(transition["base_row_json"]);after=json.loads(transition["candidate_row_json"])
    if before["id"]!="W4381888725" or after["id"]!=before["id"]:
        fail("transición de fila incorrecta")
    allowed={"fecha","etapa2","pendiente","motivo_etapa2"}
    if any(before[k]!=after[k] for k in before if k not in allowed):
        fail("la transición altera campos históricos no permitidos")
    if (before["etapa1"],before["etapa2"],after["etapa1"],after["etapa2"],after["pendiente"])!=("P","A","P","I",""):
        fail("la transición debe ser P/A→P/I y vaciar el pendiente")
    return construir.replace_exact_csv_row(base_pilot,transition["id"],before,after)

def pdf_text_first_page(path: Path) -> str:
    p=subprocess.run(["pdftotext","-f","1","-l","1","-layout",str(path),"-"],capture_output=True,text=True,check=True)
    return p.stdout

def check_public_assets(repo: Path, check_git: bool = True) -> None:
    expected=set(construir.PUBLIC_FILES)
    if set(construir.PUBLIC_FILES)!=expected or set(construir.PUBLIC_FILE_SHA256)!=expected:
        fail("conjunto de originales públicos no es explícito")
    # This is the same fixed-hash gate called by the constructor before it writes manifests.
    construir.validate_public_file_bytes(repo)
    for rel,license_note in construir.PUBLIC_FILES.items():
        data=(repo/rel).read_bytes()
        if not data or len(data)<1000:
            fail(f"original público ausente o truncado: {rel}")
        if "CC BY 4.0" not in license_note:
            fail(f"licencia no redistribuible o ambigua en {rel}")
        if hashlib.sha256(data).hexdigest()!=construir.PUBLIC_FILE_SHA256[rel]:
            fail(f"bytes distintos de la copia pública fijada {rel}")
        text=pdf_text_first_page(repo/rel)
        if "Creative Commons License Attribution 4.0 International (CC BY 4.0)" not in text:
            fail(f"licencia CC BY 4.0 no visible en primera página de {rel}")
    if check_git:
        paths=subprocess.check_output(["git","-C",str(repo),"status","--porcelain"],text=True).splitlines()
        if any("ref/priv/" in p for p in paths):
            fail("hay rutas de custodia privada expuestas en el estado del repositorio")

def verify(repo: Path) -> None:
    vals=construir.expected(repo)
    base_pilot,base_catalog,base_bib,candidate_pilot,candidate_catalog,candidate_bib,pilot_delta,source_delta,transitioned=vals
    bib_delta=(PACKAGE/"referencias_delta.bib").read_bytes()
    validate_bibliography(base_bib,bib_delta,source_delta)
    decisions=construir.read_rows(PACKAGE/"decisiones.csv")
    preflight=construir.read_rows(PACKAGE/"preflight.csv")
    validate_tables(decisions,pilot_delta,source_delta,preflight,repo)
    transition=construir.read_rows(PACKAGE/"transiciones.csv")[0]
    if check_transition(base_pilot,transition)!=transitioned:
        fail("la transformación de Witt no reproduce el candidato")
    validate_candidate_masters((repo/construir.PILOT).read_bytes(),
                               (repo/construir.CATALOG).read_bytes(),
                               (repo/construir.BIB).read_bytes(),
                               candidate_pilot,candidate_catalog,candidate_bib)
    pilot=list(csv.DictReader((repo/construir.PILOT).open(encoding="utf-8-sig",newline="")))
    catalog=list(csv.DictReader((repo/construir.CATALOG).open(encoding="utf-8-sig",newline="")))
    if (len(pilot),len(catalog))!=(723,289): fail("conteo candidato piloto/fuentes incorrecto")
    if sum(r["etapa2"]=="I" for r in pilot)!=193 or sum(r["etapa2"]=="E2" for r in pilot)!=17: fail("conteos candidatos de etapa 2 incorrectos")
    if sum(r["etapa2"]=="A" for r in pilot)!=12: fail("la transición Witt debe cerrar una A histórica, conservando las otras 12")
    manifest=json.loads((PACKAGE/"manifest.json").read_text(encoding="utf-8"))
    if manifest["base_commit"]!=construir.BASE or manifest["decisions"]!={r["identidad_historica"]:r["decision_etapa2"] for r in decisions}:
        fail("manifest no corresponde al delta")
    if manifest["candidate_historical_definitive"]!=671 or manifest["candidate_historical_pending"]!=1675:
        fail("saldo histórico proyectado incorrecto")
    expected_bib_keys=sorted(r["id"].replace("-","") for r in source_delta)
    if manifest.get("bibliography_entry_count")!=16 or manifest.get("bibliography_keys")!=expected_bib_keys:
        fail("manifest no acredita una referencia única por cada fuente")
    expected_public={p:{"license":construir.PUBLIC_FILES[p],"sha256":construir.PUBLIC_FILE_SHA256[p]} for p in sorted(construir.PUBLIC_FILES)}
    if manifest.get("public_cc_by_files")!=expected_public:
        fail("manifest no conserva las huellas históricas fijas de los originales CC BY")
    if any("ref/priv" in x or "libfile_" in x or "sha256" in x.lower() and x not in manifest.get("public_cc_by_files",{}) for x in manifest.get("public_cc_by_files",{})):
        fail("manifest expone custodia privada")
    check_public_assets(repo)
    # Negative controls; no output mutation touches real masters.
    def expect_failure(label, fn):
        try: fn()
        except (ValueError,KeyError,IndexError,AssertionError): print("NEG OK:",label); return
        fail("negativo no detectó: "+label)
    expect_failure("omisión de decisión",lambda:validate_tables(decisions[:-1],pilot_delta,source_delta,preflight,repo))
    bad=list(decisions);bad[5]=dict(bad[5],identidad_historica="W7215567094")
    expect_failure("sustitución de SRC por W",lambda:validate_tables(bad,pilot_delta,source_delta,preflight,repo))
    badp=[dict(x) for x in pilot_delta];badp[0]["etapa1"]="I"
    expect_failure("promoción de etapa 1",lambda:validate_tables(decisions,badp,source_delta,preflight,repo))
    bads=[dict(x) for x in source_delta];bads[0]["doi"]="10.0000/wrong"
    expect_failure("DOI sustituto",lambda:validate_tables(decisions,pilot_delta,bads,preflight,repo))
    badp=[dict(x) for x in pilot_delta];badp[0]["motivo_etapa2"]=""
    expect_failure("localizador/evidencia ausente",lambda:validate_tables(decisions,badp,source_delta,preflight,repo))
    expect_failure("clave BibTeX omitida",lambda:validate_bibliography(base_bib,bib_delta[:bib_delta.rfind(b"@book{SRC0306,")],source_delta))
    final_start=bib_delta.rfind(b"@book{SRC0306,")
    final_entry=bib_delta[final_start:]
    expect_failure("clave BibTeX duplicada",lambda:validate_bibliography(base_bib,bib_delta+b"\n"+final_entry,source_delta))
    expect_failure("truncado del sufijo validado por integridad del maestro",lambda:validate_candidate_masters(candidate_pilot[:-100],candidate_catalog,candidate_bib,candidate_pilot,candidate_catalog,candidate_bib))
    changed_candidate=candidate_pilot.replace(b"Social Goodness",b"Altered Goodness",1)
    if changed_candidate==candidate_pilot:
        fail("no se encontró el texto de Witt para el negativo histórico")
    expect_failure("alteración de fila histórica validada por integridad del maestro",lambda:validate_candidate_masters(changed_candidate,candidate_catalog,candidate_bib,candidate_pilot,candidate_catalog,candidate_bib))
    wrong=json.loads(transition["base_row_json"]);wrong["responsable"]="otro"
    expect_failure("snapshot de transición sustituido",lambda:construir.replace_exact_csv_row(base_pilot,transition["id"],wrong,json.loads(transition["candidate_row_json"])))
    # Corrupt a disposable tree copy and pass it through the real builder/verifier hash gate.
    with tempfile.TemporaryDirectory(prefix="e05-public-negative-") as temp:
        temp_root=Path(temp)
        for rel in construir.PUBLIC_FILES:
            target=temp_root/rel
            target.parent.mkdir(parents=True,exist_ok=True)
            shutil.copyfile(repo/rel,target)
        rel=next(iter(construir.PUBLIC_FILES))
        target=temp_root/rel
        target.write_bytes(target.read_bytes()+b"x")
        expect_failure("constructor rechaza original CC BY divergente antes de generar",lambda:construir.validate_public_file_bytes(temp_root))
        expect_failure("verificador rechaza original CC BY divergente en copia temporal",lambda:check_public_assets(temp_root,check_git=False))
    print("OK: 16 decisiones y referencias BibTeX únicas; 15 altas; transición preservada; 723 filas, 289 fuentes, 193 I, 17 E2; 671/2346 definitivas, 1675 pendientes.")

if __name__=="__main__":
    verify(construir.root())
