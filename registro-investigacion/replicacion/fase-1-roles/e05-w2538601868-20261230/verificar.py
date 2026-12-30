import argparse
import csv
import hashlib
import io
import json
import pathlib
import subprocess
import re
from urllib.parse import urlsplit

BASE = '58914a5579c52c296058e235e3d99fda1e71f4d9'
W = 'W2538601868'
S = 'SRC-0472'
DOI = '10.1007/s10270-016-0567-4'
TITLE = 'Mining Team Compositions for Collaborative Work in Business Processes'
DIR = 'registro-investigacion/replicacion/fase-1-roles/e05-w2538601868-20261230'
PATHS = {'pilot':'registro-investigacion/piloto.csv','sources':'02-bibliografia/fuentes.csv','cohort':'registro-investigacion/replicacion/fase-1-roles/e05-cruce-5757-adenda52-20261227/salida/cohorte.csv','saldo':'registro-investigacion/replicacion/fase-1-roles/e05-saldo-1534-prioridad-17-20261228/saldo-1534.csv','semantic':'registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv','status':'STATUS.md','index':'incidencias/indice.md','log':'registro-investigacion/bitacora-sesiones.md'}
def require(ok,msg):
    if not ok: raise AssertionError(msg)
def rows(data): return list(csv.DictReader(io.StringIO(data.decode('utf-8'),newline='')))
def git_show(repo,path): return subprocess.check_output(['git','-C',str(repo),'show',f'{BASE}:{path}'])
def blob_sha(data): return hashlib.sha1(f'blob {len(data)}\0'.encode()+data).hexdigest()
def strip_once(data,block,label):
    block=block.encode('utf-8'); require(data.count(block)==1,f'adenda faltante o duplicada: {label}'); return data.replace(block,b'',1)
def csv_bytes(records):
    out=io.StringIO(newline=''); w=csv.DictWriter(out,fieldnames=list(records[0].keys()),lineterminator='\n'); w.writeheader(); w.writerows(records); return out.getvalue().encode('utf-8')
def contains_private_reference(text):
    without_urls = re.sub(r"(?i)https?://[^\s<>\"')\]]+", "", text)
    if re.search(r"(?i)file://|\blocalhost\b", without_urls):
        return True
    if re.search(r"(?<![A-Za-z0-9])/(?:[A-Za-z0-9._-]+/)+", without_urls):
        return True
    if re.search(r"(?<![0-9])(?:10(?:\.[0-9]{1,3}){3}|127(?:\.[0-9]{1,3}){3}|192\.168(?:\.[0-9]{1,3}){2}|172\.(?:1[6-9]|2[0-9]|3[01])(?:\.[0-9]{1,3}){2})(?![0-9])", text):
        return True
    for host in re.findall(r"(?i)https?://([^/\s?#)]+)", text):
        host = host.rsplit('@', 1)[-1].split(':', 1)[0].lower().rstrip('.')
        if host not in {'github.com', 'www.github.com', 'api.github.com', 'doi.org', 'www.doi.org'}:
            return True
    return False
def validate(base,candidate,decision,evidence_dir):
    pilot0,pilot1=rows(base['pilot']),rows(candidate['pilot']); sources0,sources1=rows(base['sources']),rows(candidate['sources']); cohort=rows(base['cohort'])
    require(len(cohort)==2346 and len({r['identidad'] for r in cohort})==2346 and sum(r['identidad']==W for r in cohort)==1,'identidad fija o censo incorrecto')
    require(len(pilot0)==898 and sum(r['etapa2']=='I' for r in pilot0)==314,'conteo de piloto base incorrecto')
    require(len(sources0)==430 and sources0[-1]['id']=='SRC-0447','catálogo base incorrecto')
    require(not any(r['id']==W for r in pilot0),'identidad ya presente en piloto base'); require(not any(r['id']==S for r in sources0),'SRC-0472 ya presente en catálogo base')
    saldo=[r for r in rows(base['saldo']) if r['clave']==W]; sem=[r for r in rows(base['semantic']) if r['identidad']==W]
    require(len(saldo)==1 and saldo[0]['estado_414']=='P','saldo base no conserva P única'); require(len(sem)==1 and sem[0]['decision_semantica']=='P','adjudicación semántica base no conserva P única')
    require(candidate['saldo']==base['saldo'] and candidate['semantic']==base['semantic'],'se modificó saldo o adjudicación semántica')
    require(pilot1[:-1]==pilot0 and sources1[:-1]==sources0,'se alteró, reordenó o eliminó fila previa')
    require(len(pilot1)==899 and sum(r['etapa2']=='I' for r in pilot1)==315,'conteo piloto candidato incorrecto'); require(len(sources1)==431,'conteo catálogo candidato incorrecto')
    pr,sr=pilot1[-1],sources1[-1]
    require(pr['id']==W and pr['etapa1']=='P' and pr['etapa2']=='I' and not pr['duplicado_de'],'etapas o identidad propuestas incorrectas')
    require('§3.1' in pr['motivo_etapa2'] and 'No establece identidad persistente' in pr['motivo_etapa2'],'localizadores o límites ausentes en piloto')
    require(sr['id']==S and sr['status']=='I parcial etapa 2' and sr['doi']==DOI,'registro bibliográfico no corresponde')
    require(sr['title']==TITLE and sr['year']=='2016' and sr['authors'].startswith('Stefan Schönig; Cristina Cabanillas; Claudio Di Ciccio'),'metadatos bibliográficos incorrectos')
    require(sr['url']=='https://doi.org/'+DOI,'URL debe ser identificador DOI público'); require(W in sr['notes'] and DOI in sr['notes'],'vínculo fuente-identidad ausente'); require('no se incorpora' in sr['access_level'] and 'redistribución' in sr['access_level'],'límite de redistribución ausente')
    status_block='''### E-05 · W2538601868 · propuesta de I parcial de etapa 2 · 30-12-2026\n\n[Expediente](registro-investigacion/replicacion/fase-1-roles/e05-w2538601868-20261230/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [reservas registradas hasta SRC-0471 en #76/8210276578](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8210276578). La propuesta mantiene P en etapa 1 y limita I de etapa 2 a la formalización de composiciones de equipo y relaciones de recursos/identidades, grupos y roles para procesos colaborativos. La manifestación cotejada se identifica como preprint del manuscrito publicado y consigna el DOI exacto; no se presenta como VOR. Dos lecturas concordantes: fig. 1, p. 3; §3.1 y def. 1, pp. 8–9; def. 2 y ejemplo, pp. 9–10; §§3.4–3.5, pp. 13–16. No acredita identidad persistente o continuidad de una adscripción, mandato, autoridad jurídica ni acto. No se adjunta el PDF ni se afirma una licencia de redistribución. Si esta propuesta se integra por sí sola sobre la base `58914a5579c52c296058e235e3d99fda1e71f4d9`, la proyección es 816/2.346 definitivas, 1.530 P/A (1.519 P + 11 A), 315 I globales, 899 filas de piloto y 431 fuentes. Son cifras condicionadas, no estado integrado; la propuesta se conciliará con #468–472. Sin cambios de citas, recibos ni listas salientes. Fase 1 continúa abierta.\n\n'''
    index_block='''## E-05 · W2538601868 · #131 · propuesta parcial de etapa 2 · 30-12-2026\n\n[Expediente](../registro-investigacion/replicacion/fase-1-roles/e05-w2538601868-20261230/README.md). Responsable: César Benjamín. La identidad fija conserva P en etapa 1; se propone I parcial de etapa 2 para el modelo de composición de equipos y relaciones organizacionales descrito en la manifestación identificada por el DOI `10.1007/s10270-016-0567-4`. Dos lecturas concordantes, con localizadores en el expediente. La manifestación se identifica como preprint, no como VOR; el PDF no se adjunta y no se alega permiso de redistribución. Se propone `SRC-0472`, siguiente ID disponible después de las reservas visibles hasta `SRC-0471` en #76/8210276578, sujeto a revisión. No se modifica el saldo ni se cuenta como integrada antes de revisión exacta y fusión legítima; conciliación posterior a #468–472.\n\n'''
    log_block='''## 2026-12-30 (CDMX) · W2538601868 · cotejo textual de manifestación preprint\n\n[Expediente](replicacion/fase-1-roles/e05-w2538601868-20261230/README.md): dos lecturas concordantes de la manifestación que declara ser preprint del manuscrito publicado por Springer y lleva el DOI exacto. La propuesta conserva P en etapa 1 y plantea I parcial de etapa 2 solo para composición de equipos/recursos y roles en procesos. Localizadores: fig. 1, p. 3; §3.1 y def. 1, pp. 8–9; def. 2 y ejemplo, pp. 9–10; §§3.4–3.5, pp. 13–16. No se infieren continuidad de adscripción, mandato, autoridad jurídica ni acto; no se presenta como VOR ni se adjunta el PDF. Base `58914a5579c52c296058e235e3d99fda1e71f4d9`; revisión e integración pendientes; sin cambios integrados a 815/2.346 ni a 1.531 P/A.\n\n'''
    for k,block in [('status',status_block),('index',index_block),('log',log_block)]: require(strip_once(candidate[k],block,k)==base[k],f'historia previa alterada: {k}')
    require(decision['base_commit']==BASE and decision['decision']['fixed_identity']==W,'base/decisión incorrecta')
    require(decision['decision']['stage1']=='P, conservada' and decision['decision']['stage2_proposed']=='I parcial','etapas incorrectas')
    require(decision['source']['source_id']==S and decision['source']['doi']==DOI and decision['source']['pdf_included'] is False,'fuente/alcance incorrectos')
    require(decision['source']['private_acquisition_details_included'] is False,'datos privados de adquisición incluidos')
    require(decision['projection_if_integrated']['integrated'] is False and decision['projection_if_integrated']['fixed_definitive_after']==816 and decision['projection_if_integrated']['pending_after']==1530,'proyección incorrecta o integrada')
    expected=[PATHS['sources'],PATHS['status'],PATHS['index'],PATHS['log'],PATHS['pilot'],DIR+'/README.md',DIR+'/decision.json',DIR+'/verificar.py',DIR+'/SHA256SUMS']
    require(decision['changed_paths']==expected,'lista de rutas incorrecta')
    for k in PATHS: require(decision['base_file_blobs'][k]==blob_sha(base[k]),f'blob base incorrecto: {k}')
    require(not any(p.name.lower().endswith('.pdf') for p in evidence_dir.iterdir()),'PDF en expediente')
    text=(evidence_dir/'README.md').read_text()+ (evidence_dir/'decision.json').read_text()
    require(not contains_private_reference(text),'el expediente incluye referencias privadas de adquisición')
    return True
def run_tests(base,candidate,decision,evidence_dir):
    bad=dict(candidate); r=rows(bad['pilot']); r[-1]=dict(r[-1]); r[-1]['etapa1']='I'; bad['pilot']=csv_bytes(r); reject(base,bad,decision,evidence_dir,'cambio de P en etapa 1')
    bad=dict(candidate); r=rows(bad['pilot']); r.append(dict(r[-1])); bad['pilot']=csv_bytes(r); reject(base,bad,decision,evidence_dir,'duplicación de identidad')
    bad=dict(candidate); bad['sources']=bad['sources'].replace(b'W2538601868',b'W2538601869',1); reject(base,bad,decision,evidence_dir,'desvinculación de fuente e identidad')
    bad=dict(candidate); r=rows(bad['pilot']); r[1]=dict(r[1]); r[1]['motivo']+=' alteración'; bad['pilot']=csv_bytes(r); reject(base,bad,decision,evidence_dir,'mutación histórica')
    bad=dict(candidate); r=rows(bad['pilot']); r[-1]=dict(r[-1]); r[-1]['etapa2']='E1'; bad['pilot']=csv_bytes(r); reject(base,bad,decision,evidence_dir,'cambio de I parcial')
def reject(base,candidate,decision,evidence_dir,label):
    try: validate(base,candidate,decision,evidence_dir)
    except (AssertionError,KeyError): print('negativo correcto: '+label+' rechazado')
    else: raise AssertionError('no se rechazó: '+label)
def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repo',required=True,type=pathlib.Path); ap.add_argument('--candidate-dir',required=True,type=pathlib.Path); ap.add_argument('--pruebas',action='store_true'); args=ap.parse_args()
    base={k:git_show(args.repo,p) for k,p in PATHS.items()}; candidate={k:((args.candidate_dir/p).read_bytes() if (args.candidate_dir/p).exists() else base[k]) for k,p in PATHS.items()}; evidence=args.candidate_dir/DIR; decision=json.loads((evidence/'decision.json').read_text())
    validate(base,candidate,decision,evidence); sums={}
    for line in (evidence/'SHA256SUMS').read_text().splitlines(): h,name=line.split('  ',1); sums[name]=h
    for name,h in sums.items(): require(hashlib.sha256((evidence/name).read_bytes()).hexdigest()==h,f'SHA-256 incorrecto: {name}')
    require(set(sums)=={'README.md','decision.json','verificar.py'},'manifiesto SHA incompleto/extra')
    if args.pruebas: run_tests(base,candidate,decision,evidence)
    print('OK: 816/2.346 y 1.530 P/A solo proyectados; una I parcial propuesta; 899 piloto y 431 fuentes proyectadas; cinco negativos; saldo y adjudicación base intactos; PDF=0.')
if __name__=='__main__': main()
