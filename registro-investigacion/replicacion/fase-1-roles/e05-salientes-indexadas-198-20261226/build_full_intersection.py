#!/usr/bin/env python3
"""Join all indexed reference W IDs to exact archived pilot/history aliases; offline only."""
import argparse, csv, json, pathlib, collections, importlib.util, hashlib
ROOT=pathlib.Path(__file__).resolve().parent
SPEC=importlib.util.spec_from_file_location('base_build',ROOT/'build.py')
base=importlib.util.module_from_spec(SPEC); SPEC.loader.exec_module(base)
def readcsv(p): return base.readcsv(p)
def main(snapshot_dir):
    snap=pathlib.Path(snapshot_dir).resolve()
    base.SNAP=snap; base.REG=snap/'registro-investigacion'; base.PHASE=base.REG/'replicacion/fase-1-roles'; base.PILOT=base.REG/'piloto.csv'; base.FUENTES=snap/'02-bibliografia/fuentes.csv'; base.SEM=base.PHASE/'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'
    pilot=readcsv(base.PILOT)
    current={r['id']:r for r in pilot if r.get('id')}
    I={r['id'] for r in pilot if r.get('etapa2')=='I'}
    P={r['id'] for r in pilot if r.get('etapa1')=='P' and r.get('etapa2')!='I'}
    inv_path=base.PHASE/'campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
    sem_path=base.PHASE/'campana-metadata-e05-pd-1969-local-20261223/adjudicacion-semantica-1708.csv'
    disposition_path=base.PHASE/'disposicion-saldo-historico-1791-20261224/disposicion-1791.csv'
    historical_pilot_path=base.PHASE/'formalizacion-r6-51-e1-etapa1-20261223/piloto-historico-326.csv'
    inventory=readcsv(inv_path); sem=readcsv(sem_path); disposition=readcsv(disposition_path); hpilot=readcsv(historical_pilot_path)
    wmap=collections.defaultdict(set); doi_map=collections.defaultdict(set); evidence=collections.defaultdict(set)
    work_dois=collections.defaultdict(set); identity_dois=collections.defaultdict(set)
    # Direct W keys in all current pilot categories, not only I/P.
    for ident in current:
        w=base.workid(ident)
        if w:wmap[w].add(ident);evidence[(w,ident)].add('ID W exacto del piloto al corte')
    # Explicit archival semantic crosswalks.
    for r in sem:
        ident=r.get('identidad',''); w=base.workid(r.get('id_openalex_respuesta')); d=base.normdoi(r.get('doi_respuesta_primario'))
        if w and ident:wmap[w].add(ident);evidence[(w,ident)].add('W exacto de respuesta en adjudicacion-semantica-1708')
        if d and ident:doi_map[d].add(ident);identity_dois[ident].add(d)
        if w and d:work_dois[w].add(d)
    # Inventory's explicit W and DOI columns.
    inv_by_w=collections.defaultdict(list)
    for r in inventory:
        ident=r.get('identidad','');w=base.workid(r.get('id_openalex'));d=base.normdoi(r.get('doi'))
        if w and ident:wmap[w].add(ident);evidence[(w,ident)].add('id_openalex exacto en inventario-pd-1969')
        if w:inv_by_w[w].append(r)
        if d and ident:doi_map[d].add(ident);identity_dois[ident].add(d)
        if w and d:work_dois[w].add(d)
    # Historical pilot exact W identities.
    for r in hpilot:
        ident=r.get('id','');w=base.workid(ident)
        if w and ident:wmap[w].add(ident);evidence[(w,ident)].add('ID exacto en piloto-historico-326')
    # Archived metadata source works can themselves serve as exact W/DOI alias anchors.
    records=base.load_records(I,P,*base.exact_maps(I,P))
    bysource={}
    for r in records:
        old=bysource.get(r['identity'])
        if old is not None and old['refs']!=r['refs']:raise SystemExit('duplicate source records have different referenced_works arrays: '+r['identity'])
        bysource.setdefault(r['identity'],r)
        w=base.workid(r.get('openalex_work_id'));d=base.normdoi(r.get('doi'))
        if w:wmap[w].add(r['identity']);evidence[(w,r['identity'])].add('W exacto de metadatos archivados de la fuente')
        if d:doi_map[d].add(r['identity']);identity_dois[r['identity']].add(d)
        if w and d:work_dois[w].add(d)
    for r in readcsv(base.FUENTES):
        d=base.normdoi(r.get('doi'));ident=r.get('id','')
        if d and ident:doi_map[d].add(ident);identity_dois[ident].add(d)
    # The referenced_works field contains W identifiers. A DOI alias is applied only when
    # an archived record explicitly ties that exact W to a DOI; no title matching is used.
    counts=collections.Counter(); citing=collections.defaultdict(set)
    for source,rec in bysource.items():
        if not rec['refs_valid']:continue
        for raw in rec['refs']:
            w=base.workid(raw)
            if not w:continue
            counts[w]+=1;citing[w].add(source)
    dby={r.get('clave',''):r for r in disposition}
    hby={r.get('id',''):r for r in hpilot if r.get('id')}
    rows=[];status_counts=collections.Counter();status_appearances=collections.Counter();historic_counts=collections.Counter();historic_apps=collections.Counter();ambiguous=[]
    for w,n in sorted(counts.items()):
        direct=set(wmap.get(w,set()))
        doi_values=set(work_dois.get(w,set()))
        keys=set(direct)
        for d in doi_values:keys.update(doi_map.get(d,set()))
        keys.discard('')
        # Canonicalize multiple exact IDs only when the W's archived DOI and every ID's
        # archived DOI are the same exact normalized DOI; otherwise keep the row ambiguous.
        if len(keys)>1 and len(doi_values)==1:
            exact_doi=next(iter(doi_values))
            doi_keys={k for k in keys if exact_doi in identity_dois.get(k,set())}
            if doi_keys==keys:
                current_keys=keys & set(current)
                pending_keys=keys & set(dby)
                inv_keys={r.get('identidad') for r in inv_by_w.get(w,[]) if r.get('identidad')} & keys
                if len(current_keys)==1: canonical=next(iter(current_keys))
                elif len(pending_keys)==1: canonical=next(iter(pending_keys))
                elif len(inv_keys)==1: canonical=next(iter(inv_keys))
                else: canonical=sorted(keys)[0]
                alias_keys=keys
            else: canonical='';alias_keys=set()
        else: alias_keys=set()
        if len(keys)>1 and not alias_keys:
            status='AMBIGUOUS_EXACT_KEYS';historic='AMBIGUOUS';canonical=';'.join(sorted(keys));basis='Varias claves W/DOI exactas sin un DOI exacto común'
            ambiguous.append(w)
        elif not keys:
            status='UNMATCHED_NO_EXACT_ALIAS';historic='NOT_ESTABLISHED_FROM_ARCHIVED_ANCHORS';canonical='';basis=''
        else:
            if len(keys)==1:canonical=next(iter(keys))
            ev=set(evidence.get((w,canonical),set()))
            if alias_keys:ev.add('Alias DOI exacto normalizado enlaza '+ ';'.join(sorted(alias_keys)))
            basis='; '.join(sorted(ev))
            p=current.get(canonical)
            if p: status=p.get('etapa2') or p.get('etapa1') or 'NO_OFFICIAL_STAGE'
            elif canonical in dby:
                d=dby[canonical]
                if d.get('estado_piloto_congelado') not in ('','SIN_FILA'):status=d.get('estado_piloto_congelado')
                elif d.get('marca_inventario_historica')=='P':status='P'
                else:status='NO_CURRENT_OFFICIAL_STATUS'
            else:status='NO_CURRENT_OFFICIAL_STATUS'
            invs=inv_by_w.get(w,[])
            if canonical in dby:historic='PENDING_DISPOSITION_1791'
            elif canonical in hby:historic='DEFINITIVE_OR_RECORDED_IN_PILOT_HISTORIC_326'
            elif any(x.get('identidad')==canonical for x in invs):historic='IN_INVENTORY1969_NOT_IN_PENDING_DISPOSITION'
            elif canonical in current:historic='CURRENT_PILOT_KEY_HISTORICAL_MEMBERSHIP_UNRESOLVED'
            else:historic='EXACT_ALIAS_FOUND_HISTORICAL_MEMBERSHIP_UNRESOLVED'
        status_counts[status]+=1;status_appearances[status]+=n;historic_counts[historic]+=1;historic_apps[historic]+=n
        rows.append({'referenced_work_id':w,'indexed_reference_appearances':n,'distinct_source_i_count':len(citing[w]),'citing_i_ids':';'.join(sorted(citing[w])),'matched_canonical_key':canonical,'current_official_status':status,'historical_membership_status':historic,'exact_match_basis':basis})
    fields=list(rows[0])
    with (ROOT/'full-intersection-w1241.csv').open('w',encoding='utf-8',newline='') as f:
        out=csv.DictWriter(f,fieldnames=fields);out.writeheader();out.writerows(rows)
    summary={'source_cohort_I':198,'unique_reference_W':len(rows),'reference_appearances':sum(counts.values()),'mapped_to_exact_current_or_historical_key_unique':sum(v for k,v in status_counts.items() if k not in ('UNMATCHED_NO_EXACT_ALIAS','AMBIGUOUS_EXACT_KEYS')),'mapped_appearances':sum(v for k,v in status_appearances.items() if k not in ('UNMATCHED_NO_EXACT_ALIAS','AMBIGUOUS_EXACT_KEYS')),'unmatched_unique':status_counts['UNMATCHED_NO_EXACT_ALIAS'],'unmatched_appearances':status_appearances['UNMATCHED_NO_EXACT_ALIAS'],'ambiguous_unique':status_counts['AMBIGUOUS_EXACT_KEYS'],'ambiguous_appearances':status_appearances['AMBIGUOUS_EXACT_KEYS'],'current_status_unique':dict(sorted(status_counts.items())),'current_status_appearances':dict(sorted(status_appearances.items())),'historical_relation_unique':dict(sorted(historic_counts.items())),'historical_relation_appearances':dict(sorted(historic_apps.items())),'historical_pending_unique':historic_counts['PENDING_DISPOSITION_1791'],'historical_pending_appearances':historic_apps['PENDING_DISPOSITION_1791'],'note':'Sin coincidencia significa que no se enlazó por W o alias archivado exacto con las anclas inspeccionadas; no significa estar fuera de las 2.346 claves ni ausencia de cita. No se enlaza solo por título.'}
    (ROOT/'full-intersection-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__':
    ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);main(ap.parse_args().snapshot_dir)
