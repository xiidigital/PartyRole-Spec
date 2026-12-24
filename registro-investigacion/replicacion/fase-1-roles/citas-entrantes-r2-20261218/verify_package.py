#!/usr/bin/env python3
"""Validador offline de la segunda tanda; no hace consultas de red."""
from pathlib import Path
import csv, hashlib, json, collections, re, sys
ROOT=Path(__file__).resolve().parent

def fail(msg):
    raise SystemExit(f"ERROR: {msg}")

def rows_csv(path):
    with path.open(encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))

# Integridad de todos los artefactos que SHA256SUMS declara.
manifest_path=ROOT/"SHA256SUMS"
if not manifest_path.is_file(): fail("falta SHA256SUMS")
listed={}
for line in manifest_path.read_text(encoding="utf-8").splitlines():
    if not line.strip(): continue
    m=re.fullmatch(r"([0-9a-f]{64})  ([A-Za-z0-9._-]+)",line)
    if not m: fail("formato de SHA256SUMS inválido")
    sha,name=m.groups()
    p=ROOT/name
    if not p.is_file(): fail(f"falta archivo listado: {name}")
    actual=hashlib.sha256(p.read_bytes()).hexdigest()
    if actual != sha: fail(f"hash distinto: {name}")
    listed[name]=sha
actual_files={p.name for p in ROOT.iterdir() if p.is_file() and p.name!="SHA256SUMS"}
if set(listed)!=actual_files: fail(f"inventario de archivos difiere: faltan={sorted(actual_files-set(listed))}; extra={sorted(set(listed)-actual_files)}")
if any(p.suffix.lower()==".pdf" for p in ROOT.iterdir() if p.is_file()): fail("se encontró PDF")

manifest=json.loads((ROOT/"seed_cites_manifest.json").read_text(encoding="utf-8"))
seeds=manifest.get("seeds",[])
expected_seed_ids={"SRC-0001":"W2038429440","SRC-0002":"W7250647378","SRC-0003":"W3135634956"}
if len(seeds)!=3: fail("deben existir exactamente tres registros de semilla")
seed_rows={s.get("src"):s for s in seeds}
if set(seed_rows)!=set(expected_seed_ids): fail("IDs SRC inesperados")
for src,expected in expected_seed_ids.items():
    s=seed_rows[src]
    if s.get("identity_record",{}).get("openalex_id")!=expected: fail(f"identidad de {src} no coincide")
    if s.get("opaque_cursor_values_persisted") is not False: fail(f"estado de cursor opaco de {src} no es explícitamente false")
    if not s.get("identity_verified"): fail(f"identidad no verificada: {src}")

pairs=[]
for n,line in enumerate((ROOT/"citing_pairs.jsonl").read_text(encoding="utf-8").splitlines(),1):
    try: row=json.loads(line)
    except json.JSONDecodeError as e: fail(f"JSONL inválido en línea {n}: {e}")
    pairs.append(row)
pair_keys=[(p.get("src"),p.get("seed_id"),p.get("citing_work",{}).get("openalex_id")) for p in pairs]
work_ids={x[2] for x in pair_keys}
if len(pairs)!=467 or len(set(pair_keys))!=467: fail("los 467 pares no son únicos")
if len(work_ids)!=467: fail("esperadas 467 obras únicas en R2")
if collections.Counter(p["src"] for p in pairs)!={"SRC-0001":459,"SRC-0003":8}: fail("recuento por semilla distinto")
if any(p["seed_id"]!=expected_seed_ids[p["src"]] for p in pairs): fail("par ligado a ID de semilla inesperado")

cross=rows_csv(ROOT/"crosswalk-181.csv")
cross_ids=[r["citing_openalex_id"] for r in cross]
if len(cross)!=43 or len(set(cross_ids))!=43: fail("cruce con R1 debe contener 43 IDs únicos")
if not set(cross_ids)<=work_ids: fail("algún ID del cruce no está en R2")

b1=rows_csv(ROOT/"screening-batch-01.csv")
b1_ids=[r["openalex_id"] for r in b1]
if len(b1)!=30 or len(set(b1_ids))!=30: fail("B1 debe contener 30 prioridades únicas")

canonical=[]
expected_sizes=[60,60,60,60,60,60,34]
for batch,size in zip(range(2,9),expected_sizes):
    rows=rows_csv(ROOT/f"screening-batch-{batch:02}.csv")
    if len(rows)!=size: fail(f"tamaño inesperado B{batch}")
    canonical.extend(rows)
ordinals=[int(r["canonical_ordinal"]) for r in canonical]
if len(canonical)!=394 or ordinals!=list(range(1,395)): fail("ordinales B2–B8 no son el rango único 1–394")
canonical_ids=[r["openalex_id"] for r in canonical]
if len(set(canonical_ids))!=394: fail("B2–B8 contiene IDs repetidos")
if set(canonical_ids)&set(b1_ids): fail("B1 se solapa con el cribado ordinal")
if set(canonical_ids)&set(cross_ids): fail("el cribado ordinal incluye una coincidencia con R1")
if set(b1_ids)&set(cross_ids): fail("B1 se solapa con cruce R1")
if work_ids != (set(canonical_ids)|set(b1_ids)|set(cross_ids)): fail("B1 + B2–B8 + cruce no particionan R2")
labels=collections.Counter(r["decision_stage1"] for r in canonical)
if labels!={"P":391,"E1":3}: fail(f"conteos de etapa 1 inesperados: {dict(labels)}")
if labels.get("A",0)!=0: fail("A debe reservarse para acceso pendiente; no hay intentos de acceso registrados en B2–B8")
if any(r["decision_stage1"]=="A" for r in canonical): fail("A debe reservarse para acceso pendiente; no hay intentos de acceso registrados en B2–B8")
if any(r["decision_stage1"]=="P" and r["formal_inclusion"]!="not decided" for r in canonical): fail("P no debe convertirse en inclusión formal")
for ordinal in ("60","310","379"):
    candidate=[r for r in canonical if r.get("canonical_ordinal")==ordinal]
    if len(candidate)!=1 or candidate[0]["decision_stage1"]!="P": fail(f"ordinal {ordinal} debe permanecer P mientras haya duda de pertinencia")
row150=[r for r in canonical if r.get("canonical_ordinal")=="150"]
row178=[r for r in canonical if r.get("canonical_ordinal")=="178"]
if len(row150)!=1 or len(row178)!=1: fail("faltan filas para cotejar la posible duplicidad 150/178")
row150,row178=row150[0],row178[0]
if row150["decision_stage1"]!="P" or row178["decision_stage1"]!="P" or row178["duplicate_of"]: fail("la posible duplicidad 150/178 debe seguir abierta sin descartar ni fusionar evidencia")
normalize=lambda value: re.sub(r"[^a-z0-9]+", "", value.casefold())
if not (normalize(row150["title"])==normalize(row178["title"]) and row150["authors"].split(";")[0].strip()==row178["authors"].split(";")[0].strip() and row150["year"]==row178["year"]): fail("la comparación provisional 150/178 cambió; requiere revisión humana")
loving=[r for r in canonical if r.get("canonical_ordinal")=="393"]
if len(loving)!=1: fail("falta la fila ordinal 393")
loving=loving[0]
if loving["doi"].lower()!="10.2139/ssrn.5370895" or loving["openalex_id"]!="W4412739891" or loving["decision_stage1"]!="P": fail("identidad/decisión de A Path to Loving inesperada")
if "official SSRN abstract reviewed" not in loving["text_level"] or "abstract_id=5370895" not in loving["text_level"]: fail("nivel de evidencia del resumen SSRN no registrado")
if "BFO" not in loving["reason"] or "parties y roles" not in loving["reason"]: fail("razón de A Path to Loving no registra mecanismo y límite")
if any(r.get("formal_inclusion")!="not decided" for r in canonical): fail("B2–B8 no debe adjudicar inclusión formal")
if any(r.get("formal_inclusion")!="no decidida" for r in b1): fail("B1 no debe adjudicar inclusión formal")

prior=json.loads((ROOT/"prior-round-summary.json").read_text(encoding="utf-8"))
if prior.get("source_pr")!=181 or prior.get("source_merge_commit")!="12155fd4f7fa385188fa05d01e09eb8a8ab04c5c": fail("referencia a R1 no coincide")
if prior.get("seed_to_citing_pairs")!=167 or prior.get("unique_citing_work_ids")!=163 or prior.get("overlap_work_ids_with_r2")!=43: fail("resumen R1 no coincide con base verificada")
if len(pairs)+prior["seed_to_citing_pairs"]!=634: fail("agregado de pares no cuadra")
if prior["unique_citing_work_ids"]+len(work_ids)-len(cross_ids)!=587: fail("agregado de obras únicas no cuadra")

result={"status":"ok","r2_pairs":len(pairs),"r2_unique_work_ids":len(work_ids),"r2_by_seed":{"SRC-0001":459,"SRC-0002":0,"SRC-0003":8},"r1_overlap_work_ids":len(cross_ids),"B1_priorities_separate":len(b1),"B2_B8_ordinal_screening":len(canonical),"B2_B8_stage1":dict(sorted(labels.items())),"B2_B8_formal_inclusions":0,"accumulated_seed_to_work_pairs":634,"accumulated_unique_work_ids":587,"screening_is_not_final_selection":True}
print(json.dumps(result,ensure_ascii=False,sort_keys=True,separators=(",",":")))
