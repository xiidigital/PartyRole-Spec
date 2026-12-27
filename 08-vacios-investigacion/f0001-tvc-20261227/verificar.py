"""Cotejo de documentos y anclas locales. Sin ejecución de reglas."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess

D = Path(__file__).resolve().parent
ROOT = D.parents[1]


def check(test, field):
    if not test:
        raise ValueError(field)


def sha(b):
    return hashlib.sha256(b).hexdigest()


def blob(b):
    return hashlib.sha1(b'blob %d\0' % len(b) + b).hexdigest()


def mark(data, n, expected):
    check(expected in data.decode().splitlines()[n-1], (n, expected))


def verify(b, m):
    check(len(b) == m['bytes'], 'bytes')
    check(sha(b) == m['sha256'] and blob(b) == m['blob'], 'huella')
    for line, text in [(31, f"<{m['iri']}> a owl:Ontology"),
                       (125, f"dcterms:license <{m['licencia']}>"),
                       (138, 'owl:versionIRI literal:2026-10-05'),
                       (139, 'owl:versionInfo "' + m['versionInfo'] + '"'),
                       (164, 'range tvc:ValueInTime'), (186, 'domain tvc:ValueInTime'),
                       (205, 'domain tvc:ValueInTime'), (266, 'range time:TemporalEntity'),
                       (301, 'onProperty tvc:withValue'), (304, 'onProperty tvc:atTime'),
                       (308, 'onProperty tvc:withinContext'), (322, 'classPredicate ti:TimeInterval'),
                       (327, 'propertyPredicate tvc:atTime'), (333, 'propertyPredicate tisit:atTime'),
                       (340, 'classPredicate tvc:ValueInTime'), (345, 'propertyPredicate tisit:atTime'),
                       (351, 'propertyPredicate tvc:atTime')]:
        mark(b, line, text)
    for token in ('owl:hasKey', 'owl:disjointWith', 'owl:AllDisjointClasses',
                  'owl:disjointUnionOf', 'owl:FunctionalProperty',
                  'owl:InverseFunctionalProperty', 'cardinality'):
        check(token.lower() not in b.decode().lower(), token)


raw = (D / 'manifest.json').read_bytes()
check(sha(raw) == 'da7f735b6beedf7b06363bc79a083d667770138a783a7665dcd2febbe62ddc18', 'manifest')
m = json.loads(raw)
for path, oid in m['anclas'].items():
    old = subprocess.check_output(['git', 'show', m['base'] + ':' + path], cwd=ROOT)
    check(blob(old) == oid, path)
    if path.endswith('.ttl'):
        check((ROOT / path).read_bytes() == old, path)
        if '0416' in path:
            mark(old, 919, 'domain tvc:ValueInTime')
            mark(old, 843, 'tisit:atTime a owl:FunctionalProperty')
        else:
            mark(old, 1024, 'range tvc:ValueInTime')
            mark(old, 894, 'tisit:atTime a owl:FunctionalProperty')
with (ROOT / '02-bibliografia/fuentes.csv').open(encoding='utf-8', newline='') as file:
    rows = [r for r in csv.DictReader(file) if r['id'] == m['id']]
check(len(rows) == 1 and rows[0]['url'] == m['original'] and
      rows[0]['status'] == 'Documental complementaria fuera E-05', 'catálogo')
b = (ROOT / m['ruta']).read_bytes()
verify(b, m)
for bad, meta in [(b[:-1], m), (b'!' + b[1:], m), (b, dict(m, versionInfo='2')),
                  (b, dict(m, licencia='urn:incorrecta'))]:
    try:
        verify(bad, meta)
    except ValueError:
        continue
    raise RuntimeError('mutación aceptada')
print(m['id'], sha(b), '4 anclas y 4 controles negativos correctos')
