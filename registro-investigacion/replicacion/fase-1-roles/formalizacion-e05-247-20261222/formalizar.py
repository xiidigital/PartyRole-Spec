#!/usr/bin/env python3
"""Formaliza el lote adjudicado de #247 sin rehacer fuentes ni propuestas."""
import csv, hashlib, io, re, subprocess
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
PKG=Path(__file__).resolve().parent
SRC=ROOT/'registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222'
BASE_COMMIT='bc05cc6923ed158e99926b29ee9fcccab87487d9'
SOURCE_SHA='1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70'
PILOT_PATH='registro-investigacion/piloto.csv'
SNAPSHOT_PATH=PKG/'piloto-propuesto-326.csv'
FORMAL_FIELDS=['grupo','id_proveedor','id_piloto','doi','titulo','cohorte','apariciones','decision_final','etapa1','etapa2','nivel_evidencia','fuente_localizador','motivo_fuente','motivo_revision','regla_aplicada','tipo_huella','bytes_archivo','sha256_archivo','sha256_resumen_utf8','copia_publicada','copia_privada_conservada','limite_derechos','coincidencia_piloto_id','coincidencia_piloto_doi','mecanismo_independiente','cita_semilla']
PILOT_FIELDS=['fecha','responsable','id','etapa1','motivo','etapa2','pendiente','duplicado_de','motivo_etapa2']

def read_csv_bytes(data):
    return list(csv.DictReader(io.StringIO(data.decode('utf-8-sig'),newline='')))

def csv_bytes(rows, fields):
    out=io.StringIO(newline='')
    w=csv.DictWriter(out,fieldnames=fields,lineterminator='\n',extrasaction='ignore')
    w.writeheader(); w.writerows(rows)
    return out.getvalue().encode('utf-8')

def canonical_id(value):
    value=(value or '').strip()
    m=re.fullmatch(r'https?://openalex\.org/(W\d+)',value,re.I)
    return m.group(1) if m else value

def doi_key(value): return (value or '').strip().casefold()

def source_rows():
    path=SRC/'adjudicacion-final.csv'
    raw=path.read_bytes()
    if hashlib.sha256(raw).hexdigest()!=SOURCE_SHA:
        raise ValueError('La fuente adjudicada de #247 no coincide con el SHA fijado')
    return read_csv_bytes(raw)

def base_pilot():
    data=subprocess.check_output(['git','show',f'{BASE_COMMIT}:{PILOT_PATH}'],cwd=ROOT)
    return data, read_csv_bytes(data)

def formal_rows(source, base):
    chosen=[r for r in source if r['decision_final'] in {'E1','E2','I'}]
    if len(chosen)!=210: raise ValueError('La selección formal esperada contiene 210 adjudicaciones')
    ids={canonical_id(r['id_proveedor']).casefold() for r in chosen}
    dois={doi_key(r['doi']) for r in chosen if r['doi']}
    if len(ids)!=210 or len(dois)!=len([r for r in chosen if r['doi']]):
        raise ValueError('ID o DOI duplicado dentro de las 210 adjudicaciones')
    old_ids={canonical_id(r['id']).casefold() for r in base}
    old_dois=set()
    for r in base:
        text=' '.join((r.get('motivo',''),r.get('motivo_etapa2','')))
        for m in re.finditer(r'(?i)(?:doi\s*[: ]\s*|doi\.org/)(10\.\d{4,9}/[^\s\]]+)',text):
            old_dois.add(doi_key(m.group(1).rstrip('.,;:)')))
    if ids & old_ids: raise ValueError('Colisión exacta de ID contra piloto base')
    if dois & old_dois: raise ValueError('Colisión exacta de DOI contra piloto base')
    out=[]
    for r in chosen:
        d=r['decision_final']
        e1='E1' if d=='E1' else 'P'
        e2=d if d in {'E2','I'} else ''
        if d in {'E2','I'} and r['estado_base']!='P_COTEJO_DE_MECANISMO':
            raise ValueError(f'{r["grupo"]}: etapa 2 no parte de P')
        if d=='E1' and r['dictamen_revision']!='confirmable E1':
            raise ValueError(f'{r["grupo"]}: E1 sin confirmación documentada')
        if d=='E2' and r['dictamen_revision']!='confirmable E2':
            raise ValueError(f'{r["grupo"]}: E2 sin confirmación documentada')
        if d=='I' and r['estado_adjudicacion'] not in {'I_CONFIRMABLE','I_cientificamente_elegible','I_confirmada'}:
            raise ValueError(f'{r["grupo"]}: I no elegible en estado fuente')
        out.append({
          'grupo':r['grupo'],'id_proveedor':r['id_proveedor'],'id_piloto':canonical_id(r['id_proveedor']),
          'doi':r['doi'],'titulo':r['titulo'],'cohorte':r['cohorte'],'apariciones':r['apariciones'],
          'decision_final':d,'etapa1':e1,'etapa2':e2,'nivel_evidencia':r['nivel_evidencia'],
          'fuente_localizador':r['fuente_localizador'],'motivo_fuente':r['motivo_fuente'],
          'motivo_revision':r['motivo_revision'],'regla_aplicada':r['regla_aplicada'],
          'tipo_huella':r['tipo_huella'],'bytes_archivo':r['bytes_archivo'],'sha256_archivo':r['sha256_archivo'],'sha256_resumen_utf8':r['sha256_resumen_utf8'],
          'copia_publicada':r['copia_publicada'],'copia_privada_conservada':r['copia_privada_conservada'],
          'limite_derechos':r['limite_derechos'],'coincidencia_piloto_id':r['coincidencia_piloto_id'],
          'coincidencia_piloto_doi':r['coincidencia_piloto_doi'],
          'mecanismo_independiente':'no se deriva de la decisión formal',
          'cita_semilla':'no evaluada en este bloque; apariciones no equivalen a citas'
        })
    return out

def make_pilot(rows, base):
    additions=[]
    for r in rows:
        record=('E-05 #247; '+r['grupo']+'; cohorte '+r['cohorte']+'; '+r['titulo']+
          ('; DOI '+r['doi'] if r['doi'] else '')+'; propuesta preservada: '+r['decision_final']+
          '; evidencia: '+r['nivel_evidencia']+'; '+r['motivo_fuente']+
          '; localizador: '+r['fuente_localizador']+'; expediente exacto en formalizacion-e05-247-20261222/adjudicacion-formal-210.csv')
        stage2=''
        if r['etapa2']:
            stage2=('E-05 etapa 2 '+r['etapa2']+'; '+r['motivo_fuente']+'; revisión: '+r['motivo_revision']+
              '; evidencia: '+r['nivel_evidencia']+'; localizador: '+r['fuente_localizador']+
              ('; límite de derechos: '+r['limite_derechos'] if r['limite_derechos'] else '')+
              '; mecanismo independiente y recibo de cita no se infieren de esta alta.')
        additions.append({'fecha':'2026-12-22','responsable':'César Benjamín','id':r['id_piloto'],
          'etapa1':r['etapa1'],'motivo':record,'etapa2':r['etapa2'],'pendiente':'','duplicado_de':'','motivo_etapa2':stage2})
    return additions

def main():
    source=source_rows(); original,base=base_pilot()
    rows=formal_rows(source,base); additions=make_pilot(rows,base)
    if hashlib.sha256(original).hexdigest()!='fb942b2d36b1a078a9d2ba85a10047f328525f99ff97789bfe2ae1b5ae10099f':
        raise ValueError('El piloto base no es el corte exacto de 108 filas de #246/#155')
    if not original.endswith(b'\n'): raise ValueError('El piloto base carece de salto final esperado')
    formalized=original+csv_bytes(additions,PILOT_FIELDS).split(b'\n',1)[1]
    later_path=ROOT/'registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/piloto-propuesto-326.csv'
    later=later_path.read_bytes()
    expected_prefix=read_csv_bytes(formalized)
    proposed=read_csv_bytes(later)
    if len(expected_prefix)!=318 or proposed[:318]!=expected_prefix or len(proposed)!=326:
        raise ValueError('El snapshot posterior #250 no preserva exactamente el piloto generado por #247')
    suffix=proposed[318:]
    if len(suffix)!=8 or any(r.get('etapa2')!='E1' for r in suffix):
        raise ValueError('El sufijo posterior #250 no contiene exactamente ocho propuestas E1 de etapa 2')
    if not later.startswith(formalized):
        raise ValueError('El snapshot de 326 no conserva por bytes el prefijo histórico + formalización #247')
    # Reproduce el resultado histórico en su propio paquete; nunca sobrescribe
    # el instrumento compartido, que puede incluir lotes posteriores a #250.
    SNAPSHOT_PATH.write_bytes(later)
    (PKG/'adjudicacion-formal-210.csv').write_bytes(csv_bytes(rows,FORMAL_FIELDS))
    print(f'formal={len(rows)} E1={sum(r["decision_final"]=="E1" for r in rows)} E2={sum(r["decision_final"]=="E2" for r in rows)} I={sum(r["decision_final"]=="I" for r in rows)}')
    print(f'piloto={len(proposed)} filas; preservadas={len(base)}; formalizadas_247={len(additions)}; propuestas_etapa2_250={len(suffix)}')

if __name__=='__main__': main()
