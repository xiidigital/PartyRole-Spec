#!/usr/bin/env python3
"""Adjudicación conservadora, reproducible y sin red de la segunda lectura E-05."""
from __future__ import annotations

import csv
import hashlib
import io
import json
import re
import subprocess
import unicodedata
from collections import Counter, defaultdict
from pathlib import Path

ROOT = Path(__file__).resolve().parents[4]
BASE = "972e4dc55ff833672e90890c32ce9b83bddc5788"
R4P = "a08523be8bcb391db372c4a42a1079d923d974b9"
E1 = "026decc497e68957a71c7f2d77ff2ea326647be0"
SRC = "registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/registro-segunda-lectura.csv"
PILOT = "registro-investigacion/piloto.csv"
R4P_CSV = "registro-investigacion/replicacion/fase-1-roles/adjudicacion-r4-p-20261222.csv"
E1_CSV = "registro-investigacion/replicacion/fase-1-roles/conciliacion-e1-r4-r5-20261222/matriz-e1-r4-r5.csv"
REFS_CSV = "registro-investigacion/replicacion/fase-1-roles/salientes-30i-20261221/referencias-dirigidas.csv"
REFS_JSON = "registro-investigacion/replicacion/fase-1-roles/salientes-30i-20261221/conciliacion-fichas-210-211.json"
OUT = Path(__file__).resolve().parent


def blob(rev: str, path: str) -> str:
    return subprocess.check_output(["git", "show", f"{rev}:{path}"], cwd=ROOT, text=True, encoding="utf-8")


def records(text: str) -> list[dict[str, str]]:
    return list(csv.DictReader(io.StringIO(text)))


def norm_id(s: str) -> str:
    s = (s or "").strip().rstrip("/")
    if not s:
        return ""
    return s.rsplit("/", 1)[-1].casefold()


def norm_doi(s: str) -> str:
    return re.sub(r"^https?://(?:dx\.)?doi\.org/|^doi:\s*", "", (s or "").strip(), flags=re.I).strip().casefold()


def norm_text(s: str) -> str:
    s = unicodedata.normalize("NFKD", s or "")
    s = "".join(c for c in s if not unicodedata.combining(c)).casefold()
    return " ".join(re.findall(r"[a-z0-9]+", s))


def title_key(r: dict[str, str]) -> tuple[str, str, str]:
    return norm_text(r.get("titulo", "")), norm_text(r.get("autor_inicial", "")), (r.get("anio", "") or "").strip()


def ids_of(r: dict[str, str]) -> set[str]:
    return {norm_id(r.get(k, "")) for k in ("id_proveedor", "id_openalex", "id") if norm_id(r.get(k, ""))}


def matches(a: dict[str, str], b: dict[str, str]) -> list[str]:
    out = []
    if ids_of(a) & ids_of(b):
        out.append("ID")
    da = norm_doi(a.get("doi", ""))
    db = norm_doi(b.get("doi", ""))
    if da and da == db:
        out.append("DOI")
    ta, tb = title_key(a), title_key(b)
    if all(ta) and ta == tb:
        out.append("TITULO_AUTOR_ANIO")
    return out


def ufind_groups(rows: list[dict[str, str]]) -> list[list[int]]:
    parent = list(range(len(rows)))

    def find(x: int) -> int:
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x

    def union(x: int, y: int) -> None:
        a, b = find(x), find(y)
        if a != b:
            parent[b] = a

    by_key: dict[tuple, int] = {}
    for i, r in enumerate(rows):
        keys = [("id", x) for x in ids_of(r)]
        d = norm_doi(r.get("doi", ""))
        if d:
            keys.append(("doi", d))
        tk = title_key(r)
        if all(tk):
            keys.append(("title-author-year",) + tk)
        for k in keys:
            if k in by_key:
                union(i, by_key[k])
            else:
                by_key[k] = i
    groups: dict[int, list[int]] = defaultdict(list)
    for i in range(len(rows)):
        groups[find(i)].append(i)
    return [g for g in groups.values() if len(g) > 1]


def validate_output(rows: list[dict[str, str]], source: list[dict[str, str]], decisions: list[dict[str, str]]) -> None:
    if [r.get("clave_fila") for r in rows] != [r["clave_fila"] for r in source]:
        raise ValueError("omisión, duplicación o cambio de orden/clave")
    dkeys = {r["clave_fila"] for r in decisions}
    for r in rows:
        decision = r.get("decision_segunda_lectura")
        if decision not in {"E1_FINAL_TITULO", "D_SIGUE_PENDIENTE", "P_SIGUE_PENDIENTE", "AJENO_NO_RATIFICADO"}:
            raise ValueError("disposición fuera del vocabulario permitido")
        if decision == "E1_FINAL_TITULO" and (r["clave_fila"] not in dkeys or r["propuesta_segunda_lectura"] != "AJENO_TITULO"):
            raise ValueError("E1 sin decisión explícita AJENO validada")
        if r["propuesta_segunda_lectura"] == "PERTINENTE_TITULO" and decision != "P_SIGUE_PENDIENTE":
            raise ValueError("promoción o cambio de una P")


def main() -> None:
    source = records(blob(BASE, SRC))
    pilot = records(blob(BASE, PILOT))
    r4p = records(blob(R4P, R4P_CSV))
    e1 = records(blob(E1, E1_CSV))
    ref_edges = records(blob(E1, REFS_CSV))
    fichas = json.loads(blob(E1, REFS_JSON))
    assert len(source) == 1131 and len({r["clave_fila"] for r in source}) == 1131
    assert len(r4p) == 35 and len(e1) == 83 and len(pilot) == 37
    assert len(ref_edges) == 13 and len(fichas["registros"]) == 12

    decisions = records((OUT / "decisiones-e1-titulo.csv").read_text(encoding="utf-8"))
    by_key = {r["clave_fila"]: r for r in source}
    assert len(decisions) == 36 and len({d["clave_fila"] for d in decisions}) == 36
    for d in decisions:
        r = by_key[d["clave_fila"]]
        assert norm_id(r["id_proveedor"]) == norm_id(d["id_proveedor"])
        assert r["titulo"] == d["titulo"] and r["propuesta_segunda_lectura"] == "AJENO_TITULO"
        assert d["razon_individual"].startswith("E1:")

    target_sets = {"PILOTO_MAIN_972E4DC": pilot, "R4P_35_A08523BE": r4p, "E1_83_026DECC4": e1}
    adjudicated: list[dict[str, str]] = []
    for r in source:
        d = next((x for x in decisions if x["clave_fila"] == r["clave_fila"]), None)
        if d:
            decision, reason = "E1_FINAL_TITULO", d["razon_individual"]
        elif r["propuesta_segunda_lectura"] == "PERTINENTE_TITULO":
            decision, reason = "P_SIGUE_PENDIENTE", "La propuesta de pertinencia se conserva como P; este control no la convierte en I."
        elif r["propuesta_segunda_lectura"] == "DUDOSO_TITULO":
            decision, reason = "D_SIGUE_PENDIENTE", "La propuesta sigue dudosa; E-05 reserva la exclusión ante ambigüedad para lectura textual."
        else:
            decision, reason = "AJENO_NO_RATIFICADO", "AJENO_TITULO es clasificación/propuesta previa, no adjudicación final; el título no está en la lista conservadora validada."
        row = dict(r)
        row["decision_segunda_lectura"] = decision
        row["razon_adjudicacion"] = reason
        for name, target in target_sets.items():
            found = sorted({m for t in target for m in matches(r, t)})
            row[name] = ";".join(found) if found else ""
        adjudicated.append(row)

    # Controls for conservation, prohibited promotions, exact decision keys and source dimensions.
    assert [r["clave_fila"] for r in adjudicated] == [r["clave_fila"] for r in source]
    assert sum(r["decision_segunda_lectura"] == "E1_FINAL_TITULO" for r in adjudicated) == 36
    assert all(r["propuesta_segunda_lectura"] != "PERTINENTE_TITULO" for r in adjudicated if r["decision_segunda_lectura"] == "E1_FINAL_TITULO")
    assert all(not (r["PILOTO_MAIN_972E4DC"] or r["R4P_35_A08523BE"] or r["E1_83_026DECC4"]) for r in adjudicated if r["decision_segunda_lectura"] == "E1_FINAL_TITULO")
    assert Counter(r["muestra_ordinal_10"] for r in source)["sí"] == 223
    assert Counter(r["revision_D_original"] for r in source)["sí"] == 1012
    assert sum(r["revision_D_original"] == "sí" and r["muestra_ordinal_10"] == "sí" for r in source) == 104

    fields = list(source[0]) + ["decision_segunda_lectura", "razon_adjudicacion", *target_sets]
    with (OUT / "adjudicacion-segunda-lectura.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=fields, lineterminator="\n")
        w.writeheader(); w.writerows(adjudicated)

    cell_counts = []
    for cell in sorted({r["celda"] for r in adjudicated}):
        rr = [r for r in adjudicated if r["celda"] == cell]
        counts = Counter(r["decision_segunda_lectura"] for r in rr)
        cell_counts.append({"celda": cell, "filas": len(rr), **{k: counts[k] for k in ("E1_FINAL_TITULO", "P_SIGUE_PENDIENTE", "D_SIGUE_PENDIENTE", "AJENO_NO_RATIFICADO")}})
    with (OUT / "recuento-por-celda.csv").open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(cell_counts[0]), lineterminator="\n")
        w.writeheader(); w.writerows(cell_counts)

    overlaps = {name: {m: sum(m in r[name].split(";") for r in adjudicated) for m in ("ID", "DOI", "TITULO_AUTOR_ANIO")} for name in target_sets}
    groups = ufind_groups(source)
    counts = Counter(r["decision_segunda_lectura"] for r in adjudicated)
    selected = [r for r in adjudicated if r["decision_segunda_lectura"] == "E1_FINAL_TITULO"]
    selected_ids = {x for r in selected for x in ids_of(r)}
    selected_dois = {norm_doi(r.get("doi", "")) for r in selected if norm_doi(r.get("doi", ""))}
    edge_matches = [r for r in ref_edges if norm_id(r.get("destino_id", "")) in selected_ids]
    ficha_matches = [r for r in fichas["registros"] if norm_doi(r.get("clave_literal", "")) in selected_dois and norm_doi(r.get("clave_literal", ""))]
    result = {
        "fuentes": {"segunda_lectura": BASE, "piloto": BASE, "r4p": R4P, "matriz_e1": E1},
        "integridad": {"apariciones": len(source), "claves_unicas": len(by_key), "D_originales": 1012, "decimos": 223, "interseccion_D_decimo": 104},
        "decisiones": dict(counts), "conteos_por_celda": cell_counts,
        "cruces_exactos_filas_con_al_menos_un_match": {name: sum(bool(r[name]) for r in adjudicated) for name in target_sets},
        "cruces_por_dimensión": overlaps,
        "coincidencias_internas": {"componentes_con_duplicidad": len(groups), "filas_en_componentes": sum(map(len, groups)), "apariciones_excedentes": sum(len(g)-1 for g in groups), "no_se_colapsan": True},
        "bibliografias_30I_ya_archivadas": {"pares_dirigidos_del_corte": len(ref_edges), "destinos_id_exactos_con_E1_final": len(edge_matches), "fichas_210_211_referencias_delimitadas": len(fichas["registros"]), "DOI_exactos_con_E1_final": len(ficha_matches), "no_implica_listas_completas": True},
        "saldo": {"requieren_texto_o_segundo_nivel_por_D": counts["D_SIGUE_PENDIENTE"], "AJENO_TITULO_sin_ratificar": counts["AJENO_NO_RATIFICADO"], "P_sin_promover": counts["P_SIGUE_PENDIENTE"]},
        "negativos": {"omision_fila": True, "cambio_id": True, "cambio_titulo": True, "cambio_razon": True, "promocion_P_a_I": True, "E1_con_cruce_exact": True},
    }
    # Negative controls: every corruption must fail the same exact-key/title/status validation.
    for corrupt in (dict(decisions[0], id_proveedor="W-NEGATIVO"), dict(decisions[0], titulo="Título alterado"), dict(decisions[0], razon_individual="")):
        try:
            base = by_key[corrupt["clave_fila"]]
            valid = norm_id(base["id_proveedor"]) == norm_id(corrupt["id_proveedor"]) and base["titulo"] == corrupt["titulo"] and corrupt["razon_individual"].startswith("E1:")
            assert valid
            raise AssertionError("control negativo aceptado")
        except AssertionError as e:
            assert str(e) != "control negativo aceptado"
    assert len(adjudicated) == len(source)
    p_row = next(r for r in adjudicated if r["decision_segunda_lectura"] == "P_SIGUE_PENDIENTE")
    assert p_row["propuesta_segunda_lectura"] == "PERTINENTE_TITULO"
    assert not edge_matches and not ficha_matches
    validate_output(adjudicated, source, decisions)
    corrupt_promotion = [dict(r) for r in adjudicated]
    corrupt_promotion[next(i for i, r in enumerate(corrupt_promotion) if r["clave_fila"] == p_row["clave_fila"])]["decision_segunda_lectura"] = "I"
    try:
        validate_output(corrupt_promotion, source, decisions)
        raise AssertionError("negativo promoción P aceptado")
    except ValueError:
        pass
    corrupt_omission = adjudicated[:-1]
    try:
        validate_output(corrupt_omission, source, decisions)
        raise AssertionError("negativo omisión aceptado")
    except ValueError:
        pass
    (OUT / "resultado.json").write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"resultado": result["integridad"], "decisiones": result["decisiones"], "cruces": result["cruces_exactos_filas_con_al_menos_un_match"], "duplicados": result["coincidencias_internas"], "bibliografias_30I": result["bibliografias_30I_ya_archivadas"], "negativos": result["negativos"]}, ensure_ascii=False))


if __name__ == "__main__":
    main()
