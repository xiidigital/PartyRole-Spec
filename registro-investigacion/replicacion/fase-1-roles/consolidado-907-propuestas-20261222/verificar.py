#!/usr/bin/env python3
"""Valida el corte íntegro de 907 dictámenes contra la cola exacta de #245."""
import csv, hashlib, json, sys, subprocess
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
EXPECTED_ARCHIVED_HASHES={**EXPECTED_FILE_HASHES,'SRC-S-0217':'d4896e73ecece522cbd0bf5c67dbecb809019fc68f1b05a11d8c5a18a3e8cc78'}
EXPECTED_RESTRICTED_HASHES={'SRC-S-0909':('3e2f9f1b2bf84ef7a6abcc710178e56703c1e203f82f85175fb09ae1a790c587','800229')}
EXPECTED_CONSULTED_HASHES={
'SRC-S-0023':('24d3864377d232a3c65e5aa5a99468d192624927db17f483cdbd87de9f1acb49','261613'),
'SRC-S-0200':('51dba1c971b508c4467d496f3aec1ded563094e8b4c6bb0a1e0d89d18a048fdf','526573'),
'SRC-S-0219':('7c838a3d2cb8a91e2eb1ae7261d16174ce6e6cb54ba498fef2eb2e152362aa3f','771860'),
'SRC-S-0223':('3c9fb545fc44f47c8b24ebec949a4b03f5734a73a2aaf4f1e4f6659174a81724','475771'),
'SRC-S-0305':('753d3ae6255508b0481d8259a82f97c494e61e40dacdbdb65a96ff15883e0d65','1527696'),
'SRC-S-0887':('731ef149e58038875f132ab115d82619abb743ff0d62bb5ec4661f720a3fb37a','306296'),
'SRC-S-1017':('c90340133dfaf1b1d6edd074c9040f412acb033ddbf5506ca31273fec8417fd5','552706'),
'SRC-S-1119':('d9f0d15f5e15322324e9dc45bc623fbd37b26da135e33ea22a0f2a54cb2714c3','189007')}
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
    # La auditoría de colisiones de adjudicación usa el corte preformalización fijado en main;
    # el paquete aditivo posterior valida sus altas contra ese mismo prefijo.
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
        if g in EXPECTED_ARCHIVED_HASHES:
            fail(x['sha256_archivo']==EXPECTED_ARCHIVED_HASHES[g], f'{g}: huella de archivo discrepante')
            fail(x['tipo_huella'].startswith('archivo_'), f'{g}: huella no tipada como archivo')
        elif g in EXPECTED_RESTRICTED_HASHES:
            digest,size=EXPECTED_RESTRICTED_HASHES[g]
            fail((x['sha256_archivo'],x['bytes_archivo'])==(digest,size), f'{g}: huella/bytes de la copia autoral cotejada incorrectos')
            fail(x['tipo_huella']=='archivo_autor_personal_restringido' and ('no se redistribuya' in x['estado_binario'].casefold() or 'no redistribución' in x['estado_binario'].casefold()), f'{g}: restricción de copia autoral no documentada')
        elif g in EXPECTED_CONSULTED_HASHES:
            digest,size=EXPECTED_CONSULTED_HASHES[g]
            fail((x['sha256_archivo'],x['bytes_archivo'])==(digest,size), f'{g}: huella/bytes del archivo consultado incorrectos')
            fail(x['tipo_huella']=='archivo_consultado_no_publicado', f'{g}: tipo de huella no distingue archivo consultado y copia publicada')
        else:
            fail(not x['sha256_archivo'], f'{g}: huella de archivo no consignada en fuente')
        fail(not x['sha256_resumen_utf8'], f'{g}: no hay huella de resumen sustentada para esta fila')
    fail(i_by_group['SRC-S-0624']['sha256_archivo']==EXPECTED_FILE_HASHES['SRC-S-0624'], '0624 debe conservar SHA de PDF de autor')
    fail(i_by_group['SRC-S-0704']['sha256_archivo']=='', '0704 no debe inventar SHA del PDF no obtenido')
    fail('403' in i_by_group['SRC-S-0704']['estado_binario'], '0704 debe conservar el GET binario 403')
    source_pdf=HERE/'fuentes'/'SRC-S-0217-lipics-2017.pdf'
    fail(hashlib.sha256(source_pdf.read_bytes()).hexdigest()==EXPECTED_ARCHIVED_HASHES['SRC-S-0217'], '0217: SHA de PDF preservado incorrecto')
    fail(source_pdf.stat().st_size==584149, '0217: tamaño de copia preservada incorrecto')
    fail('CC-BY' in (HERE/'fuentes'/'README.md').read_text(encoding='utf-8'), '0217: licencia abierta/atribución no documentada')
    fail(len([x for x in i_rows if x['sha256_archivo']])==len(EXPECTED_ARCHIVED_HASHES)+len(EXPECTED_RESTRICTED_HASHES)+len(EXPECTED_CONSULTED_HASHES), 'Número de huellas de archivo consultado/preservado inesperado')

    checked=read_csv(HERE/'verificaciones-fuentes.csv')
    checked_by={r['grupo']:r for r in checked}
    expected_checked={'SRC-S-0023','SRC-S-0200','SRC-S-0217','SRC-S-0219','SRC-S-0223','SRC-S-0305','SRC-S-0887','SRC-S-0909','SRC-S-1017','SRC-S-1119'}
    fail(len(checked)==10 and set(checked_by)==expected_checked, 'verificaciones-fuentes.csv no tiene exactamente las diez identidades revisadas')
    for g,r in checked_by.items():
        fail(r['respuesta']=='HTTP 200' and r['tipo_mime']=='application/pdf', f'{g}: respuesta/tipo de fuente no comprobado')
        fail(int(r['bytes_cotejados'])>0 and len(r['sha256_archivo'])==64, f'{g}: bytes/SHA de consulta incompletos')
        fail(r['url_exacta'].startswith('https://'), f'{g}: URL exacta no documentada')
        fail(r['fecha_cotejo']=='2026-12-22' and r['pasaje_verificado'], f'{g}: fecha/pasaje de cotejo ausente')
        source_i=i_by_group.get(g)
        fail(source_i is not None, f'{g}: fuente cotejada no enlaza fila I original')
        fail(source_i['sha256_archivo']==r['sha256_archivo'] and source_i['bytes_archivo']==r['bytes_cotejados'], f'{g}: hash/bytes no concilian entre tabla de fuentes e I')
        fail(r['decision_cientifica']=='I', f'{g}: cotejo científico no marcado como elegible')
        if g=='SRC-S-0217': fail(r['copia_publicada']=='sí' and 'CC BY' in r['derechos'], '0217: licencia/copia publicada no documentadas')
        else: fail(r['copia_publicada']=='no', f'{g}: no afirmar copia publicada sin permiso')
        expected_private='sí' if g in {'SRC-S-0305','SRC-S-0909'} else 'no'
        fail(r['copia_privada_conservada']==expected_private, f'{g}: estado de copia privada no concilia con ref/priv')
        expected_path=f'ref/priv/{g}.pdf' if expected_private=='sí' else ''
        fail(r['ruta_copia_privada']==expected_path, f'{g}: ruta de copia privada no documentada correctamente')
        fail(r['derechos'] and r['limite_derechos'], f'{g}: falta explicación de derechos/límite en español')
        if expected_private=='sí':
            local=HERE.parents[3]/r['ruta_copia_privada']
            if local.exists():
                fail(hashlib.sha256(local.read_bytes()).hexdigest()==r['sha256_archivo'], f'{g}: archivo privado local no coincide con SHA')
                fail(str(local.stat().st_size)==r['bytes_cotejados'], f'{g}: archivo privado local no coincide con bytes')

    if check_manifest:
        lines=MANIFEST.read_text(encoding='utf-8').splitlines()
        manifest={}
        for line in lines:
            digest, name=line.split('  ',1); fail(name not in manifest, f'Manifiesto duplicado: {name}'); manifest[name]=digest
        expected_paths={'README.md','cohortes.csv','i-propuestas-localizadas.csv','verificar.py','adjudicar.py','adjudicacion-final.csv','revision-exclusiones.csv','revision-inclusiones.csv','verificaciones-fuentes.csv','fuentes/README.md','fuentes/SRC-S-0217-lipics-2017.pdf','../../../../STATUS.md','../../../../registro-investigacion/bitacora-sesiones.md'} | {'dictamenes/'+n for n in EXPECTED_FILES}
        fail(set(manifest)==expected_paths, f'Rutas manifiesto distintas: faltan={sorted(expected_paths-set(manifest))}, sobran={sorted(set(manifest)-expected_paths)}')
        for name,digest in manifest.items():
            actual=hashlib.sha256((HERE/name).read_bytes()).hexdigest()
            fail(actual==digest, f'Hash local discrepante: {name}')
        fail(hashlib.sha256(BASE.read_bytes()).hexdigest()==EXPECTED_QUEUE_SHA, '#245 cola-identidades cambió respecto del corte fijado')
    totals={k:sum(v[k] for v in cohort_stats.values()) for k in ['filas','apariciones','E1','E2','I','P','D']}
    fail(totals=={'filas':907,'apariciones':975,'E1':238,'E2':8,'I':20,'P':604,'D':37}, f'Saldo total inesperado: {totals}')
    stage2_e1={r['grupo'] for r in all_rows if r['propuesta']=='E1' and r['nivel']=='Texto completo editorial, etapa 2'}
    fail(stage2_e1=={'SRC-S-0922','SRC-S-0987'}, f'Filas E1 etapa 2 inesperadas: {sorted(stage2_e1)}')
    table_lines=[line for line in (HERE/'README.md').read_text(encoding='utf-8').splitlines() if line.startswith('|')]
    fail(len(table_lines)==13 and all(line.count('|')==11 for line in table_lines), 'Tabla README no tiene exactamente diez columnas en encabezado, separador y once filas')
    table_values=[]
    for line in table_lines[2:]:
        cells=[cell.strip().strip('`') for cell in line.strip().strip('|').split('|')]
        fail(len(cells)==10, 'Fila README no tiene diez celdas')
        table_values.append(cells)
    for cells,s in zip(table_values[:10],summary):
        vals=[cells[0].strip('`'),cells[1],*cells[2:]]
        expected=[s['archivo'],s['capa'],*[s[k] for k in ['filas','apariciones','E1','E1_etapa2','E2','I','P','D']]]
        fail(vals==expected, f'{s["archivo"]}: fila README difiere de cohortes.csv')
    total_cells=table_values[10]
    totals=[sum(int(s[k]) for s in summary) for k in ['filas','apariciones','E1','E1_etapa2','E2','I','P','D']]
    fail(total_cells==['**Total**','**P/D**',*[f'**{x}**' for x in totals]], 'Fila total README no coincide con cohortes.csv')
    return {'cohortes':cohort_stats,'total':totals,'capa_P_D':{'P':layer_p,'D':layer_d},'claves_sha256':keys_sha,'ids_I':sorted(observed_i),'I_conciliadas':len(i_by_group),'E1_etapa2':len(stage2_e1),'huellas_archivo_cotejado':len(EXPECTED_ARCHIVED_HASHES)+len(EXPECTED_RESTRICTED_HASHES)+len(EXPECTED_CONSULTED_HASHES),'huellas_archivo_publicado':1,'copias_privadas_gitignored':2,'huellas_resumen_utf8':sum(bool(x['sha256_resumen_utf8']) for x in i_rows),'base_exacta':True}

def validate_final_adjudication(rows_by_file, base_rows, i_rows, final_rows=None):
    final=final_rows if final_rows is not None else read_csv(HERE/'adjudicacion-final.csv')
    final_by={r['grupo']:r for r in final}
    fail(len(final)==907 and len(final_by)==907, 'Adjudicación final no tiene 907 filas/grupos únicos')
    source={r['grupo']:r for name in EXPECTED_FILES for r in rows_by_file[name]}
    fail(set(final_by)==set(source), 'Conjunto de adjudicación final difiere de la capa propuesta')
    exclusions={r['grupo']:r for r in read_csv(HERE/'revision-exclusiones.csv')}
    inclusions={r['grupo']:r for r in read_csv(HERE/'revision-inclusiones.csv')}
    checked={r['grupo']:r for r in read_csv(HERE/'verificaciones-fuentes.csv')}
    fail(len(exclusions)==246 and len(inclusions)==20 and not(set(exclusions)&set(inclusions)), 'Tamaño/solapamiento de revisiones incorrecto')
    ex_counts={k:sum(r['adjudicacion']==k for r in exclusions.values()) for k in ['confirmable E1','confirmable E2','retener']}
    fail(ex_counts=={'confirmable E1':188,'confirmable E2':6,'retener':52}, f'Saldo de revisión de exclusiones inesperado: {ex_counts}')
    expected_final_counts={'E1':188,'E2':6,'I':16,'P':656,'D':41}
    observed_final={k:sum(r['decision_final']==k for r in final) for k in expected_final_counts}
    fail(observed_final==expected_final_counts, f'Saldo final inesperado: {observed_final}')
    retained={g:r for g,r in exclusions.items() if r['adjudicacion']=='retener'}
    retained_final={k:sum(final_by[g]['decision_final']==k for g in retained) for k in ['P','D']}
    fail(retained_final=={'P':48,'D':4}, f'Retenciones no restauradas a P/D según estado base: {retained_final}')
    for g,s in source.items():
        a=final_by[g]
        for f in ['id_proveedor','doi','titulo','cohorte','apariciones','propuesta','estado_base']:
            fail(a[{'propuesta':'decision_propuesta'}.get(f,f)]==s[f], f'{g}: campo {f} diverge de la capa propuesta')
        if g in exclusions:
            q=exclusions[g]
            fail((q['propuesta'],q['apariciones'],q['cohorte'])==(s['propuesta'],s['apariciones'],s['cohorte']), f'{g}: revisión E1/E2 no concilia con fuente')
            fail(a['dictamen_revision']==q['adjudicacion'] and a['motivo_revision']==q['motivo'], f'{g}: revisión de exclusión no preservada')
            fail(a['fuente_localizador']==s['fuente'] and a['nivel_evidencia']==s['nivel'] and a['motivo_fuente']==s['motivo'], f'{g}: fila/localizador/evidencia fuente no preservados')
            if q['adjudicacion'].startswith('confirmable'):
                expect=q['propuesta']
                fail(all(s[k].strip() for k in ['fuente','nivel','motivo']), f'{g}: exclusión confirmada sin fila/localizador/motivo')
            else:
                expect='P' if s['estado_base']=='P_COTEJO_DE_MECANISMO' else 'D' if s['estado_base']=='D_INSUFICIENCIA_PENDIENTE' else ''
                fail(bool(expect), f'{g}: estado base no permite retención')
            fail(a['decision_final']==expect, f'{g}: decisión final contradice protocolo/origen')
        elif g in inclusions:
            q=inclusions[g]
            fail(a['dictamen_revision']==q['dictamen'] and a['motivo_revision']==q['motivo_limite'], f'{g}: revisión I no preservada')
            expect='I' if q['dictamen'] in {'I_CONFIRMABLE','I_ELEGIBLE_DOCUMENTO_PEND'} else 'P'
            fail(a['decision_final']==expect, f'{g}: I/P final no coincide con evidencia documental')
            if g in {'SRC-S-0023','SRC-S-0200','SRC-S-0219','SRC-S-0223','SRC-S-0305','SRC-S-0887','SRC-S-0909','SRC-S-1017','SRC-S-1119'}:
                fail(a['decision_final']=='I' and a['copia_publicada']=='no' and a['limite_derechos'], f'{g}: límite de derechos debe estar separado de I científica')
        else:
            fail(a['decision_final']==s['propuesta'] and a['decision_final'] in {'P','D'}, f'{g}: P/D original no preservado')
        if g in checked:
            q=checked[g]
            fail(a['decision_final']=='I' and q['decision_cientifica']=='I', f'{g}: derechos no deben rebajar elegibilidad científica')
            fail(a['copia_publicada']==q['copia_publicada'] and a['copia_privada_conservada']==q['copia_privada_conservada'] and a['ruta_copia_privada']==q['ruta_copia_privada'] and a['limite_derechos']==q['limite_derechos'], f'{g}: estado de copia/derechos no se conserva por separado')
            fail(a['sha256_archivo']==q['sha256_archivo'] and a['bytes_archivo']==q['bytes_cotejados'] and a['fuente_localizador']==s['fuente'], f'{g}: hash/bytes/localizador no concilian')
    final_i={r['grupo'] for r in final if r['decision_final']=='I'}
    fail(final_i=={'SRC-S-0023','SRC-S-0200','SRC-S-0217','SRC-S-0219','SRC-S-0223','SRC-S-0305','SRC-S-0624','SRC-S-0887','SRC-S-0901','SRC-S-0909','SRC-S-0931','SRC-S-0990','SRC-S-0995','SRC-S-0996','SRC-S-1017','SRC-S-1119'}, f'Conjunto I final inesperado: {sorted(final_i)}')
    pilot_raw=subprocess.check_output(['git','show','bc05cc6923ed158e99926b29ee9fcccab87487d9:registro-investigacion/piloto.csv'],cwd=HERE.parents[3])
    pilot=list(csv.DictReader(pilot_raw.decode('utf-8-sig').splitlines()))
    pilot_ids={r['id'].strip().casefold() for r in pilot if r.get('id','').strip()}
    pilot_text='\n'.join('\t'.join(r.values()) for r in pilot).casefold()
    collisions=[]
    for g in final_i:
        a=final_by[g]
        if a['id_proveedor'].strip().casefold() in pilot_ids or (a['doi'].strip() and a['doi'].strip().casefold() in pilot_text): collisions.append(g)
        fail(a['coincidencia_piloto_id']=='no' and a['coincidencia_piloto_doi']=='no', f'{g}: marca de duplicado del piloto divergente')
    fail(not collisions, f'Inclusiones I duplican registros exactos del piloto: {collisions}')
    fail(sum(r['decision_final']=='I' and r['coincidencia_piloto_id']=='no' and r['coincidencia_piloto_doi']=='no' for r in final)==16, 'No se conciliaron 16 I finales sin duplicado exacto en piloto/activos')
    return {'filas':len(final),'final':observed_final,'retenciones_P_D':retained_final,'I_final':sorted(final_i),'exclusiones_revisadas':ex_counts,'duplicados_exactos_piloto_activos':0,'elegibilidad_independiente_de_derechos':True,'copias_publicadas':1,'copias_privadas_gitignored':2}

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
    final_rows=read_csv(HERE/'adjudicacion-final.csv')
    def final_expect_fail(label,mutate):
        data=[dict(r) for r in final_rows]; mutate(data)
        try: validate_final_adjudication(rows_by_file,base_rows,i_rows,data)
        except (ValueError,KeyError,TypeError): tests.append('final_'+label); return
        raise AssertionError('Control negativo final no detectado: '+label)
    final_expect_fail('omision',lambda data:data.pop())
    final_expect_fail('id_sustituido',lambda data:data[0].__setitem__('id_proveedor','ID-SUSTITUIDO'))
    final_expect_fail('categoria_confirmable',lambda data:next(r for r in data if r['grupo']=='SRC-069').__setitem__('decision_final','P'))
    final_expect_fail('0909_exclusion_por_derechos',lambda data:next(r for r in data if r['grupo']=='SRC-S-0909').__setitem__('decision_final','P'))
    return tests

if __name__=='__main__':
    rows,base,i=load_inputs()
    result=validate(rows,base,i)
    result['adjudicacion_final']=validate_final_adjudication(rows,base,i)
    if '--controles-negativos' in sys.argv:
        result['controles_negativos']=negative_tests(rows,base,i)
    print(json.dumps(result,ensure_ascii=False,sort_keys=True,indent=2))
