#!/usr/bin/env python3
"""Comprueba testigos finitos para un fragmento local de PRO/PSO fijado manualmente."""
import argparse
import hashlib
import json
from pathlib import Path
import sys


class ModelViolation(Exception):
    def __init__(self, code, detail):
        super().__init__(detail)
        self.code = code
        self.detail = detail


def require(condition, code, detail):
    if not condition:
        raise ModelViolation(code, detail)


def listed_pairs(model, key):
    return {frozenset(pair) for pair in model.get(key, []) if len(pair) == 2}


def sha256(data):
    return hashlib.sha256(data).hexdigest()


def verify_sources(repo, manifest):
    verified = []
    for source in manifest["sources"]:
        path = repo / source["path"]
        if not path.is_file():
            raise SystemExit(
                f"Prerequisito ausente: {path}; requiere la copia local fijada "
                f"de {source['id']} ({source['version']}). No se consulta la red."
            )
        actual = sha256(path.read_bytes())
        if actual != source["sha256"]:
            raise SystemExit(
                f"Prerequisito no coincide: {path}; SHA-256 observado {actual}, "
                f"esperado {source['sha256']}. No se consulta la red."
            )
        verified.append({
            "id": source["id"],
            "version": source["version"],
            "path": source["path"],
            "sha256": actual,
            "match": True,
        })
    return verified


def check_pro(model):
    rits = set(model["role_in_time"])
    agents = set(model["agents"])
    roles = set(model["roles"])
    intervals = set(model["intervals"])
    require(rits, "pro_no_role_in_time", "La interpretación no contiene RoleInTime.")
    require(
        rits.issubset(set(model["value_in_time"]))
        and set(model["value_in_time"]).issubset(set(model["time_indexed_situation"])),
        "pro_subclass_membership",
        "La interpretación no respeta RoleInTime ⊆ ValueInTime ⊆ TimeIndexedSituation.",
    )
    require(
        all(denotation in rits for denotation in model["names"].values()),
        "pro_bad_name_denotation",
        "Cada nombre debe denotar un individuo RoleInTime.",
    )

    for rit in rits:
        holders = list(model["holders"].get(rit, []))
        require(
            all(holder in agents for holder in holders),
            "pro_holder_range",
            f"Cada valor de pro:isHeldBy debe pertenecer a foaf:Agent por su rango: {holders}.",
        )
        agent_holders = set(holders)
        if len(agent_holders) > 1:
            require(
                all(
                    frozenset((left, right)) in listed_pairs(model, "explicitly_distinct_agents")
                    for i, left in enumerate(sorted(agent_holders))
                    for right in sorted(agent_holders)[i + 1 :]
                ),
                "pro_negative_requires_distinct_agents",
                "El control de cardinalidad debe declarar portadores distintos en su interpretación finita.",
            )
        require(
            len(agent_holders) == 1,
            "pro_holder_qualified_cardinality",
            f"{rit} debe tener exactamente un valor pro:isHeldBy que sea foaf:Agent; observados {agent_holders}.",
        )

        role_values = list(model["with_role"].get(rit, []))
        require(
            len(role_values) >= 1,
            "pro_role_existential",
            f"{rit} no tiene valor para pro:withRole.",
        )
        distinct_roles = listed_pairs(model, "explicitly_distinct_roles")
        unique_roles = set(role_values)
        if len(unique_roles) > 1:
            require(
                all(
                    frozenset((left, right)) in distinct_roles
                    for i, left in enumerate(sorted(unique_roles))
                    for right in sorted(unique_roles)[i + 1 :]
                ),
                "pro_negative_requires_distinct_roles",
                "El control de funcionalidad debe declarar valores de rol distintos en su interpretación finita.",
            )
            raise ModelViolation(
                "pro_with_role_functional",
                f"{rit} tiene varios valores que denotan objetos distintos para pro:withRole: {role_values}.",
            )
        require(
            all(value in roles for value in role_values),
            "pro_role_range",
            f"Un valor de pro:withRole no pertenece a pro:Role en la interpretación: {role_values}.",
        )

        contexts = list(model["relates_to_entity"].get(rit, []))
        require(
            len(contexts) >= 1,
            "pro_context_existential",
            f"{rit} no tiene valor para pro:relatesToEntity.",
        )

        times = list(model["at_time"].get(rit, []))
        require(
            len(times) >= 1,
            "pro_interval_existential",
            f"{rit} no tiene valor para tvc:atTime.",
        )
        require(
            all(interval in intervals for interval in times),
            "pro_interval_range",
            f"Todos los valores de tvc:atTime deben estar tipados como ti:TimeInterval: {times}.",
        )

    for interval, dates in model.get("interval_dates", {}).items():
        require(
            interval in intervals,
            "pro_date_subject_not_interval",
            f"ti:hasIntervalDate está aplicado a un individuo no tipado como intervalo: {interval}.",
        )
        for value in dates:
            require(
                value.get("datatype") == "xsd:dateTime",
                "pro_interval_date_datatype",
                f"ti:hasIntervalDate debe tener valor xsd:dateTime: {value}.",
            )
    return True


def pro_signature(model, name):
    rit = model["names"][name]
    return (
        tuple(sorted(model["holders"].get(rit, []))),
        tuple(sorted(model["with_role"].get(rit, []))),
        tuple(sorted(model["relates_to_entity"].get(rit, []))),
        tuple(sorted(model["at_time"].get(rit, []))),
    )


def check_pso(model):
    sits = set(model["status_in_time"])
    statuses = set(model["statuses"])
    holder_objects = set(model["holder_objects"])
    intervals = set(model["intervals"])
    events = set(model["events"])
    require(sits, "pso_no_status_in_time", "La interpretación no contiene StatusInTime.")
    require(
        sits.issubset(set(model["value_in_time"]))
        and set(model["value_in_time"]).issubset(set(model["time_indexed_situation"])),
        "pso_subclass_membership",
        "La interpretación no respeta StatusInTime ⊆ ValueInTime ⊆ TimeIndexedSituation.",
    )

    for sit in sits:
        holders = set(model["holders"].get(sit, []))
        require(
            len(holders) == 1 and next(iter(holders)) in holder_objects,
            "pso_holder_cardinality",
            f"{sit} debe tener exactamente un valor para pso:isStatusHeldBy; observados {sorted(holders)}.",
        )
        status_values = list(model["with_status"].get(sit, []))
        require(
            len(status_values) >= 1,
            "pso_status_existential",
            f"{sit} no tiene valor para pso:withStatus.",
        )
        require(
            all(value in statuses for value in status_values),
            "pso_status_range",
            f"Un valor de pso:withStatus no está tipado como pso:Status: {status_values}.",
        )
        times = list(model["at_time"].get(sit, []))
        require(
            len(times) >= 1,
            "pso_interval_existential",
            f"{sit} no tiene valor para tvc:atTime.",
        )
        require(
            all(interval in intervals for interval in times),
            "pso_interval_range",
            f"Todos los valores de tvc:atTime deben estar tipados como ti:TimeInterval: {times}.",
        )
        acquisitions = list(model["acquired_as_consequence_of"].get(sit, []))
        require(
            len(acquisitions) >= 1,
            "pso_acquisition_existential",
            f"{sit} no tiene valor para pso:isAcquiredAsConsequenceOf.",
        )
        require(
            all(event in events for event in acquisitions),
            "pso_acquisition_event_range",
            f"Un valor de adquisición no pertenece a part:Event: {acquisitions}.",
        )
        losses = list(model["lost_as_consequence_of"].get(sit, []))
        require(
            all(event in events for event in losses),
            "pso_loss_event_range",
            f"Un valor de pérdida no pertenece a part:Event: {losses}.",
        )

    for interval, dates in model.get("interval_dates", {}).items():
        require(
            interval in intervals,
            "pso_date_subject_not_interval",
            f"ti:hasIntervalDate está aplicado a un individuo no tipado como intervalo: {interval}.",
        )
        for value in dates:
            require(
                value.get("datatype") == "xsd:dateTime",
                "pso_interval_date_datatype",
                f"ti:hasIntervalDate debe tener valor xsd:dateTime: {value}.",
            )
    return True


def expect_rejected(identifier, family, model, expected_code):
    try:
        (check_pro if family == "PRO" else check_pso)(model)
    except ModelViolation as exc:
        if exc.code != expected_code:
            raise AssertionError(
                f"{identifier}: se esperaba {expected_code}, se obtuvo {exc.code}: {exc.detail}"
            )
        return {"id": identifier, "rejected": True, "reason_code": exc.code}
    raise AssertionError(f"{identifier}: una estructura negativa fue aceptada.")


def run(repo, artifact_dir):
    manifest = json.loads((artifact_dir / "manifest.json").read_text())
    cases = json.loads((artifact_dir / "cases.json").read_text())
    sources = verify_sources(repo, manifest)

    pro_same = cases["pro"]["same_denotation"]
    pro_different = cases["pro"]["different_denotation"]
    check_pro(pro_same)
    check_pro(pro_different)
    same_signature = pro_signature(pro_same, "rit_a")
    different_signatures_equal = (
        pro_signature(pro_different, "rit_a")
        == pro_signature(pro_different, "rit_b")
    )
    require(
        pro_same["names"]["rit_a"] == pro_same["names"]["rit_b"],
        "pro_same_hypothesis",
        "El caso de identidad no denota ambos nombres al mismo individuo.",
    )
    require(
        pro_different["names"]["rit_a"] != pro_different["names"]["rit_b"],
        "pro_different_hypothesis",
        "El caso de diferencia no denota los nombres a individuos distintos.",
    )
    require(
        different_signatures_equal,
        "pro_attribute_projection_differs",
        "Las proyecciones de portador/rol/contexto/intervalo no son iguales.",
    )
    require(
        same_signature == pro_signature(pro_same, "rit_b"),
        "pro_same_projection_differs",
        "Los nombres co-denotados no tienen la misma proyección.",
    )

    pso_acquire_lose = cases["pso"]["acquire_and_lose_without_order"]
    pso_without_loss = cases["pso"]["without_explicit_loss"]
    pso_owa = cases["pso"]["open_world_anonymous_acquisition_completion"]
    check_pso(pso_acquire_lose)
    check_pso(pso_without_loss)
    check_pso(pso_owa)
    require(
        not pso_acquire_lose["event_order"] and not pso_acquire_lose["successor_status"],
        "pso_order_or_successor_added",
        "El testigo PSO debía omitir las relaciones de orden y sucesión.",
    )

    negatives = [
        expect_rejected(
            "pro_two_distinct_role_fillers_conflict_with_functional_withRole",
            "PRO",
            cases["pro"]["different_roles_negative"],
            "pro_with_role_functional",
        ),
        expect_rejected(
            "pro_two_agent_holders_conflict_with_qualified_cardinality_one",
            "PRO",
            cases["pro"]["two_holders_negative"],
            "pro_holder_qualified_cardinality",
        ),
        expect_rejected(
            "pro_closed_finite_structure_without_interval",
            "PRO",
            cases["pro"]["no_interval_negative"],
            "pro_interval_existential",
        ),
        expect_rejected(
            "pso_closed_finite_structure_without_acquisition_event",
            "PSO",
            cases["pso"]["no_acquisition_negative"],
            "pso_acquisition_existential",
        ),
    ]

    return {
        "source_checks": sources,
        "pro": {
            "same_denotation_is_a_witness": True,
            "different_denotation_is_a_witness": True,
            "different_denotation_attributes_equal": different_signatures_equal,
            "equal_attributes": {
                "holder": list(pro_signature(pro_different, "rit_a")[0]),
                "role": list(pro_signature(pro_different, "rit_a")[1]),
                "context": list(pro_signature(pro_different, "rit_a")[2]),
                "interval": list(pro_signature(pro_different, "rit_a")[3]),
            },
        },
        "pso": {
            "acquisition_and_loss_with_no_order_or_successor_edges_is_a_witness": True,
            "witness_has_zero_event_order_edges": len(pso_acquire_lose["event_order"]) == 0,
            "witness_has_zero_successor_status_edges": len(pso_acquire_lose["successor_status"]) == 0,
            "absence_of_explicit_loss_is_allowed_by_selected_local_constraints": True,
            "anonymous_acquisition_completion_is_a_finite_witness": True,
        },
        "negative_controls": negatives,
        "interpretation_limit": (
            "Solo se consideran testigos finitos de restricciones locales seleccionadas. Este script no analiza OWL ni actúa como razonador; "
            "no resuelve las importaciones ni las ontologías completas. El rechazo de una estructura finita cerrada no vuelve "
            "insatisfacible un grafo RDF de mundo abierto por la mera omisión de una afirmación."
        ),
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--repo", required=True, help="copia de trabajo que contiene los archivos Turtle locales fijados")
    args = parser.parse_args()
    artifact_dir = Path(__file__).resolve().parent
    repo = Path(args.repo).resolve()
    result = run(repo, artifact_dir)
    print(json.dumps(result, indent=2, ensure_ascii=False, sort_keys=True))


if __name__ == "__main__":
    main()
