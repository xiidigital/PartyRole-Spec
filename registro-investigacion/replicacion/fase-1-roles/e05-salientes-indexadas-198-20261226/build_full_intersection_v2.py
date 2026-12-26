#!/usr/bin/env python3
"""Exact 1,241-W join against the reconstructed 2,346-key historic cohort."""
import argparse,csv,json,pathlib,collections,importlib.util,hashlib
ROOT=pathlib.Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location('base_build',ROOT/'build.py');base=importlib.util.module_from_spec(SPEC);SPEC.loader.exec_module(base)
EXCLUDED={'W4415532933','W3154360074','W7152552949','W7225742120'}
EXPECTED_PILOT_BLOB='a7a5369a95c78b47ab14dc11ddc3f26adcfc6010'
EXPECTED_INVENTORY_BLOB='f281d75879a8c94e7334468c3f952f7e4f6a0953'
def readcsv(p):return base.readcsv(p)
def gitblob(data):return hashlib.sha1(b'blob '+str(len(data)).encode()+bytes([0])+data).hexdigest()
def stage(r):return r.get('etapa2') or r.get('etapa1') or ''
def main(snapshot_dir,frozen_blob_path=None):
 snap=pathlib.Path(snapshot_dir).resolve();base.SNAP=snap;base.REG=snap/'registro-investigacion';base.PHASE=base.REG/'replicacion/fase-1-roles';base.PILOT=base.REG/'piloto.csv';base.FUENTES=snap/'02-bibliografia/fuentes.csv';base.SEM=base.PHASE/'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv';PH=base.PHASE
 blobpath=pathlib.Path(frozen_blob_path).resolve() if frozen_blob_path else ROOT/'piloto-congelado-572.csv'
 blobbytes=blobpath.read_bytes();actual_blob=gitblob(blobbytes)
 if actual_blob!=EXPECTED_PILOT_BLOB:raise SystemExit(f'frozen pilot blob mismatch {actual_blob}')
 with blobpath.open(encoding='utf-8-sig',newline='') as f: blob_rows=list(csv.DictReader(f))
 if len(blob_rows)!=572 or len({r.get('id') for r in blob_rows})!=572:raise SystemExit('expected exactly 572 unique pilot rows in frozen blob')
 present={r.get('id') for r in blob_rows};
 if present & EXCLUDED != EXCLUDED:raise SystemExit('not all four post-cut rows are in frozen blob')
 frozen_rows=[r for r in blob_rows if r.get('id') not in EXCLUDED]
 if len(frozen_rows)!=568 or len({r.get('id') for r in frozen_rows})!=568:raise SystemExit('excluding exactly the four post-cut IDs must leave 568 unique rows')
 inv_path=PH/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv';sem_path=PH/'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv';disp_path=PH/'disposicion-saldo-historico-1791-20261224/disposicion-1791.csv';hpilot_path=PH/'formalizacion-r6-51-e1-etapa1-20261223/piloto-historico-326.csv';frozen_manifest_path=PH/'disposicion-saldo-historico-1791-20261224/manifiesto.json'
 inventory=readcsv(inv_path);sem=readcsv(sem_path);disp=readcsv(disp_path);hpilot=readcsv(hpilot_path);current_rows=readcsv(base.PILOT)
 if len({r.get('identidad') for r in inventory})!=1969:raise SystemExit('inventory must contain 1,969 unique identities')
 hist_keys={r.get('identidad','') for r in inventory if r.get('identidad')} | {r.get('id','') for r in frozen_rows if r.get('id')}
 if len(hist_keys)!=2346:raise SystemExit(f'exact union inventory + frozen pilot minus four = {len(hist_keys)}, expected 2,346')
 frozen_by={r['id']:r for r in frozen_rows};disposition={r.get('clave',''):r for r in disp};current={r['id']:r for r in current_rows if r.get('id')}
 wmap=collections.defaultdict(set);doi_map=collections.defaultdict(set);work_dois=collections.defaultdict(set);identity_dois=collections.defaultdict(set);evidence=collections.defaultdict(set)
 def add_w(w,ident,why):
  w=base.workid(w)
  if w and ident:wmap[w].add(ident);evidence[(w,ident)].add(why)
 # Every current-pilot status, plus the exact frozen 568.
 for r in current_rows:
  add_w(r.get('id'),r.get('id'),'ID W exacto del piloto al corte')
 for r in frozen_rows:
  add_w(r.get('id'),r.get('id'),'ID exacto del piloto congelado de 568 filas')
 for r in hpilot:
  add_w(r.get('id'),r.get('id'),'ID exacto del piloto histórico archivado de 326 filas')
 for r in sem:
  ident=r.get('identidad','');w=base.workid(r.get('id_openalex_respuesta'));d=base.normdoi(r.get('doi_respuesta_primario'))
  add_w(w,ident,'W exacto de respuesta en adjudicacion-semantica-1708')
  if d and ident:doi_map[d].add(ident);identity_dois[ident].add(d)
  if w and d:work_dois[w].add(d)
 inv_by_w=collections.defaultdict(list)
 for r in inventory:
  ident=r.get('identidad','');w=base.workid(r.get('id_openalex'));d=base.normdoi(r.get('doi'))
  add_w(w,ident,'id_openalex exacto en inventario-pd-1969')
  if w:inv_by_w[w].append(r)
  if d and ident:doi_map[d].add(ident);identity_dois[ident].add(d)
  if w and d:work_dois[w].add(d)
 for key in disposition:
  if base.workid(key):add_w(key,key,'Clave W exacta de disposición histórica')
 records=base.load_records({r['id'] for r in current_rows if r.get('etapa2')=='I'},{r['id'] for r in current_rows if r.get('etapa1')=='P' and r.get('etapa2')!='I'},*base.exact_maps({r['id'] for r in current_rows if r.get('etapa2')=='I'},{r['id'] for r in current_rows if r.get('etapa1')=='P' and r.get('etapa2')!='I'}))
 bysource={}
 for r in records:
  old=bysource.get(r['identity'])
  if old is not None and old['refs']!=r['refs']:raise SystemExit('different duplicate source lists: '+r['identity'])
  bysource.setdefault(r['identity'],r)
  w=base.workid(r.get('openalex_work_id'));d=base.normdoi(r.get('doi'))
  add_w(w,r['identity'],'W exacto de metadatos archivados de la fuente I')
  if d:doi_map[d].add(r['identity']);identity_dois[r['identity']].add(d)
  if w and d:work_dois[w].add(d)
 for r in readcsv(base.FUENTES):
  d=base.normdoi(r.get('doi'));ident=r.get('id','')
  if d and ident:doi_map[d].add(ident);identity_dois[ident].add(d)
 refs=collections.Counter();citing=collections.defaultdict(set)
 for source,rec in bysource.items():
  if not rec['refs_valid']:continue
  for raw in rec['refs']:
   w=base.workid(raw)
   if w:refs[w]+=1;citing[w].add(source)
 dmap=disposition
 rows=[];status_counts=collections.Counter();status_apps=collections.Counter();cohort_counts=collections.Counter();cohort_apps=collections.Counter();amb=[]
 for w,n in sorted(refs.items()):
  keys=set(wmap.get(w,set()))
  for d in work_dois.get(w,set()):keys.update(doi_map.get(d,set()))
  keys.discard('')
  doi_values=set(work_dois.get(w,set()))
  alias_keys=set()
  if len(keys)>1 and len(doi_values)==1:
   d=next(iter(doi_values));dk={k for k in keys if d in identity_dois.get(k,set())}
   if dk==keys:
    current_keys=keys&set(current);histset=keys&hist_keys;pending=keys&set(dmap)
    if len(current_keys)==1:canon=next(iter(current_keys))
    elif len(histset)==1:canon=next(iter(histset))
    elif len(pending)==1:canon=next(iter(pending))
    else:canon=sorted(keys)[0]
    alias_keys=keys
   else:canon=''
  else:canon=next(iter(keys)) if len(keys)==1 else ''
  if len(keys)>1 and not alias_keys:
   status='AMBIGUOUS_EXACT_KEYS';cohort='AMBIGUOUS';canon=';'.join(sorted(keys));basis='Varias identidades W/DOI sin normalización exacta única';amb.append(w)
  elif not keys:
   status='UNMATCHED_NO_EXACT_ALIAS';cohort='UNRESOLVED_NO_EXACT_KEY';canon='';basis=''
  else:
   ev=set(evidence.get((w,canon),set()))
   if alias_keys:ev.add('Alias DOI exacto normalizado enlaza '+ ';'.join(sorted(alias_keys)))
   basis='; '.join(sorted(ev))
   if canon in current:status=stage(current[canon]) or 'NO_OFFICIAL_STAGE'
   elif canon in dmap:
    d=dmap[canon]
    status=d.get('estado_piloto_congelado') if d.get('estado_piloto_congelado') not in ('','SIN_FILA') else ('P' if d.get('marca_inventario_historica')=='P' else 'NO_OFFICIAL_STAGE')
   elif canon in frozen_by:status=stage(frozen_by[canon]) or 'NO_OFFICIAL_STAGE'
   else:status='NO_OFFICIAL_STAGE'
   if canon in hist_keys:cohort='IN_FROZEN_2346'
   elif canon in current:cohort='OUTSIDE_FROZEN_2346_EXACT_CURRENT_KEY'
   else:cohort='EXACT_KEY_MEMBERSHIP_UNRESOLVED'
  status_counts[status]+=1;status_apps[status]+=n;cohort_counts[cohort]+=1;cohort_apps[cohort]+=n
  invrows=inv_by_w.get(w,[])
  disp_row=dmap.get(canon,{}) if canon and canon not in ('AMBIGUOUS',) else {}
  frow=frozen_by.get(canon,{}) if canon and canon not in ('AMBIGUOUS',) else {}
  crow=current.get(canon,{}) if canon and canon not in ('AMBIGUOUS',) else {}
  evloc=[]
  if invrows:evloc.append('inventario-pd-1969:'+','.join(str(x.get('fuente_fila','')) for x in invrows))
  if canon in dmap:evloc.append('disposicion-1791:fila_csv='+str(disp_row.get('fila_csv','')))
  if canon in frozen_by:evloc.append('piloto-congelado-568:id='+canon)
  if canon in current:evloc.append('piloto-vigente:id='+canon+' stage='+status)
  if alias_keys:evloc.append('alias DOI exactos='+ ';'.join(sorted(alias_keys)))
  rows.append({'referenced_work_id':w,'indexed_reference_appearances':n,'distinct_source_i_count':len(citing[w]),'citing_i_ids':';'.join(sorted(citing[w])),'matched_canonical_key':canon,'current_official_status':status,'cohort_membership':cohort,'exact_match_basis':basis,'historical_evidence_locators':'; '.join(evloc)})
 with (ROOT/'full-intersection-v2-w1241.csv').open('w',encoding='utf-8',newline='') as f:
  out=csv.DictWriter(f,fieldnames=list(rows[0]));out.writeheader();out.writerows(rows)
 hist_counts=collections.Counter(r['current_official_status'] for r in rows if r['cohort_membership']=='IN_FROZEN_2346')
 hist_apps=collections.Counter();
 for r in rows:
  if r['cohort_membership']=='IN_FROZEN_2346':hist_apps[r['current_official_status']]+=int(r['indexed_reference_appearances'])
 summary={'pilot_blob_git_sha':actual_blob,'pilot_blob_rows':len(blob_rows),'excluded_post_cut_ids':sorted(EXCLUDED),'frozen_pilot_rows_after_exclusion':len(frozen_rows),'inventory_identities':len({r.get('identidad') for r in inventory if r.get('identidad')}),'historical_union_keys':len(hist_keys),'historical_union_intersection_size':len({r.get('identidad') for r in inventory if r.get('identidad')} & {r.get('id') for r in frozen_rows if r.get('id')}),'source_i_lists':len(bysource),'unique_reference_w':len(rows),'reference_appearances':sum(refs.values()),'unique_current_or_historical_matches':len(rows)-status_counts['UNMATCHED_NO_EXACT_ALIAS']-status_counts['AMBIGUOUS_EXACT_KEYS'],'current_status_unique':dict(sorted(status_counts.items())),'current_status_appearances':dict(sorted(status_apps.items())),'historical_cohort_status_unique':dict(sorted(hist_counts.items())),'historical_cohort_status_appearances':dict(sorted(hist_apps.items())),'cohort_membership_unique':dict(sorted(cohort_counts.items())),'cohort_membership_appearances':dict(sorted(cohort_apps.items())),'ambiguous_unique':status_counts['AMBIGUOUS_EXACT_KEYS'],'unmatched_unique':status_counts['UNMATCHED_NO_EXACT_ALIAS'],'unmatched_appearances':status_apps['UNMATCHED_NO_EXACT_ALIAS'],'note':'Solo alias W/DOI exactos. Una cita no constituye decisión de selección; los W no resueltos no se consideran fuera de la cohorte.'}
 (ROOT/'full-intersection-v2-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
 # derived filtered snapshot preserves exact parsed rows and confirms exclusion set, not original blob bytes
 with (ROOT/'pilot-frozen-568-derived.csv').open('w',encoding='utf-8',newline='') as f:
  out=csv.DictWriter(f,fieldnames=list(frozen_rows[0]));out.writeheader();out.writerows(frozen_rows)
 print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);ap.add_argument('--frozen-blob',default=str(ROOT/'piloto-congelado-572.csv'));args=ap.parse_args();main(args.snapshot_dir,args.frozen_blob)
