#!/usr/bin/env python3
"""Consolida los cuatro complementos semánticos contra el snapshot 1708."""
import csv
import hashlib
import json
from collections import Counter
from pathlib import Path

PKG = Path(__file__).resolve().parent
SOURCE = "adjudicacion-propuesta-1708.csv"
FRAGMENTS = (
    "adjudicacion-semantica-L01-L05.csv",
    "adjudicacion-semantica-L06-L10.csv",
    "adjudicacion-semantica-L11-L14.csv",
    "adjudicacion-semantica-L15-L18.csv",
)
OUT = "adjudicacion-semantica-1708.csv"
MANIFEST = "adjudicacion-semantica-1708-manifest.json"
OVERRIDES = "revisiones-e1-20261223.csv"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def read_csv(name):
    with (PKG / name).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def first(row, *keys):
    for key in keys:
        if row.get(key):
            return row[key]
    return ""


def serialize(rows, fields):
    import io
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n", extrasaction="raise")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def validate_and_join(source, fragments, override_rows=None):
    source_by = {(r["cohorte"], r["identidad"]): r for r in source}
    assert len(source) == 1708 and len(source_by) == len(source), "snapshot 1708 non-unique/incomplete"
    override_rows = read_csv(OVERRIDES) if override_rows is None else override_rows
    overrides = {(r["cohorte"], r["identidad"]): r for r in override_rows}
    assert len(overrides) == len(override_rows), "duplicate E1 override"
    assert set(overrides) == {("R6", "W4411095839")}, "unexpected E1 override set"
    for key, override in overrides.items():
        base = source_by[key]
        assert base["decision_propuesta"] == override["decision_e1_previa"] == "E1", f"override history mismatch {key}"
        assert override["decision_revisada"] == "P" and override["motivo"] and override["localizador"], f"invalid E1 override {key}"
        assert override["sha256_resumen_utf8"] == base["sha256_resumen_utf8"], f"override hash mismatch {key}"
    sem_by = {}
    for fragment in fragments:
        for row in fragment:
            key = (row["cohorte"], row["identidad"])
            assert key not in sem_by, f"duplicate semantic key {key}"
            sem_by[key] = row
            assert key in source_by, f"unknown semantic key {key}"
            base = source_by[key]
            for field in ("id_openalex_solicitado", "doi_esperado", "titulo_capturado"):
                assert row.get(field, "") == base.get(field, ""), f"identity mismatch {key}: {field}"
            assert row.get("sha256_resumen_utf8", "") == base.get("sha256_resumen_utf8", ""), f"abstract hash mismatch {key}"
            assert row.get("resumen_asignable_a_edicion", "") == base.get("resumen_asignable_a_edicion", ""), f"edition assignment mismatch {key}"
            if "decision_propuesta" in row:
                assert row["decision_propuesta"] == base["decision_propuesta"], f"proposal snapshot changed {key}"
            if "decision_propuesta_original" in row:
                assert row["decision_propuesta_original"] == base["decision_propuesta"], f"proposal snapshot changed {key}"
            if "decision_origen" in row:
                assert row["decision_origen"] == base["decision_origen"], f"original decision changed {key}"
            decision = first(row, "decision_semantica") or base["decision_propuesta"]
            assert decision in ("P", "E1"), f"invalid semantic decision {key}: {decision}"
            # P2 regression guard: this exact abstract describes agent
            # representatives and dynamic composition, so title/abstract
            # alone do not establish that the model lacks role structure.
            if row.get("id_openalex_solicitado") == "W2647408970":
                assert decision == "P", "W2647408970 cannot be excluded before full-text review"
            assert row.get("reason") or row.get("motivo_especifico") or row.get("motivo"), f"reason missing {key}"
            assert row.get("reason_category") or row.get("categoria_motivo"), f"reason category missing {key}"

    assert set(sem_by) == set(source_by), f"key set differs: source={len(source_by)} semantic={len(sem_by)}"
    output = []
    for key, base in source_by.items():
        extra = sem_by[key]
        decision = first(extra, "decision_semantica") or base["decision_propuesta"]
        if base["decision_propuesta"] == "E1":
            if key in overrides:
                assert decision == overrides[key]["decision_revisada"], f"reviewed E1 override mismatch {key}"
            else:
                assert decision == "E1", f"original E1 not preserved without explicit review {key}"
        output.append({
            **base,
            "decision_semantica": decision,
            "objeto_resumido": first(extra, "summary_title_essence", "objeto_y_mecanismo_interpretado"),
            "motivo_semantico": first(extra, "reason", "motivo_especifico", "motivo"),
            "base_evidencia_semantica": first(extra, "evidence_basis", "basis", "base_evidencia"),
            "categoria_motivo_semantica": first(extra, "reason_category", "categoria_motivo"),
            "localizador_semantico": first(extra, "localizador_resumen", "localizador"),
        })
    return output


def main():
    source = read_csv(SOURCE)
    fragments = [read_csv(name) for name in FRAGMENTS]
    rows = validate_and_join(source, fragments)
    fields = list(rows[0])
    content = serialize(rows, fields)
    counts = Counter(r["decision_semantica"] for r in rows)
    categories = Counter(r["categoria_motivo_semantica"] for r in rows)
    assignability = Counter(r["resumen_asignable_a_edicion"] for r in rows)
    cross = Counter((r["decision_semantica"], r["resumen_asignable_a_edicion"]) for r in rows)
    initial_e1 = sum(r["decision_propuesta"] == "E1" for r in rows)
    added_e1 = sum(r["decision_propuesta"] == "P" and r["decision_semantica"] == "E1" for r in rows)
    reviewed_e1_to_p = sum(r["decision_revisada"] == "P" for r in read_csv(OVERRIDES))
    assert initial_e1 == 18, f"original E1 snapshot changed: {initial_e1}"
    assert counts["E1"] == initial_e1 - reviewed_e1_to_p + added_e1
    assert not any(r["decision_semantica"] in ("I", "E2") for r in rows)
    manifest = {
        "modo": "ADJUDICACION_SEMANTICA_OFFLINE_PROVISIONAL",
        "fuente": SOURCE,
        "fuente_sha256": sha((PKG / SOURCE).read_bytes()),
        "fragmentos": {name: sha((PKG / name).read_bytes()) for name in FRAGMENTS},
        "revisiones_e1": {OVERRIDES: sha((PKG / OVERRIDES).read_bytes())},
        "filas": len(rows),
        "claves_unicas": len({(r["cohorte"], r["identidad"]) for r in rows}),
        "resumen_asignable_a_edicion": dict(assignability),
        "decisiones": dict(counts),
        "decisiones_por_asignabilidad": {f"{decision}|{assigned}": n for (decision, assigned), n in sorted(cross.items())},
        "E1_originales_preservadas": initial_e1 - reviewed_e1_to_p,
        "E1_originales_revisadas_a_P": reviewed_e1_to_p,
        "E1_nuevas_propuestas": added_e1,
        "categorias_motivo": dict(categories),
        "salida_sha256": sha(content),
        "limites": [
            "No se consultaron fuentes externas ni se modificó el piloto.",
            "Las E1 son propuestas de etapa 1; no hay E2 ni I nuevas.",
            "P conserva candidatos y dudas que requieren cotejo de texto; ausencia de resumen no equivale a exclusión.",
        ],
    }
    (PKG / OUT).write_bytes(content)
    (PKG / MANIFEST).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
