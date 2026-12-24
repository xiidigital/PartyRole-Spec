#!/usr/bin/env python3
"""Control cerrado de la formalización E-05/#247; no consulta servicios externos."""
import csv, hashlib, io, re, subprocess, sys, tempfile
from pathlib import Path

ROOT=Path(__file__).resolve().parents[4]
PKG=Path(__file__).resolve().parent
SRC=ROOT/'registro-investigacion/replicacion/fase-1-roles/consolidado-907-propuestas-20261222/adjudicacion-final.csv'
BASE='bc05cc6923ed158e99926b29ee9fcccab87487d9'
SOURCE_SHA='1cb1f89aa14b3ea89b7f3ec1680f5aa150034b02c272469c4673129385790c70'
PILOT=PKG/'piloto-propuesto-326.csv'
SOURCE_PILOT=ROOT/'registro-investigacion/replicacion/fase-1-roles/salientes-43-nuevas-20261222/piloto-propuesto-326.csv'
FORMAL=PKG/'adjudicacion-formal-210.csv'
FIELDS=['grupo','id_proveedor','id_piloto','doi','titulo','cohorte','apariciones','decision_final','etapa1','etapa2','nivel_evidencia','fuente_localizador','motivo_fuente','motivo_revision','regla_aplicada','tipo_huella','bytes_archivo','sha256_archivo','sha256_resumen_utf8','copia_publicada','copia_privada_conservada','limite_derechos','coincidencia_piloto_id','coincidencia_piloto_doi','mecanismo_independiente','cita_semilla']

def rows(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def parse(raw):return list(csv.DictReader(io.StringIO(raw.decode('utf-8-sig'),newline='')))
def canon(s):
    s=(s or '').strip(); m=re.fullmatch(r'https?://openalex\.org/(W\d+)',s,re.I); return m.group(1) if m else s
def doi(s):return (s or '').strip().casefold()
def require(ok,msg):
    if not ok:raise ValueError(msg)
def getbase():return subprocess.check_output(['git','show',f'{BASE}:registro-investigacion/piloto.csv'],cwd=ROOT)
def source():
    raw=SRC.read_bytes(); require(hashlib.sha256(raw).hexdigest()==SOURCE_SHA,'SHA fuente #247 cambió'); return parse(raw)
def validate(formal, source_rows, pilot_raw):
    require(len(formal)==210,'conteo formal no es 210')
    bygroup={r['grupo']:r for r in source_rows if r['decision_final'] in {'E1','E2','I'}}
    require(len(bygroup)==210,'fuente no contiene exactamente 210 decisiones finales')
    require(len({r['grupo'] for r in formal})==210,'grupo duplicado')
    require({r['grupo'] for r in formal}==set(bygroup),'conjunto de identidades distinto de adjudicación')
    counts={d:sum(r['decision_final']==d for r in formal) for d in ('E1','E2','I')}
    require(counts=={'E1':188,'E2':6,'I':16},f'saldos incorrectos: {counts}')
    for row in formal:
        src=bygroup[row['grupo']]
        for a,b in [('id_proveedor','id_proveedor'),('doi','doi'),('titulo','titulo'),('cohorte','cohorte'),('apariciones','apariciones'),('decision_final','decision_final'),('nivel_evidencia','nivel_evidencia'),('fuente_localizador','fuente_localizador'),('motivo_fuente','motivo_fuente'),('motivo_revision','motivo_revision'),('regla_aplicada','regla_aplicada'),('tipo_huella','tipo_huella'),('bytes_archivo','bytes_archivo'),('sha256_archivo','sha256_archivo'),('sha256_resumen_utf8','sha256_resumen_utf8'),('copia_publicada','copia_publicada'),('copia_privada_conservada','copia_privada_conservada'),('limite_derechos','limite_derechos'),('coincidencia_piloto_id','coincidencia_piloto_id'),('coincidencia_piloto_doi','coincidencia_piloto_doi')]:
            require(row[a]==src[b],f'{row["grupo"]}: {a} difiere de adjudicación')
        d=row['decision_final']; expected=('E1','') if d=='E1' else ('P',d)
        require((row['etapa1'],row['etapa2'])==expected,f'{row["grupo"]}: etapa incorrecta')
        require(row['id_piloto']==canon(src['id_proveedor']),f'{row["grupo"]}: ID piloto no canónico')
        require(row['mecanismo_independiente']=='no se deriva de la decisión formal','inferencias de mecanismo')
        require(row['cita_semilla']=='no evaluada en este bloque; apariciones no equivalen a citas','inferencias de cita')
    ids=[canon(r['id_proveedor']).casefold() for r in formal]
    dois=[doi(r['doi']) for r in formal if r['doi']]
    require(len(ids)==len(set(ids)),'ID sustituido/duplicado')
    require(len(dois)==len(set(dois)),'DOI duplicado')
    base_raw=getbase(); base=parse(base_raw)
    require(hashlib.sha256(base_raw).hexdigest()=='fb942b2d36b1a078a9d2ba85a10047f328525f99ff97789bfe2ae1b5ae10099f','piloto base no coincide con corte')
    oldids={canon(r['id']).casefold() for r in base}; olddois=set()
    for r in base:
        for m in re.finditer(r'(?i)(?:doi\s*[: ]\s*|doi\.org/)(10\.\d{4,9}/[^\s\]]+)',(r.get('motivo','')+' '+r.get('motivo_etapa2',''))):olddois.add(doi(m.group(1).rstrip('.,;:)')))
    require(not(set(ids)&oldids),'colisión ID piloto')
    require(not(set(dois)&olddois),'colisión DOI piloto')
    # `pilot_raw` es el snapshot histórico propio de este paquete, no el
    # instrumento compartido que puede contener formalizaciones posteriores.
    live=parse(pilot_raw)
    require(len(live)==326,'snapshot histórico propio debe tener 326 filas')
    require(pilot_raw.startswith(base_raw),'prefijo histórico de 108 filas alterado')
    require(pilot_raw==SOURCE_PILOT.read_bytes(),'snapshot propio distinto del artefacto fuente de #250')
    added=live[len(base):len(base)+210]
    require(len(added)==210,'filas formalizadas de #247 no son 210')
    suffix=live[len(base)+210:]
    require(len(suffix)==8,'el sufijo de #250 debe conservar ocho propuestas')
    require(all(r.get('etapa1')=='P' and r.get('etapa2')=='E1' for r in suffix),'el sufijo posterior a #247 no conserva las ocho E1 de etapa 2 de #250')
    formal_byid={r['id_piloto']:r for r in formal}
    require(len({r['id'] for r in added})==210,'ID duplicado en filas piloto añadidas')
    require({r['id'] for r in added}==set(formal_byid),'conjunto piloto añadido distinto')
    for p in added:
        f=formal_byid[p['id']]
        require(p['etapa1']==f['etapa1'] and p['etapa2']==f['etapa2'],f'{f["grupo"]}: etapa piloto divergente')
        require(f['grupo'] in p['motivo'] and f['fuente_localizador'] in p['motivo'],f'{f["grupo"]}: piloto omite trazabilidad')
    require(sum(r['decision_final']=='E1' for r in formal)==188 and sum(r['decision_final']=='E2' for r in formal)==6 and sum(r['decision_final']=='I' for r in formal)==16,'saldos cambiaron')
    return {'formal':len(formal),'E1':counts['E1'],'E2':counts['E2'],'I':counts['I'],'apariciones':sum(int(r['apariciones']) for r in formal),'snapshot_historico_total':len(live),'historicas_preservadas':len(base),'formalizadas_247':len(added),'propuestas_posteriores_250':len(suffix),'P_D_fuera_de_adjudicacion':697}

def negatives(formal,src):
    tests=[]
    def rejected(name,mut):
        x=[dict(r) for r in formal];mut(x)
        try:validate(x,src,PILOT.read_bytes())
        except (ValueError,KeyError):tests.append(name);return
        raise AssertionError('control negativo no rechazado: '+name)
    rejected('inclusión injustificada/cambio categoría',lambda x:x[0].update(decision_final='I'))
    rejected('sustitución ID',lambda x:x[0].update(id_proveedor='W0000000000'))
    rejected('duplicación',lambda x:x.__setitem__(1,dict(x[0])))
    rejected('omisión/conteo',lambda x:x.pop())
    rejected('DOI sustituido',lambda x:x[0].update(doi='10.9999/incorrecto'))
    rejected('apariciones alteradas',lambda x:x[0].update(apariciones='999'))
    rejected('sha256_resumen_utf8 sustituido',lambda x:x[0].update(sha256_resumen_utf8='a'*64))
    original=PILOT.read_bytes()
    parsed=parse(original)
    fields=list(parsed[0])
    def encode(rows):
        out=io.StringIO(newline=''); w=csv.DictWriter(out,fieldnames=fields,lineterminator='\n'); w.writeheader(); w.writerows(rows)
        return out.getvalue().encode('utf-8')
    for label,bad in [
        ('truncado de ocho E1 #250',b'\n'.join(original.splitlines()[:-8])+b'\n'),
        ('pérdida de una fila formal #247',encode(parsed[:108]+parsed[109:])),
        ('sustitución de ID en sufijo #250',encode(parsed[:-1]+[{**parsed[-1],'id':'W0000000000'}])),
        ('sufijo indebido de etapa #250',encode(parsed[:-1]+[{**parsed[-1],'etapa2':'I'}])),
    ]:
        try:validate(formal,src,bad)
        except (ValueError,KeyError):tests.append(label);continue
        raise AssertionError('control negativo no rechazado: '+label)
    return tests

def main():
    fr=rows(FORMAL); sr=source(); result=validate(fr,sr,PILOT.read_bytes()); print('OK',result)
    if '--controles-negativos' in sys.argv:print('NEGATIVOS rechazados:',', '.join(negatives(fr,sr)))
if __name__=='__main__':main()
