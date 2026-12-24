#!/usr/bin/env python3
"""Concilia adjudicaciones humanas por lote con las 1,708 respuestas fijadas.

Solo valida filas ya evaluadas; no infiere un dictamen desde metadatos ni llama a la red.
"""
from __future__ import annotations

import argparse
import csv
import hashlib
import json
import sys
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
SOURCE = ROOT / "respuestas-reconstruidas-1708.csv"
FRAGMENTS = [
    ROOT / f"adjudicacion-lotes-L{a:02d}-L{b:02d}.csv"
    for a, b in ((1, 5), (6, 10), (11, 14), (15, 18))
]
OUT = ROOT / "adjudicacion-propuesta-1708.csv"
MANIFEST = ROOT / "adjudicacion-propuesta-manifest.json"


def sha(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def norm_doi(value: str) -> str:
    value = (value or "").strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/", "doi:"):
        if value.startswith(prefix):
            value = value[len(prefix):]
    return value


def identity_key(row: dict[str, str]) -> tuple[str, str, str, str]:
    cohort, lot = row.get("cohorte", ""), row.get("lote", "")
    oid = (row.get("id_openalex_solicitado") or "").strip()
    doi = norm_doi(row.get("doi_esperado", ""))
    if oid:
        return cohort, lot, "oa", oid
    if doi:
        return cohort, lot, "doi", doi
    raise ValueError(f"fila sin ID/DOI: {row}")


def val(row: dict[str, str], *names: str) -> str:
    for name in names:
        if row.get(name) not in (None, ""):
            return row[name]
    return ""


def load_csv(path: Path) -> tuple[list[dict[str, str]], list[str]]:
    with path.open(encoding="utf-8-sig", newline="") as f:
        reader = csv.DictReader(f)
        if not reader.fieldnames:
            raise ValueError(f"CSV sin encabezado: {path}")
        return list(reader), list(reader.fieldnames)


def reconcile(source: list[dict[str, str]], fragments: list[list[dict[str, str]]]):
    source_map = {identity_key(r): r for r in source}
    if len(source_map) != len(source):
        raise ValueError("identidad duplicada en respuestas fijadas")
    proposed = {}
    for fragment in fragments:
        for r in fragment:
            k = identity_key(r)
            if k in proposed:
                raise ValueError(f"dictamen duplicado: {k}")
            base = source_map.get(k)
            if base is None:
                raise ValueError(f"ID/DOI sustituido o ajeno: {k}")
            if (r.get("id_openalex_solicitado") or "").strip() != (base.get("id_openalex_solicitado") or "").strip():
                raise ValueError(f"ID solicitado sustituido: {k}")
            if norm_doi(r.get("doi_esperado", "")) != norm_doi(base.get("doi_esperado", "")):
                raise ValueError(f"DOI esperado sustituido: {k}")
            expected_title = base.get("titulo_capturado", "")
            if r.get("titulo_capturado", "") != expected_title:
                raise ValueError(f"título no coincide con la identidad: {k}")
            actual = val(r, "decision_actual", "decision_origen")
            if actual != base.get("decision_actual", ""):
                raise ValueError(f"decisión de origen sustituida: {k}")
            proposal = val(r, "propuesta", "decision_propuesta")
            if proposal not in {"P", "E1"}:
                raise ValueError(f"código de decisión no permitido: {k}={proposal}")
            if proposal == "E1":
                if base.get("resumen_asignable_a_edicion") != "si":
                    raise ValueError(f"E1 sin resumen asignable exacto: {k}")
                if base.get("estado_respuesta") != "MATCHED" or base.get("http") != "200":
                    raise ValueError(f"E1 sin respuesta HTTP200 primaria exacta: {k}")
                if not base.get("sha256_resumen_utf8"):
                    raise ValueError(f"E1 sin hash de resumen: {k}")
                frag_hash = val(r, "sha256_resumen_utf8")
                if frag_hash != base.get("sha256_resumen_utf8"):
                    raise ValueError(f"hash de resumen sustituido: {k}")
                reason = val(r, "motivo")
                if len(reason.strip()) < 20:
                    raise ValueError(f"motivo E1 vacío o genérico: {k}")
            # El resumen/fuente de la adjudicación debe concordar con la respuesta congelada.
            if val(r, "sha256_resumen_utf8") != base.get("sha256_resumen_utf8", ""):
                raise ValueError(f"huella de resumen distinta a la fuente: {k}")
            if val(r, "resumen_asignable_a_edicion") and val(r, "resumen_asignable_a_edicion") != base.get("resumen_asignable_a_edicion", ""):
                raise ValueError(f"estado de asignabilidad alterado: {k}")
            proposed[k] = (base, r, proposal)
    missing = set(source_map) - set(proposed)
    if missing:
        raise ValueError(f"faltan {len(missing)} identidades: {sorted(missing)[:3]}")
    return proposed


def negative_tests(source, fragments):
    # Cada alteración debe fallar la misma conciliación que valida la salida final.
    tests = {}
    base_fragments = [[dict(x) for x in frag] for frag in fragments]
    reconcile(source, base_fragments)
    tests["positiva"] = "passed"
    def rejected(name, mutate):
        fs = [[dict(x) for x in frag] for frag in base_fragments]
        mutate(fs)
        try:
            reconcile(source, fs)
        except ValueError:
            tests[name] = "rejected"
        else:
            raise AssertionError(f"control negativo aceptado: {name}")
    rejected("id_sustituido", lambda fs: fs[0][0].update(id_openalex_solicitado="W0000000000"))
    rejected("doi_sustituido", lambda fs: fs[0][0].update(doi_esperado="10.0000/sustituido"))
    rejected("duplicacion", lambda fs: fs[1].append(dict(fs[1][0])))
    rejected("omision", lambda fs: fs[-1].pop())
    def unjustified_e1(fs):
        target = next((x for frag in fs for x in frag if val(x, "propuesta", "decision_propuesta") == "P" and val(x, "resumen_asignable_a_edicion") != "si"), None)
        if target is None:
            raise AssertionError("falta caso sin resumen asignable para fixture E1")
        target["propuesta"] = "E1"
        target["decision_propuesta"] = "E1"
    rejected("E1_sin_resumen_asignable", unjustified_e1)
    def category(fs):
        target = next((x for frag in fs for x in frag if val(x, "propuesta", "decision_propuesta") == "E1"), None)
        if target is None:
            raise AssertionError("falta caso E1 positivo para fixture de categoría")
        target["propuesta"] = "I"
        target["decision_propuesta"] = "I"
    rejected("cambio_categoria", category)
    return tests


def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("--verify", action="store_true")
    args = ap.parse_args()
    source, _ = load_csv(SOURCE)
    fragments = [load_csv(p)[0] for p in FRAGMENTS]
    rows = reconcile(source, fragments)
    negatives = negative_tests(source, fragments)
    counts = Counter(decision for _, _, decision in rows.values())
    for fragment_path, fragment_rows in zip(FRAGMENTS, fragments):
        manifest_path = fragment_path.with_name(fragment_path.stem + "-manifest.json")
        if not manifest_path.exists():
            raise ValueError(f"falta manifest de adjudicación: {manifest_path.name}")
        fragment_manifest = json.loads(manifest_path.read_text(encoding="utf-8"))
        if val(fragment_manifest, "input_sha256", "source_sha256") != sha(SOURCE):
            raise ValueError(f"manifest con fuente distinta: {manifest_path.name}")
        if fragment_manifest.get("output_sha256") != sha(fragment_path):
            raise ValueError(f"hash de adjudicación no concuerda: {manifest_path.name}")
        if fragment_manifest.get("filas", fragment_manifest.get("row_count")) != len(fragment_rows):
            raise ValueError(f"conteo de filas no concuerda: {manifest_path.name}")
    output_fields = list(source[0].keys()) + ["decision_propuesta", "motivo_adjudicacion", "archivo_adjudicacion"]
    if len(output_fields) != len(set(output_fields)):
        raise ValueError("encabezados canónicos duplicados")
    output_rows = []
    for k, (base, proposed, decision) in sorted(rows.items()):
        out = dict(base)
        out["decision_propuesta"] = decision
        out["motivo_adjudicacion"] = val(proposed, "motivo")
        out["archivo_adjudicacion"] = next(p.name for p, frag in zip(FRAGMENTS, fragments) if proposed in frag)
        output_rows.append(out)
    if args.verify:
        if OUT.exists():
            with OUT.open(encoding="utf-8-sig", newline="") as f:
                existing = list(csv.DictReader(f))
            if existing != output_rows:
                raise ValueError("salida no reproduce adjudicaciones conciliadas")
        print(json.dumps({"ok": True, "filas": len(output_rows), "decisiones": counts, "negativos": negatives}, ensure_ascii=False))
        return 0
    with OUT.open("w", encoding="utf-8", newline="") as f:
        w = csv.DictWriter(f, fieldnames=output_fields, lineterminator="\n")
        w.writeheader(); w.writerows(output_rows)
    manifest = {
        "estado": "propuesta_no_formalizada",
        "source": SOURCE.name,
        "source_sha256": sha(SOURCE),
        "transport_manifest_sha256": sha(ROOT / "transport-manifest.json"),
        "responses_manifest_sha256": sha(ROOT / "respuestas-reconstruidas-manifest.json"),
        "fragments": {p.name: sha(p) for p in FRAGMENTS},
        "filas": len(output_rows),
        "decisiones_propuestas": dict(counts),
        "negative_tests": negatives,
        "output": OUT.name,
        "output_sha256": sha(OUT),
        "regla": "Solo cambia la propuesta; no modifica piloto ni decisiones fuente. E1 exige resumen exacto asignable, HTTP200, hash y motivo específico.",
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"ok": True, "filas": len(output_rows), "decisiones": counts, "output_sha256": manifest["output_sha256"], "negativos": negatives}, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except Exception as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        raise SystemExit(1)
