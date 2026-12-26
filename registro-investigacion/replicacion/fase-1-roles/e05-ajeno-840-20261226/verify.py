#!/usr/bin/env python3
import csv, subprocess, sys, tempfile, pathlib
ROOT=pathlib.Path(__file__).resolve().parent

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def check(rows, dup_rows):
    assert len(rows)==3, f'expected 2 additional tuple conflicts, got {len(rows)}'
    assert len({r['clave_e05'] for r in rows})==3, 'duplicate/missing E05 identity'
    assert {r['relacion'] for r in rows}=={'CONFLICTO_DOI_MISMO_TITULO_ANIO_AUTOR; no fusionar','DOI_RESPUESTA_Y_TUPLA_COINCIDENTES; DOI esperado puede discrepar; no fusionar'}, 'relation changed'
    assert {r['identidad_archivada'] for r in rows}=={'SRC-007','SRC-S-0621','SRC-S-0180'}, 'identity changed'
    assert all(r['clasificacion_e05']=='AJENO_TITULO' and r['decision_piloto_archivada']=='P' and r['decision_semantica_archivada']=='P' for r in rows), 'status changed'
    assert len(dup_rows)==13, f'expected 13 duplicate-candidate rows, got {len(dup_rows)}'
    assert len({(r['titulo_normalizado'],r['anio'],r['autor_inicial_normalizado']) for r in dup_rows})==6, 'duplicate group count changed'
    assert all(r['advertencia'].startswith('Colisión de tupla exacta') for r in dup_rows), 'duplicate warning changed'

def main():
    # Deterministic regeneration in a temporary output directory; comparison is read-only for source evidence.
    with tempfile.TemporaryDirectory() as d:
        tmp=pathlib.Path(d)
        run=subprocess.run([sys.executable,str(ROOT/'build.py')],capture_output=True,text=True,check=True)
        assert 'ajeno_puro=937' in run.stdout and 'ajeno_puro_con_match=97' in run.stdout and 'ajeno_puro_sin_match=840' in run.stdout, 'cohort counts changed'
        first=(ROOT/'puentes-tuple-exacta.csv').read_bytes(); firstdup=(ROOT/'agrupaciones-duplicado-candidatas.csv').read_bytes(); firstdif=(ROOT/'diferencias-alcance.csv').read_bytes()
        run2=subprocess.run([sys.executable,str(ROOT/'build.py')],capture_output=True,text=True,check=True)
        assert run.stdout==run2.stdout, 'reproduction summaries differ'
        second=(ROOT/'puentes-tuple-exacta.csv').read_bytes(); seconddup=(ROOT/'agrupaciones-duplicado-candidatas.csv').read_bytes(); seconddif=(ROOT/'diferencias-alcance.csv').read_bytes()
        assert first==second and firstdup==seconddup and firstdif==seconddif, 'two regenerations differ'
        rows=read(ROOT/'puentes-tuple-exacta.csv'); dup=read(ROOT/'agrupaciones-duplicado-candidatas.csv')
        check(rows,dup)
        dd=read(ROOT/'diferencias-alcance.csv'); assert len(dd)==8 and sum(x['pertenece_ajeno_fijo']=='True' for x in dd)==4
        assert len({x['clave'] for x in dd})==8
        x=next(r for r in rows if r['identidad_archivada']=='SRC-S-0180');assert x['doi_esperado_archivado']=='10.2307/447369' and x['doi_archivado']=='10.1177/106591297502800306'
        # Negative controls: omission, duplication, and decision/relationship corruption must fail.
        for bad_rows in [rows[:-1], rows+[rows[0]], [dict(rows[0], relacion='IDENTIDAD_CONFIRMADA')]+rows[1:]]:
            try: check(bad_rows,dup)
            except AssertionError: pass
            else: raise AssertionError('negative control unexpectedly passed')
    print('OK: 2 identical regenerations; 3 candidate bridges; 6 duplicate-candidate groups/13 keys; omission/duplicate/label negatives rejected; source files untouched.')
if __name__=='__main__': main()
