cases = [
    ("D1", "compradora", {"compradora", "default declarado aplicable"}, set(), "sustentada"),
    ("D2", "compradora", {"campo rol ausente"}, set(), "no sustentada"),
    ("C1", "contraparte inexistente/no requerida", {"contraparte omitida", "omisión permitida"}, set(), "no sustentada"),
    ("C2", "contraparte no requerida en esta operación", {"contraparte no requerida en esta operación"}, set(), "sustentada"),
    ("C3", "esta fuente no especifica contraparte", {"esta fuente no especifica contraparte"}, set(), "sustentada"),
    ("G1", "P tiene rol individual de G", {"G tiene rol compradora", "P pertenece a G"}, set(), "no sustentada"),
    ("G2", "P actuó por G en A durante T", {"G tiene rol compradora"}, {}, "enriquecida"),
    ("P1", "P tiene mandato de G", {"política devolvió Permit a P para recurso y acción"}, set(), "no sustentada"),
    ("P2", "política devolvió Permit para esta petición", {"política devolvió Permit para esta petición"}, set(), "sustentada"),
    ("P3", "M afirma mandato P por G para A en T", {"política devolvió Permit"}, {}, "enriquecida"),
    ("I1", "partyId P identifica parte P bajo esquema S", {"partyId P identifica parte P bajo esquema S"}, set(), "sustentada"),
    ("I2", "equivalencia exacta por etiqueta similar", {"etiquetas solo parecidas; equivalencia no verificada"}, set(), "no sustentada"),
    ("I3", "propuesta de correspondencia, no exacta", {"etiquetas difieren"}, {}, "enriquecida"),
]

def classify(claim, source, additional):
    if claim in source:
        return "sustentada"
    if claim in additional and additional[claim].strip():
        return "enriquecida"
    return "no sustentada"

# La clave declara la proposición añadida; el valor registra procedencia,
# actores/alcance y límites. El ensayo comprueba que el registro no esté vacío,
# pero no autentica ni evalúa la verdad de esa evidencia.
cases[6] = (cases[6][0], "constancia atestigua que P actuó por G en A durante T",
            cases[6][2], {"constancia atestigua que P actuó por G en A durante T": "E-G2; P, G, A, rol y T; solo actuación"}, cases[6][4])
cases[9] = (cases[9][0], "M afirma mandato P por G para A en T",
            cases[9][2], {"M afirma mandato P por G para A en T": "E-P3; M identificado; P, G, A y T; solo afirmación documental"}, cases[9][4])
cases[12] = (cases[12][0], "mapeo de etiquetas propuesto, no equivalencia exacta",
             cases[12][2], {"mapeo de etiquetas propuesto, no equivalencia exacta": "E-I3; fuente, versión, alcance y estado no verificado"}, cases[12][4])

counts = {"sustentada": 0, "enriquecida": 0, "no sustentada": 0}
for case_id, claim, source, additional, expected in cases:
    actual = classify(claim, source, additional)
    assert actual == expected, (case_id, actual, expected)
    counts[actual] += 1
    print(f"{case_id}: {actual}")
assert len(cases) == 13
assert counts == {"sustentada": 5, "enriquecida": 3, "no sustentada": 5}
print("TOTAL", len(cases), counts)
