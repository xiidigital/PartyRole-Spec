"""Control documental local de #3. No resuelve URI ni importa ontologías."""
import csv
import hashlib
import json
from pathlib import Path
import subprocess

D = Path(__file__).resolve().parent
ROOT = D.parents[1]


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def sha(data):
    return hashlib.sha256(data).hexdigest()


def verify(data, f):
    check(len(data) == f['bytes'], 'longitud')
    check(sha(data) == f['sha256'], 'SHA-256')
    check(hashlib.sha1(b'blob %d\0' % len(data) + data).hexdigest() == f['blob'], 'Git')
    text = data.decode()
    p = f['iri'].split('/')[-1]
    for token in [f"<{f['iri']}> a owl:Ontology", f"dcterms:license <{f['licencia']}>",
                  f"owl:versionIRI {p}:2026-11-12", f'owl:versionInfo "{f["version"]}"',
                  'owl:onProperty tvc:atTime', 'tisit:atTime a owl:FunctionalProperty',
                  'owl:someValuesFrom ti:TimeInterval']:
        check(token in text, token)
    for token in ['owl:hasKey', 'owl:InverseFunctionalProperty', 'owl:disjointWith',
                  'owl:AllDisjointClasses', 'owl:disjointUnionOf']:
        check(token not in text, token)
    if p == 'pro':
        check('pro:withRole a owl:FunctionalProperty' in text and
              'owl:qualifiedCardinality "1"' in text, p)
    else:
        check('owl:cardinality "1"' in text and 'owl:someValuesFrom part:Event' in text
              and 'owl:onProperty pso:isLostAsConsequenceOf' not in text, p)


raw = (D / 'manifest.json').read_bytes()
check(sha(raw) == '98cbc7c4ca8d6f40b731ad8bb8e5309ffafafee649511d3085a86a6486b1c73c', 'manifest')
m = json.loads(raw)
for path, oid in m['anclas'].items():
    got = subprocess.check_output(['git', 'rev-parse', m['base'] + ':' + path], cwd=ROOT)
    check(got.decode().strip() == oid, path)
with (ROOT / '02-bibliografia/fuentes.csv').open(encoding='utf-8', newline='') as file:
    rows = list(csv.DictReader(file))
for f in m['archivos']:
    matches = [r for r in rows if r['id'] == f['id']]
    check(len(matches) == 1 and matches[0]['url'] == f['original'] and
          matches[0]['status'] == 'Documental complementaria fuera E-05', f['id'])
    data = (ROOT / f['ruta']).read_bytes()
    verify(data, f)
    for bad, meta in [(data[:-1], f), (b'!' + data[1:], f),
                      (data, dict(f, licencia='urn:incorrecta')),
                      (data, dict(f, version='0'))]:
        try:
            verify(bad, meta)
        except ValueError:
            continue
        raise RuntimeError('mutación aceptada')
    print(f['id'], len(data), sha(data), '4 negativos rechazados')
print('6 anclas de #426 y 2 complementos verificados')
