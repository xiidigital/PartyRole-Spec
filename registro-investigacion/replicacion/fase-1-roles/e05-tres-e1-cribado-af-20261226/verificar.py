#!/usr/bin/env python3
"""Comprobación reproducible de integridad y cohorte de la adenda, offline."""
import argparse,csv,io,json,hashlib,subprocess
from pathlib import Path
HERE=Path(__file__).resolve().parent
P='registro-investigacion/piloto.csv';C='02-bibliografia/fuentes.csv'
H='registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/'
def rows(b):return list(csv.DictReader(io.StringIO(b.decode('utf-8'),newline='')))
def blob(b):return hashlib.sha1(f'blob {len(b)}\0'.encode()+b).hexdigest()
def sha(b):return hashlib.sha256(b).hexdigest()
def main(base,cand,archive,saldo_path,ledger420):
 m=json.loads((HERE/'evidencias.json').read_text())
 def old(p):
  if p.startswith(H) and archive:return (archive/p[len(H):]).read_bytes()
  return (base/p).read_bytes() if base else subprocess.check_output(['git','show',m['base']+':'+p])
 bp,bc=old(P),old(C)
 assert blob(bp)==m['piloto_blob'] and blob(bc)==m['catalogo_blob']
 a,b=(HERE/'pilot-addendum.csv').read_bytes(),(HERE/'catalog-addendum.csv').read_bytes()
 np,nc=(cand/P).read_bytes(),(cand/C).read_bytes()
 assert np==bp+a.split(b'\n',1)[1] and nc==bc+b.split(b'\n',1)[1]
 pr,cat=rows(np),rows(nc);n=rows(a)
 assert len(pr)==len({r['id'] for r in pr})==858
 assert len(cat)==len({r['id'] for r in cat})==375
 assert sum(r['etapa2']=='I' for r in pr)==278
 inv,fr,sem=[old(H+x) for x in ('inventario-pd-1969.csv','piloto-base-379-snapshot.csv','adjudicacion-semantica-1708.csv')]
 assert [blob(x) for x in (inv,fr,sem)]==[m[x] for x in ('inventario_blob','frozen379_blob','semantica_blob')]
 idx={r['identidad']:r['id_openalex'].strip() or 'doi:'+r['doi'].strip().lower() for r in rows(inv)}
 universe=set(idx.values())|{r['id'] for r in rows(fr)}
 assert len(universe)==2346
 definitive=lambda r:r['etapa1'] in ('E1','D') or r['etapa2'] in ('I','E2','E1')
 old_keys={idx.get(r['id'],r['id']) for r in rows(bp) if definitive(r)}
 new_keys={idx.get(r['id'],r['id']) for r in n if definitive(r)}
 assert len(n)==len(new_keys)==3 and new_keys<=universe and not old_keys&new_keys
 # Demostración del contador histórico en el corte fijo de 1.653 pendientes.
 sb=saldo_path.read_bytes() if saldo_path else old('registro-investigacion/replicacion/fase-1-roles/conciliacion-saldo1653-20261226/saldo-1653.csv')
 assert sha(sb)=='61cbde6a47b545bfa3aa44ed13f5501e5bc8628d405da342e5c7c05550def0cd'
 saldo={r['identidad'] for r in rows(sb)}
 assert len(saldo)==1653 and {r['id'] for r in n}<=saldo
 op={r['id'] for r in rows(bp) if definitive(r)}
 cp={r['id'] for r in pr if definitive(r)}
 assert len(saldo&op)==94 and len(saldo&cp)==97
 assert 2346-(1653-len(saldo&op))==787 and 2346-(1653-len(saldo&cp))==790
 assert {r['id'] for r in n if r['etapa1']=='E1'}=={x['id'] for x in m['E1']}
 assert len(m['E1'])==3 and len(m['originales'])==0
 assert {r['id'] for r in n if r['etapa2']=='I'}=={x['id'] for x in m['originales']}
 assert {r['id'] for r in rows(b)}=={x['src'] for x in m['originales'] if not x.get('existing')}
 ss=rows(sem)
 for x in m['E1']:
  r=ss[x['row']-2]
  assert r['identidad']==x['id'] and r['id_openalex_respuesta']==x['w'] and idx[x['id']] in (x['w'],'doi:'+x['doi'].lower())
  assert r['resumen_asignable_a_edicion']=='si' and r['resumen_presente']=='si'
  assert r['doi_respuesta_primario']==x['doi'] and r['doi_match_kind']==x['doi_match_kind']
  assert r['archivo_json']==x['raw'] and r['sha256_respuesta']==x['rawSha']
  assert sha(r['resumen_reconstruido'].encode())==r['sha256_resumen_utf8']==x['abstractSha']
 for x in m['originales']:
  assert idx[x['id']] in (x['w'],'doi:'+x['doi'].lower()) and len(x['sha'])==64 and x['bytes']>0 and x['pages']>0
 assert not {x['id'] for x in m['reservas']}&{r['id'] for r in n}
 assert m['proyeccion']['definitivas']==790 and m['proyeccion']['pendientes']==2346-790
 # 596 claves distintas, provenientes del triage histórico #394. La traza documental no es dictamen.
 triage=rows((HERE.parent/'prioridad596-394-20261226/prioridad-596.csv').read_bytes())
 assert len(triage)==596
 tri={r['identidad']:r for r in triage}
 ledger=rows((HERE/'seguimiento-596.csv').read_bytes())
 assert len(ledger)==len({r['identidad'] for r in ledger})==596
 assert {x['identidad'] for x in ledger}==set(tri)
 assert sum(r['estado_proyectado']=='E1' for r in ledger)==3
 assert sum(r['propuesta_no_dictamen']=='E1' for r in ledger)==7
 assert sum(r['bloque'].startswith('AF') for r in ledger)==150
 assert sum(r['bloque'].startswith('AG') for r in ledger)==91
 assert sum(r['bloque'].startswith('AH') for r in ledger)==225
 assert sum(r['bloque']=='AI-D' for r in ledger)==39
 assert all(r['estado_proyectado']=='P' for r in ledger if r['bloque']=='AI-D')
 assert sum(r['bloque'].startswith('AJ') for r in ledger)==91
 assert sum(r['estado_proyectado']=='A' for r in ledger)==11
 prior420=rows(ledger420.read_bytes()) if ledger420 else rows(old('registro-investigacion/replicacion/fase-1-roles/e05-siete-cribado420-20261226/seguimiento-420.csv'))
 prior73=rows(old('registro-investigacion/replicacion/fase-1-roles/e05-cinco-capitulos-fort-20261226/seguimiento-73.csv'))
 assert not {x['identidad'] for x in ledger}&{x['identidad'] for x in prior420+prior73}
 for x in ledger:
  y=tri[x['identidad']]
  assert x['registro_saldo']==y['registro_saldo'] and x['registro_sem']==y['registro_sem']
  if x['registro_sem']:
   r=ss[int(x['registro_sem'])-2]
   assert r['identidad']==x['identidad'] and r['id_openalex_respuesta']==x['W_respuesta']
   assert x['sha256_raw_declarado']==r['sha256_respuesta']
   assert x['sha256_resumen_archivado']==r['sha256_resumen_utf8']
   if x['bloque'].startswith('AF'):
    assert sha(r['resumen_reconstruido'].encode())==x['sha256_resumen_recalculado']==r['sha256_resumen_utf8']
    if x['sha256_resumen_cotejo']!=x['sha256_resumen_recalculado']: assert x['identidad']=='SRC-S-0106' and x['estado_proyectado']=='P'
  assert (x['estado_proyectado']=='E1')==(x['identidad'] in cp)
  if not x['bloque'].startswith('AF'):assert x['estado_proyectado'] in ('P','A') and not x['sha256_resumen_recalculado']
 print('OK: 3 E1, 790/2346; 596 claves metadata-only y 582 P y 11 A; catálogo intacto')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--base',type=Path);p.add_argument('--candidate',type=Path);p.add_argument('--archive',type=Path);p.add_argument('--saldo',type=Path);p.add_argument('--ledger420',type=Path)
 a=p.parse_args();main(a.base,a.candidate or Path(subprocess.check_output(['git','rev-parse','--show-toplevel'],text=True).strip()),a.archive,a.saldo,a.ledger420)
