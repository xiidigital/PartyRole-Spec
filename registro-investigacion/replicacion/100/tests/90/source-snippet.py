def dictamen(antes, despues, operacion, lectura_confirmada):
    if not lectura_confirmada:
        return "INDETERMINADO: falta lectura antes/después"
    if antes["party_id"] != despues["party_id"]:
        return "NO INVARIANTE: cambió party_id"
    if antes["asignacion_id"] != despues["asignacion_id"]:
        return "NO INVARIANTE: cambió asignacion_id"
    return "INVARIANTE OBSERVADA para esta operación"

base = {"party_id": "P-1", "asignacion_id": "A-1",
        "estado": "activa", "inicio": "2026-01-01", "fin": None}
correccion = {**base, "inicio": "2026-01-02"}
cese = {**base, "estado": "inactiva", "fin": "2026-01-31"}
reactivacion_mismo_id = {**base, "estado": "activa",
                         "inicio": "2026-03-01", "fin": None}
reactivacion_nueva = {**reactivacion_mismo_id, "asignacion_id": "A-2"}

casos = [
    ("corrección", base, correccion),
    ("cese", base, cese),
    ("reactivación mismo id", cese, reactivacion_mismo_id),
    ("reactivación nuevo id", cese, reactivacion_nueva),
]
for nombre, antes, despues in casos:
    salida = dictamen(antes, despues, nombre, lectura_confirmada=False)
    print(nombre, "=>", salida)
    assert salida == "INDETERMINADO: falta lectura antes/después"

# Controles del clasificador con observaciones ficticias confirmadas:
assert dictamen(base, correccion, "corrección", True) == \
       "INVARIANTE OBSERVADA para esta operación"
assert dictamen(base, {**correccion, "asignacion_id": "A-2"},
                "corrección", True) == "NO INVARIANTE: cambió asignacion_id"
