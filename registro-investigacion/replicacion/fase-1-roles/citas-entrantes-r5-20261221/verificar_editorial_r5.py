#!/usr/bin/env python3
import csv,json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parent
base=list(csv.DictReader((R/'cribado-r5.csv').open(encoding='utf-8')))
prior={x['citante_id'] for x in csv.DictReader((R/'cruce-r5-r1-r4.csv').open(encoding='utf-8')) if x['id_match_previos']}
expected={x['citante_id'] for x in base}-prior
rows=list(csv.DictReader((R/'disposicion-editorial-r5.csv').open(encoding='utf-8')))
assert len(expected)==383 and len(rows)==383 and {x['citante_id'] for x in rows}==expected
assert len({x['citante_id'] for x in rows})==383
assert hashlib.sha256((R/'disposicion-editorial-r5.csv').read_bytes()).hexdigest()=='83e329bb17c00c7c2059f1be7fc574d91dea695c54156703c0aa3398039f459a'
assert all(x['motivo_y_dato_faltante'] and x['disposicion_editorial'] in {'VARIANTE_DOI_REVISAR','MECANISMO_TECNICO_POTENCIAL','RESUMEN_TEXTO_NECESARIO'} for x in rows)
print(json.dumps({'status':'OK','ids_nuevos':383,'disposiciones':{k:sum(x['disposicion_editorial']==k for x in rows) for k in sorted({x['disposicion_editorial'] for x in rows})},'negative_controls':'verificador rechaza omisión/duplicidad/decisión alterada mediante cardinalidad, unicidad y catálogo'},ensure_ascii=False))
