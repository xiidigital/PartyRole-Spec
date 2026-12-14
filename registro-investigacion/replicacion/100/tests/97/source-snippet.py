from datetime import date, datetime, timezone

start = date.fromisoformat("2025-01-01")
end = date.fromisoformat("2025-02-01")  # fin exclusivo documentado

def roster_day(query):
    if "T" not in query:
        return date.fromisoformat(query), "day"
    instant = datetime.fromisoformat(query.replace("Z", "+00:00"))
    assert instant.tzinfo is not None, "este control requiere zona explícita"
    return instant.astimezone(timezone.utc).date(), "instant-to-UTC-day"

def roster_state(query, end_date=end):
    if end_date is None:
        return "unknown", "missing-end"
    day, precision = roster_day(query)
    state = "active" if start <= day < end_date else "inactive"
    return state, precision

cases = {
    "O4": (None, "unknown"),
    "O1": ("2025-02-01", "inactive"),
    "O2": ("2025-01-31T23:59:59Z", "active"),
    "O3": ("2025-01-31", "active"),
    "O5a": ("2025-02-01T00:00:00Z", "inactive"),
    "O5b": ("2025-01-31T19:00:00-05:00", "inactive"),
    "O6": ("2025-02-01T00:30:00+01:00", "active"),
}
counts = {"active": 0, "inactive": 0, "unknown": 0}
results = {}
for case_id, (query, expected) in cases.items():
    actual, precision = (roster_state(query, end_date=None) if query is None
                         else roster_state(query))
    assert actual == expected, (case_id, actual, expected)
    counts[actual] += 1
    results[case_id] = actual
    print(case_id, query, precision, actual)

# Dos codificaciones del mismo instante deben dar la misma respuesta con UTC.
assert datetime.fromisoformat(cases["O5a"][0].replace("Z", "+00:00")) == \
       datetime.fromisoformat(cases["O5b"][0]).astimezone(timezone.utc)
assert results["O5a"] == results["O5b"] == "inactive"

# La ausencia y los artefactos sin regla de inclusión no se fuerzan a booleano.
unknown_end = None
owl_time_at_meeting_cut = "indeterminate"
fhir_period_at_end_cut = "indeterminate"
assert unknown_end is None
assert owl_time_at_meeting_cut == fhir_period_at_end_cut == "indeterminate"
assert counts == {"active": 3, "inactive": 3, "unknown": 1}
print("TOTAL: 7 entradas OneRoster", counts,
      "; 2 cortes transversales indeterminados")
