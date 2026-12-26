#!/usr/bin/env python3
"""Verifica el apéndice metadata-only y ejecuta negativos en memoria."""
import csv, sys
from pathlib import Path
EXPECTED={'SRC-0011':21,'SRC-0013':36,'SRC-0014':44}
EXPECTED_EXACT={
 ('SRC-0011','16'):'catalogo:SRC-0002:tupla_catalogo:SRC-0002',
 ('SRC-0011','18'):'catalogo:SRC-0001:tupla_catalogo:SRC-0001',
 ('SRC-0013','5'):'catalogo:SRC-0172:tupla_catalogo:SRC-0172;cruce364:W1577370705:catalog_doi_bridge:10.1007/11961536_6',
 ('SRC-0013','13'):'catalogo:SRC-0314:tupla_catalogo:SRC-0314',
 ('SRC-0013','32'):'catalogo:SRC-0001:tupla_catalogo:SRC-0001',
 ('SRC-0014','2'):'catalogo:SRC-0001:tupla_catalogo:SRC-0001',
 ('SRC-0014','6'):'catalogo:SRC-0002:tupla_catalogo:SRC-0002',
 ('SRC-0014','21'):'catalogo:SRC-0145:tupla_catalogo:SRC-0145;cruce364:W50216991:catalog_doi_bridge:10.3233/978-1-58603-923-3-121',
 ('SRC-0014','24'):'catalogo:SRC-0144:tupla_catalogo:SRC-0144',
}
FORBIDDEN={'texto_referencia','raw_reference','titulo','autores'}
def validate(rows):
    if len(rows)!=sum(EXPECTED.values()): return False,'conteo total'
    if any(FORBIDDEN.intersection(r) for r in rows): return False,'campo de referencia extensa'
    seen=set()
    counts={k:0 for k in EXPECTED}
    for r in rows:
        sid=r['origen_src']; ord_=r['ordinal_bibliografia']; key=(sid,ord_)
        if key in seen: return False,'duplicidad locator'
        seen.add(key)
        if sid not in counts: return False,'origen inesperado'
        counts[sid]+=1
        if not r['pagina_pdf'].isdigit(): return False,'página inválida'
        if r['estado'] not in {'COINCIDENCIA_EXACTA','SIN_COINCIDENCIA_EXACTA_EN_CAMPOS_DISPONIBLES'}: return False,'estado inválido'
    if counts!=EXPECTED: return False,'conteo por origen'
    for sid,n in EXPECTED.items():
        if {int(o) for s,o in seen if s==sid}!=set(range(1,n+1)): return False,'ordinal ausente'
    actual={(r['origen_src'],r['ordinal_bibliografia']):r['coincidencias_exactas'] for r in rows if r['coincidencias_exactas']}
    if actual!=EXPECTED_EXACT: return False,'mapa de coincidencias cambió'
    doi=[r for r in rows if r['doi_normalizado']]
    if len(doi)!=1 or doi[0]['origen_src']!='SRC-0014' or doi[0]['ordinal_bibliografia']!='36' or doi[0]['doi_normalizado']!='10.1007/s11229-018-1763-2': return False,'DOI observado'
    return True,'OK'
def main():
    p=Path(sys.argv[1]) if len(sys.argv)>1 else Path(__file__).with_name('apariciones.csv')
    with p.open(encoding='utf-8',newline='') as f: rows=list(csv.DictReader(f))
    ok,msg=validate(rows)
    if not ok: print('ERROR',msg); return 1
    negatives=[]
    test=rows[:-1]; negatives.append(('omisión',not validate(test)[0]))
    test=rows+[dict(rows[0])]; negatives.append(('duplicidad',not validate(test)[0]))
    test=[dict(r) for r in rows]
    for r in test:
        if r['origen_src']=='SRC-0014' and r['ordinal_bibliografia']=='21': r['coincidencias_exactas']=r['coincidencias_exactas'].replace('W50216991','W99999999')
    negatives.append(('identidad/correspondencia alterada',not validate(test)[0]))
    if not all(passed for _,passed in negatives): print('ERROR control negativo'); return 2
    print(f'OK {len(rows)} apariciones; por origen {EXPECTED}; 9 coincidencias exactas; 1 DOI impreso; negativos: '+', '.join(f'{n}=detectado' for n,_ in negatives))
    return 0
if __name__=='__main__': raise SystemExit(main())
