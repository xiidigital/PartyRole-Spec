#!/usr/bin/env python3
"""Valida 259 propuestas R6 por identidad y prepara una extensión no destructiva del piloto."""
import csv
import hashlib
import io
import json
import subprocess
import sys
from collections import Counter
from pathlib import Path

PKG = Path(__file__).resolve().parent
ROOT = PKG.parents[3]
INPUT = "propuestas-e1-259-entrada.csv"
E1 = "propuestas-e1-259-confirmadas.csv"
CAMPAIGN = "adjudicacion-semantica-1708.csv"
FRAGMENTS = (
    "adjudicacion-semantica-L01-L05.csv",
    "adjudicacion-semantica-L06-L10.csv",
    "adjudicacion-semantica-L11-L14.csv",
    "adjudicacion-semantica-L15-L18.csv",
)
REVIEW = "revision-propuestas-e1-259.csv"
BASE_PILOT = PKG / "piloto-base-379-snapshot.csv"
PROPOSED_PILOT = "piloto-propuesto-438.csv"
SNAPSHOT = "adjudicacion-semantica-1708-antes-259.csv"
MANIFEST = "revision-propuestas-e1-259-manifest.json"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def read_csv(path):
    with Path(path).open(encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def serialize(rows, fields):
    out = io.StringIO(newline="")
    writer = csv.DictWriter(out, fieldnames=fields, lineterminator="\n", extrasaction="raise")
    writer.writeheader()
    writer.writerows(rows)
    return out.getvalue().encode("utf-8")


def main():
    entries = read_csv(PKG / INPUT)
    confirmed = read_csv(PKG / E1)
    snapshot_path = PKG / SNAPSHOT
    if not snapshot_path.exists():
        snapshot_path.write_bytes((PKG / CAMPAIGN).read_bytes())
    campaign = read_csv(snapshot_path)
    assert len(entries) == 259 and len({r["identidad"] for r in entries}) == 259, "candidate set not exactly 259 unique identities"
    assert len({r["lote"] for r in entries}) > 1
    source = {r["identidad"]: r for r in campaign}
    assert len(source) == 1708
    input_by_id = {r["identidad"]: r for r in entries}
    confirmed_by_id = {r["identidad"]: r for r in confirmed}
    assert len(confirmed_by_id) == len(confirmed) == 59, "E1 subset must be 59 exact rows"
    assert set(confirmed_by_id) <= set(input_by_id), "E1 ID outside the 259 proposals"
    assert all(r["decision_recomendada"] == "E1" and r["motivo_e1"].strip() for r in confirmed), "invalid E1 proposal row"

    review = []
    for entry in entries:
        key = entry["identidad"]
        assert key in source, f"campaign identity absent: {key}"
        row = source[key]
        assert row["lote"] == entry["lote"], f"lot mismatch for {key}"
        assert row["decision_semantica"] == "P", f"unexpected prior decision for {key}"
        is_e1 = key in confirmed_by_id
        reason = confirmed_by_id[key]["motivo_e1"] if is_e1 else row["motivo_semantico"]
        assert reason.strip(), f"missing individual reason for {key}"
        assert row["resumen_asignable_a_edicion"] == "si" or not is_e1 or bool(row["titulo_capturado"].strip()), f"E1 has no summary or title: {key}"
        review.append({
            "lote": entry["lote"],
            "identidad": key,
            "id_openalex_solicitado": row["id_openalex_solicitado"],
            "doi_esperado": row["doi_esperado"],
            "titulo_exacto": row["titulo_capturado"],
            "decision_previa": row["decision_semantica"],
            "decision_revisada": "E1" if is_e1 else "P",
            "motivo_revisado": reason,
            "base_evidencia": "abstract asignable y hash conservado" if row["resumen_asignable_a_edicion"] == "si" else "solo título/metadatos exactos; se conserva P salvo título inequívoco",
            "sha256_resumen_utf8": row["sha256_resumen_utf8"],
            "archivo_json": row["archivo_json"],
            "sha256_respuesta": row["sha256_respuesta"],
            "puntero_resumen": row["puntero_resumen"],
            "localizador": row["localizador_previo"],
        })
    counts = Counter(r["decision_revisada"] for r in review)
    assert counts == Counter({"P": 200, "E1": 59}), counts

    snapshot_hash = digest(snapshot_path.read_bytes())

    decision_by_id = {r["identidad"]: r for r in review if r["decision_revisada"] == "E1"}
    fragment_rows = []
    seen = set()
    for name in FRAGMENTS:
        rows = read_csv(PKG / name)
        for row in rows:
            key = row["identidad"]
            if key not in decision_by_id:
                continue
            assert key not in seen, f"duplicate fragment identity: {key}"
            seen.add(key)
            assert row["decision_semantica"] in ("P", "E1"), f"unexpected semantic decision for {key}"
            if row["decision_semantica"] == "E1":
                reason_field = "reason" if "reason" in row else "motivo_especifico" if "motivo_especifico" in row else "motivo_adjudicacion"
                assert row.get(reason_field) == decision_by_id[key]["motivo_revisado"], f"conflicting prior E1 for {key}"
            assert row["id_openalex_solicitado"] == source[key]["id_openalex_solicitado"]
            assert row["doi_esperado"] == source[key]["doi_esperado"]
            assert row["sha256_resumen_utf8"] == source[key]["sha256_resumen_utf8"]
            row["decision_semantica"] = "E1"
            reason_field = "reason" if "reason" in row else "motivo_especifico" if "motivo_especifico" in row else "motivo_adjudicacion"
            row[reason_field] = decision_by_id[key]["motivo_revisado"]
            category_field = "reason_category" if "reason_category" in row else "categoria_motivo"
            row[category_field] = "OBJETO_AJENO_E05_COTEJO_PROPUESTAS_259"
            locator = row.get("puntero_resumen") or row.get("localizador_resumen") or row.get("localizador_previo", "")
            if "localizador_resumen" in row:
                row["localizador_resumen"] = locator
        fragment_rows.extend(rows)
    assert seen == set(decision_by_id), f"E1 identities missing from fragments: {set(decision_by_id)-seen}"
    # Preserve file-specific headers/order and write each fragment only after complete validation.
    for name in FRAGMENTS:
        rows = read_csv(PKG / name)
        fields = list(rows[0])
        updated = []
        for row in rows:
            key = row["identidad"]
            if key in decision_by_id:
                assert row["decision_semantica"] in ("P", "E1")
                row["decision_semantica"] = "E1"
                reason_field = "reason" if "reason" in row else "motivo_especifico" if "motivo_especifico" in row else "motivo_adjudicacion"
                row[reason_field] = decision_by_id[key]["motivo_revisado"]
                category_field = "reason_category" if "reason_category" in row else "categoria_motivo"
                row[category_field] = "OBJETO_AJENO_E05_COTEJO_PROPUESTAS_259"
                if "localizador_resumen" in row:
                    row["localizador_resumen"] = row.get("puntero_resumen") or row.get("localizador_resumen") or row.get("localizador_previo", "")
            updated.append(row)
        (PKG / name).write_bytes(serialize(updated, fields))
    # Rebuild the joined semantic view from the modified, hash-bound fragments.
    subprocess.run([sys.executable, str(PKG / "consolidar_adjudicacion_semantica.py")], check=True)
    campaign = read_csv(PKG / CAMPAIGN)
    output_by_id = {r["identidad"]: r for r in campaign}
    assert len(output_by_id) == 1708
    for r in review:
        assert output_by_id[r["identidad"]]["decision_semantica"] == r["decision_revisada"]
        assert output_by_id[r["identidad"]]["id_openalex_solicitado"] == r["id_openalex_solicitado"]
        assert output_by_id[r["identidad"]]["doi_esperado"] == r["doi_esperado"]
        assert output_by_id[r["identidad"]]["sha256_resumen_utf8"] == r["sha256_resumen_utf8"]

    review_bytes = serialize(review, list(review[0]))
    (PKG / REVIEW).write_bytes(review_bytes)

    # Build a non-destructive pilot proposal by appending only the 59 validated E1 rows.
    base_bytes = BASE_PILOT.read_bytes()
    base_rows = read_csv(BASE_PILOT)
    base_ids = {r["id"] for r in base_rows}
    append_rows = []
    for r in review:
        if r["decision_revisada"] != "E1":
            continue
        assert r["identidad"] not in base_ids, f"pilot duplicate {r['identidad']}"
        append_rows.append({
            "fecha": "2026-12-23",
            "responsable": "César Benjamín",
            "id": r["identidad"],
            "etapa1": "E1",
            "motivo": r["motivo_revisado"],
            "etapa2": "",
            "pendiente": "",
            "duplicado_de": "",
            "motivo_etapa2": "",
        })
    assert len(base_rows) == 379 and len(append_rows) == 59
    pilot_append = io.StringIO(newline="")
    writer = csv.DictWriter(pilot_append, fieldnames=list(base_rows[0]), lineterminator="\n", extrasaction="raise")
    for r in append_rows:
        writer.writerow(r)
    append_bytes = pilot_append.getvalue().encode("utf-8")
    pilot_bytes = base_bytes + append_bytes
    (PKG / PROPOSED_PILOT).write_bytes(pilot_bytes)
    assert pilot_bytes.startswith(base_bytes), "pilot historical prefix changed"
    proposed = read_csv(PKG / PROPOSED_PILOT)
    assert len(proposed) == 438 and len({r["id"] for r in proposed}) == 438
    assert Counter(r["etapa1"] for r in proposed[-59:]) == Counter({"E1": 59})

    # Ensure exact 259 decisions, hashes, and snapshots are linked in the manifest.
    manifest = {
        "modo": "REVISION_OFFLINE_PROPUESTAS_E1_R6",
        "claves_entrada": INPUT,
        "claves_entrada_sha256": digest((PKG / INPUT).read_bytes()),
        "confirmaciones_e1": E1,
        "confirmaciones_e1_sha256": digest((PKG / E1).read_bytes()),
        "campaign_input_sha256": digest((PKG / CAMPAIGN).read_bytes()),
        "snapshot_semantico_previo": SNAPSHOT,
        "snapshot_semantico_previo_sha256": snapshot_hash,
        "filas": len(review),
        "identidades_unicas": len({r["identidad"] for r in review}),
        "decisiones": dict(counts),
        "resumen_asignable": dict(Counter(source[r["identidad"]]["resumen_asignable_a_edicion"] for r in review)),
        "e1_con_resumen_asignable": sum(r["decision_revisada"] == "E1" and source[r["identidad"]]["resumen_asignable_a_edicion"] == "si" for r in review),
        "e1_solo_titulo": [r["identidad"] for r in review if r["decision_revisada"] == "E1" and source[r["identidad"]]["resumen_asignable_a_edicion"] != "si"],
        "salida_revision": REVIEW,
        "salida_revision_sha256": digest(review_bytes),
        "verificador": "verificar_propuestas_259_y_prioridades_274.py",
        "verificador_sha256": digest((PKG / "verificar_propuestas_259_y_prioridades_274.py").read_bytes()),
        "reproductor_sha256": digest(Path(__file__).read_bytes()),
        "piloto_base": str(BASE_PILOT.relative_to(ROOT)),
        "piloto_base_sha256": digest(base_bytes),
        "piloto_propuesto": PROPOSED_PILOT,
        "piloto_propuesto_sha256": digest(pilot_bytes),
        "filas_piloto_base": len(base_rows),
        "filas_piloto_propuesto": len(proposed),
        "prefijo_historico_preservado": pilot_bytes.startswith(base_bytes),
        "consultas_red": 0,
        "limites": [
            "Este snapshot de subbloque agrega sus 59 E1 al prefijo histórico fijo de 379; el instrumento vigente de la rama se reconstruye por separado en piloto-propuesto-504.csv.",
            "La membresía exacta de 61 claves se concilia en propuestas-e1-320-reconciliacion.csv; no se deduplica por título.",
            "Los 27 registros de un cruce previo que el usuario identificó como ajenos al conjunto de 320 se conservan fuera de este denominador.",
            "La ausencia de resumen no se usa como motivo de E1.",
        ],
    }
    (PKG / MANIFEST).write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(manifest, ensure_ascii=False, indent=2))

if __name__ == "__main__":
    main()
