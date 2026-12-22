#!/usr/bin/env python3
"""Valida el corte íntegro de 907 dictámenes contra la cola exacta de #245."""
import csv, hashlib, json, sys
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[3]
BASE=ROOT/'registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/cola-identidades-exactas.csv'
DIR=HERE/'dictamenes'
MANIFEST=HERE/'SHA256SUMS'
EXPECTED_QUEUE_SHA='97bfe03525a02d176d1c25fba0e57d3937bb58e4c2d5b43d7e188dfd3750b80f'
EXPECTED_KEYS_SHA='504eab066a6f754515daddac7b1c787b96de258bb63f6a4d1effbe2a824490d8'
EXPECTED_FILES={"D065.csv": [65, 72, {"D": 37, "E1": 19, "E2": 0, "I": 0, "P": 9}], "P001-071.csv": [71, 132, {"D": 0, "E1": 13, "E2": 0, "I": 0, "P": 58}], "P072-142.csv": [71, 71, {"D": 0, "E1": 16, "E2": 0, "I": 1, "P": 54}], "P143-242.csv": [100, 100, {"D": 0, "E1": 8, "E2": 0, "I": 0, "P": 92}], "P243-342.csv": [100, 100, {"D": 0, "E1": 26, "E2": 1, "I": 5, "P": 68}], "P343-442.csv": [100, 100, {"D": 0, "E1": 27, "E2": 6, "I": 2, "P": 65}], "P443-542.csv": [100, 100, {"D": 0, "E1": 30, "E2": 0, "I": 2, "P": 68}], "P543-642.csv": [100, 100, {"D": 0, "E1": 33, "E2": 0, "I": 4, "P": 63}], "P643-742.csv": [100, 100, {"D": 0, "E1": 39, "E2": 0, "I": 4, "P": 57}], "P743-842.csv": [100, 100, {"D": 0, "E1": 27, "E2": 1, "I": 2, "P": 70}]}
EXPECTED_I={'SRC-S-0023','SRC-S-0200','SRC-S-0217','SRC-S-0219','SRC-S-0223','SRC-S-0305','SRC-S-0624','SRC-S-0704','SRC-S-0774','SRC-S-0779','SRC-S-0887','SRC-S-0894','SRC-S-0901','SRC-S-0909','SRC-S-0931','SRC-S-0990','SRC-S-0995','SRC-S-0996','SRC-S-1017','SRC-S-1119'}
EXPECTED_FILE_HASHES={
'SRC-S-0624':'d3ddba97f127812f6bd17c04ece41a69402a9ea0226fc5a02ed4c62380ead8a2',
'SRC-S-0901':'86c93e95b93ecad3ddcc1882714d886862c593d81582201eb565c881bdf99b09',
'SRC-S-0931':'709d7074a94a3ecdbd783c1b3a672809a443dfd3575d27913fdc9da1c73371d6',
'SRC-S-0990':'2c054cf94fbfe6e7344e31ffa6c0f3d26c0176a46c4e20daff4a3359944ee3c9',
'SRC-S-0995':'333bc67fa42771331a5b2ffee5d6f59a9cd75003dccdfd02dc1b6bd61561183f',
'SRC-S-0996':'1cbe7577c5bf9f3f2c0cf67cb14543f806a810ebc87e4d6a9e520664c3143807',}
CATEGORIES={'E1','E2','I','P','D'}

def read_csv(path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def fail(condition,message):
    if not condition: raise ValueError(message)

def validate(rows_by_file, base_rows, i_rows, check_manifest=True):
    expected_names=set(EXPECTED_FILES)
    fail(set(rows_by_file)==expected_names, f'Conjunto de cohortes distinto: {sorted(set(rows_by_file)^expected_names)}')
    fail({p.name for p in DIR.glob('*.csv')}==expected_names, 'El directorio dictamenes tiene CSV omitidos o adicionales')
    all_rows=[]; key_to_row={}; cohort_stats={}
    for name, (n,apps,counts) in EXPECTED_FILES.items():
        rows=rows_by_file[name]
        fail(len(rows)==n, f'{name}: número de filas {len(rows)} != {n}')
        seen=set(); observed={k:0 for k in CATEGORIES}; app_total=0
        for r in rows:
            group=r['grupo']
            fail(group not in seen, f'{name}: grupo duplicado {group}')
            seen.add(group)
            fail(group not in key_to_row, f'Identidad duplicada entre cohortes: {group}')
            fail(r['propuesta'] in CATEGORIES, f'{group}: categoría desconocida {r["propuesta"]}')
            fail(int(r['apariciones'])>0, f'{group}: apariciones no positivas')
            observed[r['propuesta']]+=1; app_total+=int(r['apariciones'])
            key_to_row[group]=r; all_rows.append(r)
        fail(app_total==apps, f'{name}: apariciones {app_total} != {apps}')
        fail(observed==counts, f'{name}: saldo {observed} != {counts}')
        fail(all(r['cohorte']==name[:-4] for r in rows), f'{name}: rótulo de cohorte divergente')
        cohort_stats[name]={'filas':len(rows),'apariciones':app_total,**observed}
    fail(len(key_to_row)==907, f'Número de claves únicas {len(key_to_row)} != 907')
    keys_sha=hashlib.sha256(('\n'.join(sorted(key_to_row))+'\n').encode()).hexdigest()
    fail(keys_sha==EXPECTED_KEYS_SHA, 'El conjunto de claves exactas del lote P/D cambió')
    fail(sum(1 for x in key_to_row if x.startswith('SRC-'))==907, 'Claves fuera de la convención de identidad esperada')

    # Capa declarada: 842 filas P y 65 D. Estado de base conservado por separado.
    layer_p=sum(r['cohorte']!='D065' for r in all_rows)
    layer_d=sum(r['cohorte']=='D065' for r in all_rows)
    fail((layer_p,layer_d)==(842,65), f'Capa P/D {layer_p}/{layer_d} != 842/65')

    summary=read_csv(HERE/'cohortes.csv')
    fail({r['archivo'] for r in summary}==set(EXPECTED_FILES), 'cohortes.csv no tiene exactamente diez archivos')
    for s in summary:
        name=s['archivo']; stats=cohort_stats[name]
        fail(s['capa']==('D' if name=='D065.csv' else 'P'), f'{name}: capa en resumen incorrecta')
        for field in ['filas','apariciones','E1','E2','I','P','D']:
            fail(int(s[field])==stats[field], f'{name}: {field} no coincide con filas completas')
        expected_stage2=2 if name=='P643-742.csv' else 0
        fail(int(s['E1_etapa2'])==expected_stage2, f'{name}: saldo E1 etapa 2 incorrecto')
        fail(s['sha256_csv']==hashlib.sha256((DIR/name).read_bytes()).hexdigest(), f'{name}: SHA de tabla fuente incorrecto')

    base_by_group={}
    for b in base_rows:
        g=b['grupo_identidad_exacta']
        fail(g not in base_by_group, f'#245 tiene grupo duplicado: {g}')
        base_by_group[g]=b
    for g,r in key_to_row.items():
        fail(g in base_by_group, f'Clave no encontrada por grupo exacto en #245: {g}')
        b=base_by_group[g]
        for field,right in [('id_proveedor','id_proveedor'),('doi','doi'),('apariciones','apariciones')]:
            fail(r[field]==b[right], f'{g}: {field} {r[field]!r} != #245 {b[right]!r}')
        fail(r['estado_base']==b['estado_cola'], f'{g}: estado_base no coincide con #245')
        fail(b['estado_cola'] in {'P_COTEJO_DE_MECANISMO','D_INSUFICIENCIA_PENDIENTE'}, f'{g} no pertenece a P/D en #245')
        fail(r['identidad_cotejada'] in {g,r['id_proveedor'],r['doi']}, f'{g}: identidad_cotejada no es ID/DOI/clave exacta')
    # No se une por título. El digest de grupo y los campos ID/DOI/apariciones fijan identidad.

    i_by_group={}
    for x in i_rows:
        g=x['grupo']; fail(g not in i_by_group, f'Fila I duplicada: {g}')
        i_by_group[g]=x
    observed_i={g for g,r in key_to_row.items() if r['propuesta']=='I'}
    fail(observed_i==EXPECTED_I, f'Conjunto de I distinto: {sorted(observed_i^EXPECTED_I)}')
    fail(set(i_by_group)==observed_i, 'El CSV de propuestas I no enlaza 1:1 con todas las 20 filas I completas')
    for g,x in i_by_group.items():
        src=key_to_row[g]
        for field,source_field in [('id_proveedor','id_proveedor'),('doi','doi'),('titulo','titulo'),('cohorte','cohorte'),('decision_propuesta','propuesta'),('etapa_detalle','etapa_detalle'),('fuente_localizador','fuente'),('motivo','motivo'),('identidad_cotejada','identidad_cotejada'),('observaciones','observaciones'),('localizador_historico','localizador_historico')]:
            fail(x[field]==src[source_field], f'{g}: i-propuestas {field} no coincide con fila completa')
        if g in EXPECTED_FILE_HASHES:
            fail(x['sha256_archivo']==EXPECTED_FILE_HASHES[g], f'{g}: huella de archivo discrepante')
            fail(x['tipo_huella'].startswith('archivo_'), f'{g}: huella no tipada como archivo')
        else:
            fail(not x['sha256_archivo'], f'{g}: huella de archivo no consignada en fuente')
        fail(not x['sha256_resumen_utf8'], f'{g}: no hay huella de resumen sustentada para esta fila')
    fail(i_by_group['SRC-S-0624']['sha256_archivo']==EXPECTED_FILE_HASHES['SRC-S-0624'], '0624 debe conservar SHA de PDF de autor')
    fail(i_by_group['SRC-S-0704']['sha256_archivo']=='', '0704 no debe inventar SHA del PDF no obtenido')
    fail('403' in i_by_group['SRC-S-0704']['estado_binario'], '0704 debe conservar el GET binario 403')
    fail(len([x for x in i_rows if x['sha256_archivo']])==len(EXPECTED_FILE_HASHES), 'Número de huellas de archivos inesperado')

    if check_manifest:
        lines=MANIFEST.read_text(encoding='utf-8').splitlines()
        manifest={}
        for line in lines:
            digest, name=line.split('  ',1); fail(name not in manifest, f'Manifiesto duplicado: {name}'); manifest[name]=digest
        expected_paths={'README.md','cohortes.csv','i-propuestas-localizadas.csv','verificar.py','../../../../STATUS.md','../../../../registro-investigacion/bitacora-sesiones.md'} | {'dictamenes/'+n for n in EXPECTED_FILES}
        fail(set(manifest)==expected_paths, f'Rutas manifiesto distintas: faltan={sorted(expected_paths-set(manifest))}, sobran={sorted(set(manifest)-expected_paths)}')
        for name,digest in manifest.items():
            actual=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
            fail(actual==digest, f'Hash local discrepante: {name}')
        fail(hashlib.sha256(BASE.read_bytes()).hexdigest()==EXPECTED_QUEUE_SHA, '#245 cola-identidades cambió respecto del corte fijado')
    totals={k:sum(v[k] for v in cohort_stats.values()) for k in ['filas','apariciones','E1','E2','I','P','D']}
    fail(totals=={'filas':907,'apariciones':975,'E1':238,'E2':8,'I':20,'P':604,'D':37}, f'Saldo total inesperado: {totals}')
    stage2_e1={r['grupo'] for r in all_rows if r['propuesta']=='E1' and r['nivel']=='Texto completo editorial, etapa 2'}
    fail(stage2_e1=={'SRC-S-0922','SRC-S-0987'}, f'Filas E1 etapa 2 inesperadas: {sorted(stage2_e1)}')
    return {'cohortes':cohort_stats,'total':totals,'capa_P_D':{'P':layer_p,'D':layer_d},'claves_sha256':keys_sha,'ids_I':sorted(observed_i),'I_conciliadas':len(i_by_group),'E1_etapa2':len(stage2_e1),'huellas_archivo':len(EXPECTED_FILE_HASHES),'huellas_resumen_utf8':sum(bool(x['sha256_resumen_utf8']) for x in i_rows),'base_exacta':True}

def load_inputs():
    return ({name:read_csv(DIR/name) for name in EXPECTED_FILES},read_csv(BASE),read_csv(HERE/'i-propuestas-localizadas.csv'))

def negative_tests(rows_by_file,base_rows,i_rows):
    tests=[]
    def expect_fail(label,mutate):
        copy_rows={k:[dict(r) for r in v] for k,v in rows_by_file.items()}
        copy_i=[dict(x) for x in i_rows]
        mutate(copy_rows,copy_i)
        try: validate(copy_rows,base_rows,copy_i,check_manifest=False)
        except (ValueError,KeyError,TypeError): tests.append(label); return
        raise AssertionError('Control negativo no detectado: '+label)
    first='P001-071.csv'
    expect_fail('sustitucion_id',lambda data,ii:data[first][0].__setitem__('id_proveedor','ID-SUSTITUIDO'))
    expect_fail('sustitucion_doi',lambda data,ii:data[first][0].__setitem__('doi','10.9999/doi-sustituido'))
    expect_fail('duplicacion',lambda data,ii:data[first].append(dict(data[first][0])))
    expect_fail('omision',lambda data,ii:data[first].pop())
    def change_category(data,ii): data[first][0]['propuesta']='E2'
    expect_fail('cambio_categoria',change_category)
    expect_fail('apariciones_incorrectas',lambda data,ii:data[first][0].__setitem__('apariciones','999'))
    return tests

if __name__=='__main__':
    rows,base,i=load_inputs()
    result=validate(rows,base,i)
    if '--controles-negativos' in sys.argv:
        result['controles_negativos']=negative_tests(rows,base,i)
    print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))
