#!/usr/bin/env python3
"""Construye una capa final de adjudicación sin alterar los 907 dictámenes propuestos."""
import csv
from pathlib import Path

HERE=Path(__file__).resolve().parent
SOURCE_FILES=['P001-071.csv','P072-142.csv','P143-242.csv','P243-342.csv','P343-442.csv','P443-542.csv','P543-642.csv','P643-742.csv','P743-842.csv','D065.csv']
OUT=HERE/'adjudicacion-final.csv'
FIELDS=['grupo','id_proveedor','doi','titulo','cohorte','capa_lote','apariciones','decision_propuesta','estado_base','dictamen_revision','decision_final','estado_adjudicacion','fuente_localizador','nivel_evidencia','motivo_fuente','motivo_revision','regla_aplicada','tipo_huella','bytes_archivo','sha256_archivo','sha256_resumen_utf8','estado_binario','copia_publicada','copia_privada_conservada','ruta_copia_privada','limite_derechos','coincidencia_piloto_id','coincidencia_piloto_doi']

def read(path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))

def main():
    source={}
    for name in SOURCE_FILES:
        for r in read(HERE/'dictamenes'/name):
            if r['grupo'] in source: raise ValueError(f'Grupo duplicado: {r["grupo"]}')
            source[r['grupo']]=r
    ex={r['grupo']:r for r in read(HERE/'revision-exclusiones.csv')}
    inc={r['grupo']:r for r in read(HERE/'revision-inclusiones.csv')}
    irows={r['grupo']:r for r in read(HERE/'i-propuestas-localizadas.csv')}
    source_checks={r['grupo']:r for r in read(HERE/'verificaciones-fuentes.csv')}
    if len(source)!=907 or len(ex)!=246 or len(inc)!=20: raise ValueError('Tamaños de entrada inesperados')
    if set(ex)&set(inc): raise ValueError('Una identidad aparece en exclusiones e inclusiones')
    pilot=read(HERE.parents[3]/'registro-investigacion'/'piloto.csv')
    pilot_ids={r['id'].strip().casefold() for r in pilot if r.get('id','').strip()}
    pilot_all='\n'.join('\t'.join(r.values()) for r in pilot).casefold()
    output=[]
    for g,s in source.items():
        original=s['propuesta']; final=original; review=''; status='sin_cambio'; rule=''
        loc=s['fuente']; level=s['nivel']; source_reason=s['motivo']; review_reason=''
        aux=irows.get(g,{})
        if g in ex:
            q=ex[g]
            if (q['propuesta'],q['apariciones'],q['cohorte'])!=(original,s['apariciones'],s['cohorte']):
                raise ValueError(f'{g}: revisión de exclusión no concilia con fuente')
            if not all(s[k].strip() for k in ('fuente','nivel','motivo')):
                raise ValueError(f'{g}: falta fila/localizador/evidencia para adjudicar exclusión')
            review=q['adjudicacion']; review_reason=q['motivo']
            if review=='confirmable E1':
                if original!='E1': raise ValueError(f'{g}: propuesta E1 inconsistente')
                final='E1'; status='E1_confirmada'; rule='El registro exacto y su localizador describen explícitamente un objeto/tipo fuera de alcance según etapa 1; se conserva motivo fuente y revisión.'
            elif review=='confirmable E2':
                if original!='E2': raise ValueError(f'{g}: propuesta E2 inconsistente')
                final='E2'; status='E2_confirmada'; rule='El registro exacto y su localizador acreditan ausencia de estructura conceptual inspeccionable conforme etapa 1; se conserva motivo fuente y revisión.'
            elif review=='retener':
                if s['estado_base']=='P_COTEJO_DE_MECANISMO': final='P'; status='retener_a_P'
                elif s['estado_base']=='D_INSUFICIENCIA_PENDIENTE': final='D'; status='retener_a_D'
                else: raise ValueError(f'{g}: base incompatible con retención: {s["estado_base"]}')
                rule='La revisión no confirma exclusión; se restaura P/D según estado base exacto, sin reetiquetar por falta de acceso.'
            else: raise ValueError(f'{g}: dictamen de exclusión desconocido {review}')
        elif g in inc:
            q=inc[g]
            review=q['dictamen']; review_reason=q['motivo_limite']
            if review=='I_CONFIRMABLE':
                final='I'; status='I_confirmada'
                rule='Texto y pasaje inspeccionables; la fila conserva edición y huella de la copia cotejada.'
            elif review=='I_ELEGIBLE_DOCUMENTO_PEND':
                if g not in source_checks: raise ValueError(f'{g}: falta fila de fuente/hash/edición/pasaje cotejados')
                final='I'; status='I_cientificamente_elegible'
                rule='Texto exacto, edición y pasaje verificables acreditan estructura conceptual elegible. La publicación de la copia y los derechos se registran por separado y no alteran esta decisión científica.'
            elif review=='P_RECTIFICAR_EVIDENCIA':
                final='P'; status='P_rectificar_evidencia'
                rule='La evidencia/pasaje necesita rectificación; no se eleva a I.'
            else: raise ValueError(f'{g}: dictamen de inclusión desconocido {review}')
            if (q['localizador'],q['grupo'])!=(q['localizador'],g): raise ValueError(f'{g}: fila de inclusión inconsistente')
            if not q['localizador'].strip(): raise ValueError(f'{g}: falta localizador de inclusión')
        else:
            if final not in {'P','D'}: raise ValueError(f'{g}: fila de propuesta sin revisión requerida: {final}')
            status='P_conservada' if final=='P' else 'D_conservada'
            rule='Se conserva la propuesta P/D de la capa original; esta adjudicación no la sustituye.'
        if g in irows:
            aux=irows[g]
            loc=aux['fuente_localizador']; level=aux['nivel_evidencia']; source_reason=aux['motivo']
        doi=s['doi'].strip().casefold()
        doi_hit=bool(doi and doi in pilot_all)
        id_hit=bool(s['id_proveedor'].strip() and s['id_proveedor'].strip().casefold() in pilot_ids)
        output.append({
            'grupo':g,'id_proveedor':s['id_proveedor'],'doi':s['doi'],'titulo':s['titulo'],'cohorte':s['cohorte'],
            'capa_lote':'D' if s['cohorte']=='D065' else 'P','apariciones':s['apariciones'],'decision_propuesta':original,
            'estado_base':s['estado_base'],'dictamen_revision':review,'decision_final':final,'estado_adjudicacion':status,
            'fuente_localizador':loc,'nivel_evidencia':level,'motivo_fuente':source_reason,'motivo_revision':review_reason,
            'regla_aplicada':rule,'tipo_huella':aux.get('tipo_huella',''),'bytes_archivo':aux.get('bytes_archivo',''),
            'sha256_archivo':aux.get('sha256_archivo',''),'sha256_resumen_utf8':aux.get('sha256_resumen_utf8',''),
            'estado_binario':aux.get('estado_binario',''),
            'copia_publicada':source_checks.get(g,{}).get('copia_publicada','no aplica'),
            'copia_privada_conservada':source_checks.get(g,{}).get('copia_privada_conservada','no aplica'),
            'ruta_copia_privada':source_checks.get(g,{}).get('ruta_copia_privada',''),
            'limite_derechos':source_checks.get(g,{}).get('limite_derechos',''),
            'coincidencia_piloto_id':'si' if id_hit else 'no',
            'coincidencia_piloto_doi':'si' if doi_hit else 'no'})
    if len({r['grupo'] for r in output})!=907: raise ValueError('La salida no tiene 907 claves únicas')
    with OUT.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=FIELDS,quoting=csv.QUOTE_MINIMAL);w.writeheader();w.writerows(output)
    from collections import Counter
    print(dict(sorted(Counter(r['decision_final'] for r in output).items())))
    print('rows',len(output),'piloto_exact_id',sum(r['coincidencia_piloto_id']=='si' for r in output),'piloto_exact_doi',sum(r['coincidencia_piloto_doi']=='si' for r in output))

if __name__=='__main__': main()
