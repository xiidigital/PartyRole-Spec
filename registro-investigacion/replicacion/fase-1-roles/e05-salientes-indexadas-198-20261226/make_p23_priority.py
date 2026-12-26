#!/usr/bin/env python3
"""Generate a non-adjudicative priority ledger for the exact 23 P matches."""
import argparse,csv,pathlib,collections,sys
ROOT=pathlib.Path(__file__).resolve().parent
PIDS='W118380698 W1491753525 W1498444112 W1542600392 W1549434660 W1758946657 W1978812883 W1986158028 W2008710717 W2009390327 W2083177526 W2108234081 W2116046643 W229104840 W2406101076 W2492414288 W2799899844 W4213097648 W4213418540 W4234309508 W4292963424 W4392988614 W7124158316'.split()
def read(p): return list(csv.DictReader(open(p,encoding='utf-8-sig',newline='')))
def main(snapshot):
 p=pathlib.Path(snapshot)/'registro-investigacion/replicacion/fase-1-roles'
 inv=read(p/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv')
 disp=read(p/'disposicion-saldo-historico-1791-20261224/disposicion-1791.csv')
 cross=read(ROOT/'full-intersection-v2-w1241.csv')
 im={r['identidad']:r for r in inv}; dm={r['clave']:r for r in disp}; cm={r['referenced_work_id']:r for r in cross}
 out=[]
 for w in PIDS:
  c=cm[w]; key=c['matched_canonical_key']; r=im.get(w) or im.get(key) or {}; d=dm.get(key,{})
  level=d.get('nivel_evidencia','no_hay_nivel_en_disposicion_1791')
  flag=r.get('evidencia_resumen','not_in_inventory')
  conflict=level.startswith('resumen_') and flag=='no'
  if level=='resumen_historico_nivel_no_uniforme' and flag=='si': bucket='A — resumen/consulta señalados en inventario y nivel histórico; recuperar locator exacto'
  elif level=='resumen_asignable_mecanismo_plausible' and conflict: bucket='B — disposición dice resumen con mecanismo plausible, pero inventario marca evidencia_resumen=no; resolver locator'
  elif level=='resumen_asignable_otra_categoria' and conflict: bucket='C — disposición dice resumen asignable, pero inventario marca evidencia_resumen=no; resolver locator'
  elif level=='impedimento_literal_registrado': bucket='D — impedimento literal archivado; no reintentar ruta registrada'
  elif level in ('sin_resumen_asignable','P_SIN_RESUMEN_ASIGNABLE'): bucket='E — sin resumen asignable señalado en inventario; conservar P'
  else: bucket='F — revisar metadatos/decisión archivada antes de priorizar'
  out.append({'referenced_work_id':w,'canonical_key':key,'title':r.get('titulo',''),'doi':r.get('doi',''),'reference_appearances':c['indexed_reference_appearances'],'citing_i_ids':c['citing_i_ids'],'current_status':c['current_official_status'],'cohort_membership':c['cohort_membership'],'inventory_locator':r.get('fuente_fila',''),'inventory_local_locator':r.get('localizador',''),'archived_evidence_level':level,'archived_action':d.get('accion_documental_no_dictamen',''),'summary_evidence_flag':flag,'summary_level_conflicts_with_inventory_flag':'yes' if conflict else 'no','prior_query_flag':r.get('consulta_previa','not_in_inventory'),'archived_blocker_flag':r.get('impedimento_sin_reintento','not_in_inventory'),'priority_bucket':bucket,'next_offline_action':'Conservar P; recuperar únicamente el registro archivado/localizador existente y remitir evidencia para revisión independiente. No inferir inclusión ni exclusión.'})
 if len(out)!=23 or {r['referenced_work_id'] for r in out}!=set(PIDS): raise SystemExit('P cohort mismatch')
 with (ROOT/'p23-priority.csv').open('w',encoding='utf-8',newline='') as f:
  wr=csv.DictWriter(f,fieldnames=list(out[0]));wr.writeheader();wr.writerows(out)
 counts=collections.Counter(x['priority_bucket'][0] for x in out)
 print(f'rows={len(out)} bucket_counts={dict(sorted(counts.items()))}')
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);main(ap.parse_args().snapshot_dir)
