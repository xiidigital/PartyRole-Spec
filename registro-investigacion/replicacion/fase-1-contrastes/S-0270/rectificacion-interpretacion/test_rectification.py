#!/usr/bin/env python3
"""Valida una rectificación acotada sin mutar mensaje ni episodio ajeno."""
import copy
import json
from datetime import datetime
from pathlib import Path

data = json.loads(Path(__file__).with_name("rectificacion_sintetica.json").read_text(encoding="utf-8"))
message_snapshots = copy.deepcopy(data["source_messages"])
untouched_message = copy.deepcopy(next(m for m in data["source_messages"] if m["message_id"] == "M-02"))
untouched_interpretation = copy.deepcopy(next(i for i in data["interpretations"] if i["interpretation_id"] == "I-03"))


def time(value):
    return datetime.fromisoformat(value.replace("Z", "+00:00"))


def validate(case, originals, untouched_message_snapshot, untouched_interpretation_snapshot):
    messages = {item["message_id"]: item for item in case["source_messages"]}
    if len(messages) != len(case["source_messages"]):
        raise ValueError("identificadores de mensaje repetidos")
    if case["source_messages"] != originals:
        raise ValueError("mensajes fuente alterados")

    message_a, message_b = case["source_messages"]
    if message_a["text"] != message_b["text"] or message_a["episode_id"] == message_b["episode_id"]:
        raise ValueError("se requieren mensajes idénticos en episodios distintos")
    if messages.get("M-02") != untouched_message_snapshot:
        raise ValueError("se alteró el mensaje del episodio ajeno")

    interpretations = {item["interpretation_id"]: item for item in case["interpretations"]}
    if len(interpretations) != len(case["interpretations"]):
        raise ValueError("identificadores de interpretación repetidos")
    if interpretations.get("I-03") != untouched_interpretation_snapshot:
        raise ValueError("se alteró la interpretación del episodio ajeno")

    if len(case["rectifications"]) != 1:
        raise ValueError("se esperaba una rectificación")
    rectification = case["rectifications"][0]
    prior = interpretations.get(rectification["prior_interpretation_id"])
    corrected = interpretations.get(rectification["new_interpretation_id"])
    if prior is None or corrected is None or prior["interpretation_id"] == corrected["interpretation_id"]:
        raise ValueError("la rectificación debe conservar y enlazar dos interpretaciones distintas")
    source_message = messages.get(rectification["source_message_id"])
    if source_message is None or prior["source_message_id"] != source_message["message_id"] or corrected["source_message_id"] != source_message["message_id"]:
        raise ValueError("la rectificación y ambas interpretaciones deben apuntar al mismo mensaje")
    if prior["episode_id"] != source_message["episode_id"] or corrected["episode_id"] != source_message["episode_id"]:
        raise ValueError("la rectificación debe permanecer dentro del episodio fuente")

    sent_at = time(source_message["sent_at"])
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


validate(data, message_snapshots, untouched_message, untouched_interpretation)
negative_overwrite = copy.deepcopy(data)
negative_overwrite["source_messages"][0]["text"] = "P tiene asignado el rol de mediador."
try:
    validate(negative_overwrite, message_snapshots, untouched_message, untouched_interpretation)
except ValueError as exc:
    assert str(exc) == "mensajes fuente alterados"
else:
    raise AssertionError("se debió rechazar la sobrescritura del mensaje fuente")

negative_cross_episode = copy.deepcopy(data)
negative_cross_episode["rectifications"][0]["new_interpretation_id"] = "I-03"
try:
    validate(negative_cross_episode, message_snapshots, untouched_message, untouched_interpretation)
except ValueError:
    pass
else:
    raise AssertionError("se debió rechazar la rectificación cruzada al episodio E-02")

print("PASS: M-01 e I-01 preservados; R-01 solo rectifica E-01; M-02 e I-03 de E-02 permanecen idénticos.")
print("PASS (negativo): se rechazan la sobrescritura del mensaje y el enlace de rectificación a otro episodio.")
