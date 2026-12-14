EXACT, CLOSE, BROAD, NARROW, RELATED = (
    "exactMatch", "closeMatch", "broadMatch", "narrowMatch", "relatedMatch"
)

def closure(seed):
    g = set(seed)
    changed = True
    while changed:
        before = len(g)
        # Propiedades de simetría registradas para este control.
        g |= {(b, p, a) for a, p, b in tuple(g) if p in {EXACT, RELATED}}
        # exactMatch transitiva.
        exact = {(a, b) for a, p, b in g if p == EXACT}
        g |= {(a, EXACT, c) for a, b in exact for x, c in exact if b == x}
        # exactMatch subpropiedad de closeMatch.
        g |= {(a, CLOSE, b) for a, p, b in tuple(g) if p == EXACT}
        # broadMatch y narrowMatch son inversas.
        g |= {(b, NARROW, a) for a, p, b in tuple(g) if p == BROAD}
        g |= {(b, BROAD, a) for a, p, b in tuple(g) if p == NARROW}
        changed = len(g) != before
    return g

g_exact = closure({("R", EXACT, "S"), ("S", EXACT, "T")})
exact_pairs = {(a, b) for a, p, b in g_exact if p == EXACT}
assert len(exact_pairs) == 9
assert {(a, b) for a in ("R", "S", "T") for b in ("R", "S", "T")} == exact_pairs
assert all((a, CLOSE, b) in g_exact for a, b in exact_pairs)
assert all((x, EXACT, x) in g_exact for x in ("R", "S", "T"))

g_close = closure({("U", CLOSE, "V"), ("V", CLOSE, "W")})
close_pairs = {(a, b) for a, p, b in g_close if p == CLOSE}
assert close_pairs == {("U", "V"), ("V", "W")}
assert ("U", "W") not in close_pairs

g_broad = closure({("X", BROAD, "Y")})
assert ("Y", NARROW, "X") in g_broad
assert not any(p == EXACT for _, p, _ in g_broad)

g_labels_only = closure(set())
assert not any(p == EXACT for _, p, _ in g_labels_only)

# Una asignación apunta a cada concepto; el cierre SKOS no crea igualdad de filas.
assignment_facts = {
    ("A1", "roleConcept", "R"), ("A1", "party", "P"),
    ("A2", "roleConcept", "T"), ("A2", "party", "P"),
}
combined = closure(g_exact | assignment_facts)
assert assignment_facts <= combined
assert ("A1", "sameAssignment", "A2") not in combined
assert ("A2", "sameAssignment", "A1") not in combined

print("exactMatch: 2 declarados, 9 pares en cierre (7 nuevos, 3 reflexivos)")
print("closeMatch-chain: 2 declarados, ningún enlace de extremos derivado")
print("broad/narrow: 1 inversa derivada; 0 exactMatch")
print("label-only: 0 exactMatch; asignaciones: 2 IDs preservados, 0 fusiones")

expected_observed = [
    ("exact-chain", "9 exact; 7 nuevos; 3 reflexivos; 9 close",
     f"{len(exact_pairs)} exact; {len(exact_pairs)-2} nuevos; "
     f"{sum(1 for x in ('R', 'S', 'T') if (x, x) in exact_pairs)} reflexivos; "
     f"{sum(1 for a, p, b in g_exact if p == CLOSE)} close"),
    ("close-chain", "2 pares declarados; 0 enlace U/W",
     f"{len(close_pairs)} pares declarados; {int(('U', 'W') in close_pairs)} enlace U/W"),
    ("broad-inverse", "1 Y narrow X; 0 exact",
     f"{int(('Y', NARROW, 'X') in g_broad)} Y narrow X; "
     f"{sum(1 for _, p, _ in g_broad if p == EXACT)} exact"),
    ("label-only", "0 exact", f"{sum(1 for _, p, _ in g_labels_only if p == EXACT)} exact"),
    ("assignment-identity", "4 facts; A1/A2 distinct; 0 merge",
     f"{len(assignment_facts)} facts; A1/A2 distinct; "
     f"{int(('A1', 'sameAssignment', 'A2') in combined)} merge"),
]
for case, expected, observed in expected_observed:
    assert expected == observed, (case, expected, observed)
    print(f"CASO {case} | esperado: {expected} | observado: {observed}")
assert len(expected_observed) == 5
print("CASOS: 5; aserciones: todas aprobadas")
