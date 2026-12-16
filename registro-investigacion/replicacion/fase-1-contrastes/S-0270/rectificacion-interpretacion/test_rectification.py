#!/usr/bin/env python3
"""Valida un ejemplo sintético de rectificación sin mutar la evidencia fuente."""
import copy
import json
from datetime import datetime
from pathlib import Path

data = json.loads(Path(__file__).with_name("rectificacion_sintetica.json").read_text(encoding="utf-8"))
source_snapshot = copy.deepcopy(data["source_message"])


def time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def validate(case, original_message):
    message = case["source_message"]
    if message != original_message:
        raise ValueError("el mensaje fuente fue sobrescrito")

    interpretations = {item["interpretation_id"]: item for item in case["interpretations"]}
    if len(interpretations) != len(case["interpretations"]):
        raise ValueError("identificadores de interpretación repetidos")

    if len(case["rectifications"]) != 1:
        raise ValueError("se esperaba una rectificación")
    rectification = case["rectifications"][0]
    prior = interpretations.get(rectification["prior_interpretation_id"])
    corrected = interpretations.get(rectification["new_interpretation_id"])
    if prior is None or corrected is None or prior["interpretation_id"] == corrected["interpretation_id"]:
        raise ValueError("la rectificación debe conservar y enlazar dos interpretaciones distintas")
    if rectification["source_message_id"] != message["message_id"]:
        raise ValueError("la rectificación no apunta al mensaje fuente")
    if prior["source_message_id"] != message["message_id"] or corrected["source_message_id"] != message["message_id"]:
        raise ValueError("las interpretaciones deben referir al mismo mensaje")

    sent_at = time(message["sent_at"])
    prior_at = time(prior["recorded_at"])
    rectified_at = time(rectification["recorded_at"])
    corrected_at = time(corrected["recorded_at"])
    if not sent_at < prior_at < rectified_at < corrected_at:
        raise ValueError("los tiempos de mensaje, interpretación y rectificación deben mantenerse separados y ordenados")
    if prior["classification"] != "assignment" or corrected["classification"] != "expectation":
        raise ValueError("el caso debe corregir la lectura de asignación a expectativa")
    if corrected.get("corrects_interpretation_id") != prior["interpretation_id"]:
        raise ValueError("la nueva interpretación debe enlazar la interpretación previa")
    if case["derived_relations"] != {"assignments": [], "exercises": []}:
        raise ValueError("la rectificación no puede inferir asignación ni ejercicio")


validate(data, source_snapshot)
negative = copy.deepcopy(data)
negative["source_message"]["text"] = "P tiene asignado el rol de mediador."
try:
    validate(negative, source_snapshot)
except ValueError as exc:
    assert str(exc) == "el mensaje fuente fue sobrescrito"
else:
    raise AssertionError("el caso negativo de sobrescritura debió rechazarse")

print("PASS: M-01 permanece idéntico; I-01 se conserva; R-01 enlaza I-01 con I-02; no se infieren asignación ni ejercicio.")
print("PASS (negativo): la sobrescritura del mensaje fuente se rechaza.")
