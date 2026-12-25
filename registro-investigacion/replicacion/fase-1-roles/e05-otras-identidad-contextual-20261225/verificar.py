#!/usr/bin/env python3
"""Verifica el bloque E-05 de identidad y roles contextuales sin red ni PDF."""
from __future__ import annotations

import argparse
import csv
import hashlib
import io
import json
import subprocess
from pathlib import Path

BASE = "0610fe5ca7f977aaea6efc901eb3217c30bc019d"
PILOT = "registro-investigacion/piloto.csv"
SOURCES = "02-bibliografia/fuentes.csv"
SALDO = "registro-investigacion/replicacion/fase-1-roles/saldo309-cotejo-editorial-20261225/saldo-historico-1749.csv"
PKG = Path(__file__).resolve().parent
EXPECTED_PILOT = {
    "SRC-S-0681": ("P", "I", "SRC-0276", "§1, pp. 189–194; §§2.2–2.3, pp. 195–196"),
    "W1551910683": ("P", "I", "SRC-0277", "pp. 262–263; p. 265; pp. 267–270"),
    "W2927031970": ("P", "I", "SRC-0278", "§3.2.1, p. 101; Fig. 3, p. 111"),
}
EXPECTED_SOURCES = {
    "SRC-0276": ("Benito Müller", "1997", "Identity and Ontology", "10.1111/j.1746-8361.1997.tb00029.x"),
    "SRC-0277": ("Joseph Naimo", "2011", "Ontology that Matters: Binding Relations", ""),
    "SRC-0278": ("Guido van Capelleveen; Chintan Amrit; Devrim Murat Yazan; Henk Zijm", "2019", "The recommender canvas: A model for developing and documenting recommender system design", "10.1016/j.eswa.2019.04.001"),
}
EXPECTED_PENDING = {"SRC-S-0246", "W2912402120"}


def rows(data: bytes) -> list[dict[str, str]]:
    table = list(csv.reader(io.StringIO(data.decode("utf-8-sig"), newline="")))
    if not table:
        return []
    width = len(table[0])
    if any(len(row) != width for row in table):
        raise ValueError("CSV contiene una fila con ancho distinto al encabezado")
    return [dict(zip(table[0], r, strict=True)) for r in table[1:]]


def encode(rows_in: list[dict[str, str]], fields: list[str]) -> bytes:
    out = io.StringIO(newline="")
    w = csv.DictWriter(out, fieldnames=fields, lineterminator="\n")
    w.writeheader()
    w.writerows(rows_in)
    return out.getvalue().encode("utf-8")


def validate(pilot_data: bytes, source_data: bytes, pending_data: bytes, saldo_data: bytes,
             base_pilot: bytes, base_sources: bytes, package_data: dict[str, bytes]) -> list[str]:
    errors: list[str] = []
    if not pilot_data.startswith(base_pilot):
        errors.append("piloto: prefijo de main alterado")
    if not source_data.startswith(base_sources):
        errors.append("fuentes: prefijo de main alterado")
    try:
        pilot_rows = rows(pilot_data)
        source_rows = rows(source_data)
        pending_rows = rows(pending_data)
        saldo_rows = rows(saldo_data)
    except (UnicodeDecodeError, ValueError) as exc:
        return [f"CSV inválido: {exc}"]

    base_pilot_rows = rows(base_pilot)
    base_source_rows = rows(base_sources)
    if len(base_pilot_rows) != 671 or len(pilot_rows) != 674:
        errors.append("piloto: conteo base/candidato distinto de 671/674")
    if len(base_source_rows) != 260 or len(source_rows) != 263:
        errors.append("fuentes: conteo base/candidato distinto de 260/263")
    if pilot_rows[:len(base_pilot_rows)] != base_pilot_rows:
        errors.append("piloto: los registros históricos no son prefijo exacto")
    if source_rows[:len(base_source_rows)] != base_source_rows:
        errors.append("fuentes: los registros históricos no son prefijo exacto")

    tail_pilot = pilot_rows[len(base_pilot_rows):]
    tail_sources = source_rows[len(base_source_rows):]
    if len(tail_pilot) != 3 or {r.get("id") for r in tail_pilot} != set(EXPECTED_PILOT):
        errors.append("piloto: conjunto de identidades nuevas distinto")
    if len(tail_sources) != 3 or {r.get("id") for r in tail_sources} != set(EXPECTED_SOURCES):
        errors.append("fuentes: conjunto de SRC nuevos distinto")
    for row in tail_pilot:
        expected = EXPECTED_PILOT.get(row.get("id", ""))
        if expected is None:
            continue
        e1, e2, source_id, locator = expected
        if row.get("etapa1") != e1 or row.get("etapa2") != e2:
            errors.append(f"piloto: etapa incorrecta para {row['id']}")
        if source_id not in row.get("motivo_etapa2", "") or locator not in row.get("motivo_etapa2", ""):
            errors.append(f"piloto: fuente/localizador incorrecto para {row['id']}")
        if row.get("duplicado_de", ""):
            errors.append(f"piloto: duplicado no justificado para {row['id']}")
    all_pilot_ids = [r.get("id", "") for r in pilot_rows]
    if len(all_pilot_ids) != len(set(all_pilot_ids)):
        errors.append("piloto: hay identificadores duplicados")

    source_by_id = {r.get("id", ""): r for r in tail_sources}
    for source_id, expected in EXPECTED_SOURCES.items():
        row = source_by_id.get(source_id)
        if row is None:
            errors.append(f"fuentes: falta {source_id}")
            continue
        author, year, title, doi = expected
        for key, value in (("authors", author), ("year", year), ("title", title), ("doi", doi)):
            if row.get(key) != value:
                errors.append(f"fuentes: {key} incorrecto para {source_id}")
        if row.get("status") != "Incluida etapa 2":
            errors.append(f"fuentes: estado incorrecto para {source_id}")
    source_ids = [r.get("id", "") for r in source_rows]
    if len(source_ids) != len(set(source_ids)):
        errors.append("fuentes: ID bibliográfico duplicado")
    norm_dois = [r.get("doi", "").strip().lower().removeprefix("https://doi.org/") for r in source_rows if r.get("doi", "").strip()]
    if len(norm_dois) != len(set(norm_dois)):
        errors.append("fuentes: DOI duplicado")

    saldo_by_id = {r.get("identidad", ""): r for r in saldo_rows}
    expected_origins = {
        "SRC-S-0681": ("OTRAS", "P"),
        "SRC-S-0808": ("OTRAS", "P"),
        "W2927031970": ("MATRIZ", "P_PENDIENTE"),
        "SRC-S-0246": ("OTRAS", "P"),
        "W2912402120": ("MATRIZ", "P_PENDIENTE"),
    }
    for identity, (category, decision) in expected_origins.items():
        row = saldo_by_id.get(identity)
        if row is None or row.get("categoria_documental") != category or row.get("decision_origen_inventario") != decision:
            errors.append(f"saldo: origen/categoría incorrectos para {identity}")
    if {r.get("identidad_historica", "") for r in pending_rows} != EXPECTED_PENDING or len(pending_rows) != 2:
        errors.append("pendientes: conjunto distinto de dos casos conservados")
    if any(r.get("disposicion_de_este_bloque") != "P conservada" for r in pending_rows):
        errors.append("pendientes: un caso P fue cambiado")

    manifest = json.loads(package_data["manifest.json"].decode("utf-8"))
    if manifest.get("base_commit") != BASE or manifest.get("historical_cohort_size") != 2346:
        errors.append("manifest: base o denominador incorrecto")
    if manifest.get("pilot") != {"before_rows": 671, "after_rows": 674} or manifest.get("sources") != {"before_rows": 260, "after_rows": 263}:
        errors.append("manifest: conteos de piloto o fuentes incorrectos")
    if manifest.get("new_decisions") != {"I_partial_stage2": 3, "stage1_P_preserved": 3}:
        errors.append("manifest: categorías candidatas incorrectas")
    if manifest.get("candidate_global_balance", {}).get("after_definitive") != 621 or manifest.get("candidate_global_balance", {}).get("pending_after") != 1725:
        errors.append("manifest: balance global candidato incorrecto")
    if manifest.get("receipt_scope") != {
        "base_terminal": 160,
        "base_inclusion_denominator": 166,
        "candidate_inclusion_denominator": 169,
        "candidate_terminal": 160,
        "candidate_unresolved": 9,
        "note": "No hubo nuevas consultas. Müller carece de W exacto; la identidad sigue en el denominador candidato sin inferir cero."
    }:
        errors.append("manifest: denominador/cobertura candidata de recibos incorrectos")
    if sorted(manifest.get("identities", [])) != sorted(EXPECTED_PILOT):
        errors.append("manifest: identidades nuevas incorrectas")

    required_files = {"README.md", "decisiones.csv", "pendientes.csv", "manifest.json", "verificar.py", "SHA256SUMS"}
    if not required_files.issubset(package_data):
        errors.append("paquete: falta un archivo requerido")
    for name, data in package_data.items():
        lower = name.lower()
        if lower.endswith((".pdf", ".zip")):
            errors.append(f"paquete: contiene binario no publicable {name}")
        private_marker = b"lib" + b"file_"
        if private_marker in data.lower():
            errors.append(f"paquete: expone identificador o ruta privada en {name}")
    return errors


def verify(repo: Path) -> list[str]:
    try:
        base_pilot = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT}"])
        base_sources = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{SOURCES}"])
    except subprocess.CalledProcessError:
        return ["no se pudo leer el commit base fijado"]
    package_data = {p.name: p.read_bytes() for p in PKG.iterdir() if p.is_file()}
    return validate((repo/PILOT).read_bytes(), (repo/SOURCES).read_bytes(),
                    (PKG/"pendientes.csv").read_bytes(), (repo/SALDO).read_bytes(),
                    base_pilot, base_sources, package_data)


def self_test(repo: Path) -> list[str]:
    base_pilot = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{PILOT}"])
    base_sources = subprocess.check_output(["git", "-C", str(repo), "show", f"{BASE}:{SOURCES}"])
    good_pilot = (repo/PILOT).read_bytes()
    good_sources = (repo/SOURCES).read_bytes()
    pending = (PKG/"pendientes.csv").read_bytes()
    saldo = (repo/SALDO).read_bytes()
    pdata = {p.name:p.read_bytes() for p in PKG.iterdir() if p.is_file()}
    p_rows = rows(good_pilot)
    s_rows = rows(good_sources)
    p_fields = list(p_rows[0])
    s_fields = list(s_rows[0])

    base_p_count = len(rows(base_pilot))
    base_s_count = len(rows(base_sources))
    def encode_tail(tail: list[dict[str, str]], fields: list[str]) -> bytes:
        out=io.StringIO(newline="")
        w=csv.DictWriter(out,fieldnames=fields,lineterminator="\n")
        w.writerows(tail)
        return out.getvalue().encode("utf-8")
    def changed_p(fn) -> bytes:
        q = [dict(r) for r in p_rows[base_p_count:]]
        fn(q)
        return base_pilot + encode_tail(q, p_fields)
    def changed_s(fn) -> bytes:
        q = [dict(r) for r in s_rows[base_s_count:]]
        fn(q)
        return base_sources + encode_tail(q, s_fields)
    def reject(label: str, p: bytes = good_pilot, s: bytes = good_sources, pend: bytes = pending,
               package: dict[str, bytes] = pdata) -> str | None:
        errs = validate(p,s,pend,saldo,base_pilot,base_sources,package)
        if not errs:
            return f"negativo no detectado: {label}"
        return None
    errors=[]
    candidate_ids=set(EXPECTED_PILOT)
    for label, mutate in [
        ("omisión", lambda q: q.__delitem__(next(i for i,r in enumerate(q) if r['id'] in candidate_ids))),
        ("duplicación", lambda q: q.append(dict(next(r for r in q if r['id']=='SRC-S-0681')))),
        ("sustitución de identidad", lambda q: next(r for r in q if r['id']=='W1551910683').update(id='W0000000000')),
        ("cambio de etapa", lambda q: next(r for r in q if r['id']=='W2927031970').update(etapa2='E1')),
        ("localizador sustituido", lambda q: next(r for r in q if r['id']=='SRC-S-0681').update(motivo_etapa2='SRC-0276; localizador falso')),
    ]:
        err=reject(label,p=changed_p(mutate))
        if err: errors.append(err)
    err=reject("DOI sustituido",s=changed_s(lambda q: next(r for r in q if r['id']=='SRC-0276').update(doi='10.0000/sustituido')))
    if err: errors.append(err)
    err=reject("fuente omitida",s=changed_s(lambda q: q.__delitem__(next(i for i,r in enumerate(q) if r['id']=='SRC-0277'))))
    if err: errors.append(err)
    pending_rows=rows(pending)
    pend_fields=list(pending_rows[0])
    altered=[dict(r) for r in pending_rows]
    altered[0]['disposicion_de_este_bloque']='I'
    err=reject("pendiente promovido",pend=encode(altered,pend_fields))
    if err: errors.append(err)
    err=reject("prefijo truncado",p=good_pilot[1:])
    if err: errors.append(err)
    wrong_receipt= dict(pdata)
    manifest=json.loads(pdata["manifest.json"].decode("utf-8"))
    manifest["receipt_scope"]["candidate_inclusion_denominator"]=166
    wrong_receipt["manifest.json"]=(json.dumps(manifest,ensure_ascii=False,indent=2)+"\n").encode("utf-8")
    err=reject("denominador candidato de recibos sustituido",package=wrong_receipt)
    if err: errors.append(err)
    return errors


def main() -> int:
    parser=argparse.ArgumentParser()
    parser.add_argument("--repo",type=Path,default=Path.cwd())
    parser.add_argument("--self-test",action="store_true")
    args=parser.parse_args()
    errors=verify(args.repo.resolve())
    if errors:
        print("FALLO"); print("\n".join(f"- {e}" for e in errors)); return 1
    print("OK: 3 identidades I parciales, 2 P conservadas, prefijos y trazabilidad exactos")
    if args.self_test:
        negatives=self_test(args.repo.resolve())
        if negatives:
            print("FALLO en controles negativos"); print("\n".join(f"- {e}" for e in negatives)); return 1
        print("OK: 10 controles negativos")
    return 0

if __name__ == "__main__":
    raise SystemExit(main())
