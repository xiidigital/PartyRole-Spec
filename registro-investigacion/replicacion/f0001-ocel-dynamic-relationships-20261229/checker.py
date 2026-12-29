#!/usr/bin/env python3
"""Control sintético fijado a un caso; no es un razonador OCEL."""
import argparse
import hashlib
import json
from pathlib import Path


def interpret_fixture(log, cardinality, event_semantics):
    if cardinality is None:
        return {"status": "ND", "reason": "falta la cardinalidad de la relación"}
    rel = log.get("relation_types") or {}
    many_type, one_type = rel.get("many_type"), rel.get("one_type")
    if not many_type or not one_type:
        return {"status": "ND", "reason": "faltan los tipos de la relación"}
    if many_type == one_type:
        return {"status": "ND", "reason": "los tipos de los extremos deben ser distintos (Supuesto 2)"}
    if event_semantics == "parameters":
        return {"status": "ND", "reason": "la semántica de parámetros necesita reglas transaccionales"}
    events = log.get("events", [])
    if len(events) != 2:
        return {"status": "ND", "reason": "el control solo cubre los dos eventos fijados"}
    pairs = []
    for event in events:
        ref_type = event.get("reference_type")
        ref_obj = event.get("reference_object")
        objects = event.get("objects", [])
        refs = [o.get("id") for o in objects if o.get("type") == ref_type]
        targets = [o.get("id") for o in objects if o.get("type") == one_type]
        if ref_type != many_type or len(refs) != 1 or refs[0] != ref_obj or len(targets) != 1:
            return {"status": "ND", "reason": "el fixture no cumple objeto de referencia y extremo únicos"}
        pairs.append((ref_obj, targets[0]))
    expected = [("sensor-amber", "profile-lab-1"), ("sensor-amber", "profile-lab-2")]
    if pairs != expected:
        return {"status": "ND", "reason": "el caso no coincide con el fixture sintético fijado"}
    if cardinality == "many_to_one" and event_semantics == "snapshot":
        return {
            "status": "conditional_projection",
            "links": [list(pairs[-1])],
            "reason": "proyección de este fixture bajo snapshot y muchos-a-uno explícitos",
        }
    if cardinality == "many_to_many" and event_semantics == "snapshot":
        return {
            "status": "ND",
            "reason": "snapshot muchos-a-muchos sin reificación no está cubierto por el método directo",
        }
    if cardinality == "many_to_many" and event_semantics == "cooccurrence_additive_diagnostic":
        return {
            "status": "diagnostic_only",
            "links": [list(pair) for pair in sorted(set(pairs))],
            "reason": "acumulación sintética de coocurrencias; no es snapshot ni regla de reificación del artículo",
        }
    return {"status": "ND", "reason": "combinación de cardinalidad y semántica fuera del control"}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("fixture", nargs="?", default="fixture.json")
    args = parser.parse_args()
    repo_root = Path(__file__).resolve().parents[3]
    source_pdf = repo_root / "ref/pub/SRC-0451_gianola-et-al-arxiv-2604.13053v1.pdf"
    expected_source_sha256 = "b008e4cb6f1ae6adf6cb4ec55a85cc6215bf45d0b7ae4e5540f39f4f0aa63ed3"
    if not source_pdf.is_file():
        raise SystemExit(f"Prerequisito ausente: {source_pdf}; se requiere la copia pública fijada. No se consulta la red.")
    observed_source_sha256 = hashlib.sha256(source_pdf.read_bytes()).hexdigest()
    if observed_source_sha256 != expected_source_sha256:
        raise SystemExit(f"SHA-256 inesperado para {source_pdf}: {observed_source_sha256}; esperado {expected_source_sha256}.")
    raw = Path(args.fixture).read_bytes()
    log = json.loads(raw)
    one = interpret_fixture(log, "many_to_one", "snapshot")
    many = interpret_fixture(log, "many_to_many", "cooccurrence_additive_diagnostic")
    snapshot_many = interpret_fixture(log, "many_to_many", "snapshot")
    no_cardinality = interpret_fixture(log, None, "snapshot")
    parameters = interpret_fixture(log, "many_to_one", "parameters")
    malformed = json.loads(raw)
    malformed["events"][1]["objects"].append({"type": "sensor", "id": "sensor-cobalt"})
    multi_ref = interpret_fixture(malformed, "many_to_one", "snapshot")
    same_type = json.loads(raw)
    same_type["relation_types"] = {"many_type": "sensor", "one_type": "sensor"}
    same_endpoints = interpret_fixture(same_type, "many_to_one", "snapshot")
    result = {
        "fixture_sha256": hashlib.sha256(raw).hexdigest(),
        "same_event_log_under_both_hypotheses": True,
        "scenario_semantics": {
            "many_to_one_hypothesis": {"cardinality": "many_to_one", "event_semantics": "snapshot"},
            "many_to_many_rival_before_reification": {"cardinality": "many_to_many", "event_semantics": "cooccurrence_additive_diagnostic", "paper_method_applied": False},
        },
        "explicit_assumptions": {
            "snapshot_semantics_for_many_to_one": True,
            "reference_type": "sensor",
            "one_reference_object_per_event": True,
            "distinct_relation_types": True,
            "relation_types": "sensor-to-profile",
        },
        "many_to_one_hypothesis": one,
        "many_to_many_rival_before_reification": many,
        "negative_controls": {
            "missing_cardinality": no_cardinality,
            "parameter_semantics_without_update_rules": parameters,
            "multiple_reference_objects": multi_ref,
            "same_type_endpoints": same_endpoints,
            "snapshot_many_to_many_without_reification": snapshot_many,
        },
        "scope": "Control sintético de dos eventos fijados, no es una implementación OCEL ni un razonador general. La rama aditiva es una hipótesis diagnóstica construida para el fixture; no se atribuye al método del artículo.",
    }
    assert one["status"] == "conditional_projection"
    assert one["links"] == [["sensor-amber", "profile-lab-2"]]
    assert many["links"] == [["sensor-amber", "profile-lab-1"], ["sensor-amber", "profile-lab-2"]]
    assert many["status"] == "diagnostic_only"
    assert all(x["status"] == "ND" for x in (no_cardinality, parameters, multi_ref, same_endpoints, snapshot_many))
    print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2) + "\n", end="")

if __name__ == "__main__":
    main()
