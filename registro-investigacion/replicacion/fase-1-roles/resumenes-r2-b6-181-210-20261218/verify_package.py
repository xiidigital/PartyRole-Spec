#!/usr/bin/env python3
import json
import pathlib
import sys

ROOT = pathlib.Path(__file__).resolve().parent
EXPECTED_BATCH_COUNTS = {"B1": 30, "193": 30, "194": 30, "195": 30, "196": 30, "197": 30}
EXPECTED_LINKS = {
    126: ("SC-126-JENSEN-STEIMANN-EDGE", "W2112935723", "10.1109/ideas.2002.1029667", "resumen_en_copia_autor_institucional", "SRC-0001:W2038429440@p2#73"),
    146: ("SC-146-WERNER-SEAA", "W2896704469", "10.1109/seaa.2018.00057", "metadatos_sin_resumen_cotejado", "SRC-0001:W2038429440@p2#93"),
    150: ("SC-150-178-MODELSOC", "W2055173295", None, "metadata_publisher_identity_only", "SRC-0001:W2038429440@p2#97"),
    178: ("SC-150-178-MODELSOC", "W4232616734", "10.1007/978-3-642-16129-2_5", "abstract_and_metadata", "SRC-0001:W2038429440@p3#29"),
}
R2_PATH = "registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b4-121-150/records.jsonl"
B5_ROWS_PATH = "registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b5-151-180/source-rows.jsonl"
B5_RECORDS_PATH = "registro-investigacion/replicacion/fase-1-roles/resumenes-r2-b5-151-180/records.jsonl"
EXPECTED_SOURCE_REFS = {
    126: ("#197", "8fc71e3deab1e6f22079e7194eeb06dd3d66af6c", R2_PATH, "ae6dd4bf3fca2bbc7eefe9d430fe8723d517157c", 6),
    146: ("#197", "8fc71e3deab1e6f22079e7194eeb06dd3d66af6c", R2_PATH, "ae6dd4bf3fca2bbc7eefe9d430fe8723d517157c", 26),
    150: ("#197", "8fc71e3deab1e6f22079e7194eeb06dd3d66af6c", R2_PATH, "ae6dd4bf3fca2bbc7eefe9d430fe8723d517157c", 30),
    178: ("#198", "f9267dda34f71a9b90761365c6e39bd278f52978", B5_RECORDS_PATH, "1deffafdef835d0e7d75d8f0c430587cf08f6324", 28),
}
EXPECTED_KEY_SOURCE_REFS = {
    126: ("#197", "8fc71e3deab1e6f22079e7194eeb06dd3d66af6c", R2_PATH, "ae6dd4bf3fca2bbc7eefe9d430fe8723d517157c", 6),
    146: ("#197", "8fc71e3deab1e6f22079e7194eeb06dd3d66af6c", R2_PATH, "ae6dd4bf3fca2bbc7eefe9d430fe8723d517157c", 26),
    150: ("#197", "8fc71e3deab1e6f22079e7194eeb06dd3d66af6c", R2_PATH, "ae6dd4bf3fca2bbc7eefe9d430fe8723d517157c", 30),
    178: ("#198", "f9267dda34f71a9b90761365c6e39bd278f52978", B5_ROWS_PATH, "7fc971b8607bd470293d03d276ce998b99e6ddac", 28),
}
EXPECTED_PACKAGE_KEY_REFS = {
    126: ("prior-keys.jsonl", 156),
    146: ("prior-keys.jsonl", 176),
    150: ("prior-keys.jsonl", 180),
    178: ("b5-prior-keys.jsonl", 28),
}
EXPECTED_CONTROL_IDS = ["SC-150-178-MODELSOC", "SC-146-WERNER-SEAA", "SC-126-JENSEN-STEIMANN-EDGE"]
EXPECTED_CONTROL_ROWS = {
    "SC-150-178-MODELSOC": [150, 178],
    "SC-146-WERNER-SEAA": [146],
    "SC-126-JENSEN-STEIMANN-EDGE": [126],
}

def lines(path):
    return [json.loads(s) for s in (ROOT / path).read_text(encoding="utf-8").splitlines() if s.strip()]

def norm_doi(value):
    value = (value or "").strip().lower()
    for prefix in ("https://doi.org/", "http://doi.org/"):
        if value.startswith(prefix):
            value = value[len(prefix):]
    return value

def require(condition, message):
    if not condition:
        raise AssertionError(message)

def ref_tuple(obj):
    return tuple(obj[k] for k in ("pr", "head", "path", "blob", "line"))

def validate(prior, b5, current, records, controls, links):
    require(len(prior) == 180, "prior-keys.jsonl debe conservar las 180 claves históricas")
    counts = {}
    for item in prior:
        counts[item.get("batch")] = counts.get(item.get("batch"), 0) + 1
    require(counts == EXPECTED_BATCH_COUNTS, "las 180 claves no corresponden a B1 (30) + R2 ordinales 1–150 (#193–#197)")
    require(len(b5) == 30, "B5 debe añadir exactamente 30 claves")
    b5_ordinals = [int(x["ordinal"]) for x in b5]
    require(b5_ordinals == list(range(151, 181)), "B5 debe cubrir en orden los ordinales 151–180")
    require(all(x.get("batch") == "B5" for x in b5), "cada clave añadida debe estar marcada B5")
    require(all(x.get("openalex_id") for x in b5), "cada clave B5 debe conservar ID OpenAlex")
    require(len({x["openalex_id"] for x in b5}) == 30, "IDs B5 duplicados")
    b5_dois = [norm_doi(x.get("doi")) for x in b5 if norm_doi(x.get("doi"))]
    require(len(set(b5_dois)) == len(b5_dois), "DOI B5 duplicados")
    prior_ids = {x.get("openalex_id") for x in prior if x.get("openalex_id")}
    prior_dois = {norm_doi(x.get("doi")) for x in prior if norm_doi(x.get("doi"))}
    b5_ids = {x["openalex_id"] for x in b5}
    b5_dois_set = set(b5_dois)
    require(not prior_ids & b5_ids, "B5 duplica un ID de la lista histórica")
    require(not prior_dois & b5_dois_set, "B5 duplica un DOI normalizado de la lista histórica")
    prior_ids |= b5_ids
    prior_dois |= b5_dois_set
    require(len(prior) + len(b5) == 210, "cobertura previa acumulada debe ser 210")

    require(len(current) == len(records) == 30, "source-rows y records deben tener 30 filas")
    review_counts = {
        "publisher abstract only; full text not reviewed": 1,
        "institutional repository abstract only; full text not reviewed": 1,
        "publisher book/chapter metadata; abstract not reviewed": 1,
        "title+preserved citation metadata only": 27,
    }
    for level, count in review_counts.items():
        require(sum(x.get("content_review_level") == level for x in records) == count,
                f"conteo de nivel de lectura alterado: {level}")
    for source, record in zip(current, records):
        require(source["canonical_ordinal"] == str(record["canonical_ordinal"]), "ordinal source/record difiere")
        require(source["openalex_id"] == record["openalex_id"], "ID source/record difiere")
        require((source.get("doi") or None) == record.get("doi"), "DOI source/record difiere")
        require(source["decision_stage1"] == record["stage1_decision_preserved"], "decisión stage1 source/record difiere")
        require(source["formal_inclusion"] == record["formal_inclusion_preserved"], "inclusión formal source/record difiere")
    require(len(current) == 30, "B6 debe tener 30 filas")
    ordinals = [int(x["canonical_ordinal"]) for x in current]
    require(ordinals == list(range(181, 211)), "B6 no cubre exactamente 181–210")
    require(all(x["decision_stage1"] == "P" and x["formal_inclusion"] == "not decided" for x in current), "cambió una decisión fuente B6")
    ids = {x["openalex_id"] for x in current}
    dois = {norm_doi(x.get("doi")) for x in current if norm_doi(x.get("doi"))}
    require(len(ids) == 30, "IDs B6 duplicados")
    require(len(dois) == sum(bool(norm_doi(x.get("doi"))) for x in current), "DOI B6 duplicados")
    require(not ids & prior_ids, "ID OpenAlex B6 cruza las 210 claves previas")
    require(not dois & prior_dois, "DOI normalizado B6 cruza las 210 claves previas")

    require([x["id"] for x in controls["controls"]] == EXPECTED_CONTROL_IDS, "controles o su orden cambiaron")
    declared_rows = {x["id"]: sorted(int(n) for n in x["rows"]) for x in controls["controls"]}
    linked_rows = {}
    for link in links:
        linked_rows.setdefault(link["control_id"], []).append(int(link["ordinal"]))
    linked_rows = {control_id: sorted(ordinals) for control_id, ordinals in linked_rows.items()}
    require(declared_rows == EXPECTED_CONTROL_ROWS, "filas declaradas por control de fuente no coinciden")
    require(declared_rows == linked_rows, "filas de source-controls.json no coinciden con los vínculos por ordinal")
    require(len(links) == 4, "se requieren cuatro vínculos: 126, 146, 150 y 178")
    require([int(x["ordinal"]) for x in links] == [126, 146, 150, 178], "ordinales de los vínculos no coinciden")
    for link in links:
        ordinal = int(link["ordinal"])
        control_id, openalex_id, doi, review_level, provenance = EXPECTED_LINKS[ordinal]
        require((link["control_id"], link["openalex_id"], norm_doi(link.get("doi")) or None,
                 link["review_level"], link["provenance_pairs"]) ==
                (control_id, openalex_id, norm_doi(doi) or None, review_level, provenance),
                f"enlace de control incorrecto para ordinal {ordinal}")
        require(link.get("preserved_stage1") == "P" and link.get("formal_inclusion") == "not decided",
                f"el enlace altera decisión para ordinal {ordinal}")
        require(link.get("evidence_url") and link.get("localizer"), f"falta evidencia/localizador en {ordinal}")
        require(ref_tuple(link["source_ref"]) == EXPECTED_SOURCE_REFS[ordinal],
                f"registro de lectura fuente incorrecto para ordinal {ordinal}")
        require(ref_tuple(link["source_key_ref"]) == EXPECTED_KEY_SOURCE_REFS[ordinal],
                f"registro de clave fuente incorrecto para ordinal {ordinal}")
        key_path, key_line = EXPECTED_PACKAGE_KEY_REFS[ordinal]
        require((link["package_key_ref"]["path"], link["package_key_ref"]["line"]) == (key_path, key_line),
                f"referencia a clave versionada incorrecta para ordinal {ordinal}")
        key = next((x for x in (b5 if ordinal == 178 else prior) if x["openalex_id"] == openalex_id), None)
        require(key is not None, f"ordinal {ordinal} no está en las claves declaradas")
        require(norm_doi(key.get("doi")) == norm_doi(doi), f"DOI/ID no coincide con clave del ordinal {ordinal}")
    require(next(x for x in links if int(x["ordinal"]) == 150).get("doi") in (None, ""),
            "no atribuir a ordinal 150 el DOI enlazado por ordinal 178")
    require(next(x for x in links if int(x["ordinal"]) == 178).get("doi") == "10.1007/978-3-642-16129-2_5",
            "el DOI de ordinal 178 debe quedar explícito")
    require(sum(x["control_id"] == "SC-150-178-MODELSOC" for x in links) == 2,
            "el control de versión debe enlazar exactamente ordinales 150 y 178")

    return {
        "b6_range": [181, 210], "b6_rows": 30, "stage1_P_preserved": 30, "formal_inclusion_decided": 0,
        "historical_keys_unchanged": 180, "historical_components": {"B1": 30, "R2_ordinales_1_150": 150},
        "b5_keys_added": 30, "b5_range": [151, 180], "prior_total": 210,
        "duplicate_openalex_ids": 0, "duplicate_normalized_dois": 0,
        "content_review_levels": {"publisher_abstract": 1, "institutional_abstract": 1, "publisher_metadata_only": 1, "title_metadata_only": 27},
        "source_controls": 3, "source_control_links": 4, "source_control_ordinals": [126, 146, 150, 178],
        "negative_mutations": {"omit_one_B5_key": "rejected", "swap_126_146_control_associations": "rejected", "swap_126_146_source_control_rows": "rejected"},
        "exhaustiveness_or_saturation_claimed": False
    }

def expect_rejected(label, data):
    try:
        validate(**data)
    except (AssertionError, KeyError, StopIteration, TypeError):
        return
    raise AssertionError("negative mutation passed unexpectedly: " + label)

def main():
    prior = lines("prior-keys.jsonl")
    b5 = lines("b5-prior-keys.jsonl")
    current = lines("source-rows.jsonl")
    records = lines("records.jsonl")
    controls = json.loads((ROOT / "source-controls.json").read_text(encoding="utf-8"))
    links = json.loads((ROOT / "control-links.json").read_text(encoding="utf-8"))["controls"]
    result = validate(prior, b5, current, records, controls, links)

    expect_rejected("omit_one_B5_key", {"prior": prior, "b5": b5[:-1], "current": current, "records": records, "controls": controls, "links": links})
    swapped = [dict(x) for x in links]
    i126 = next(i for i, x in enumerate(swapped) if int(x["ordinal"]) == 126)
    i146 = next(i for i, x in enumerate(swapped) if int(x["ordinal"]) == 146)
    swapped[i126]["control_id"], swapped[i146]["control_id"] = swapped[i146]["control_id"], swapped[i126]["control_id"]
    expect_rejected("swap_126_146_control_associations", {"prior": prior, "b5": b5, "current": current, "records": records, "controls": controls, "links": swapped})
    swapped_rows = json.loads(json.dumps(controls))
    by_control = {item["id"]: item for item in swapped_rows["controls"]}
    by_control["SC-126-JENSEN-STEIMANN-EDGE"]["rows"], by_control["SC-146-WERNER-SEAA"]["rows"] = (
        by_control["SC-146-WERNER-SEAA"]["rows"], by_control["SC-126-JENSEN-STEIMANN-EDGE"]["rows"])
    expect_rejected("swap_126_146_source_control_rows", {"prior": prior, "b5": b5, "current": current, "records": records, "controls": swapped_rows, "links": links})
    sys.stdout.write(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n")

if __name__ == "__main__":
    main()
