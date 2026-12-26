#!/usr/bin/env python3
"""Read-only verifier for the full-cohort W/alias cross and its four exclusions."""
import argparse,csv,json,pathlib,hashlib,collections,copy
ROOT=pathlib.Path(__file__).resolve().parent
EXPECTED_BLOB='a7a5369a95c78b47ab14dc11ddc3f26adcfc6010'
EXCLUDED={'W4415532933','W3154360074','W7152552949','W7225742120'}
def readcsv(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def fail(msg):raise ValueError(msg)
def validate(summary,rows,blob_rows,p23):
 if summary.get('pilot_blob_git_sha')!=EXPECTED_BLOB: fail('frozen blob identity mismatch')
 if len(blob_rows)!=572 or len({r.get('id') for r in blob_rows})!=572: fail('blob row identity/count mismatch')
 got={r.get('id') for r in blob_rows}
 if got & EXCLUDED != EXCLUDED: fail('four post-cut exclusions missing')
 if len(got-EXCLUDED)!=568: fail('filtered pilot does not have 568 unique rows')
 if summary.get('frozen_pilot_rows_after_exclusion')!=568: fail('summary filtered pilot count mismatch')
 if summary.get('inventory_identities')!=1969 or summary.get('historical_union_keys')!=2346: fail('historic cohort cardinality mismatch')
 if len(rows)!=1241 or len({r['referenced_work_id'] for r in rows})!=1241: fail('reference W identity omission or duplicate')
 if sum(int(r['indexed_reference_appearances']) for r in rows)!=1300: fail('reference appearance count mismatch')
 if summary.get('unique_reference_w')!=1241 or summary.get('reference_appearances')!=1300: fail('summary/reference count mismatch')
 if summary.get('unique_current_or_historical_matches')!=30: fail('matched key count mismatch')
 actual=collections.Counter(r['current_official_status'] for r in rows)
 apps=collections.Counter();coh=collections.Counter();coha=collections.Counter()
 for r in rows:
  apps[r['current_official_status']]+=int(r['indexed_reference_appearances'])
  coh[r['cohort_membership']]+=1;coha[r['cohort_membership']]+=int(r['indexed_reference_appearances'])
 if dict(sorted(actual.items()))!=summary.get('current_status_unique'):fail('current status counts mismatch')
 if dict(sorted(apps.items()))!=summary.get('current_status_appearances'):fail('current status appearance counts mismatch')
 if dict(sorted(coh.items()))!=summary.get('cohort_membership_unique'):fail('cohort membership counts mismatch')
 if dict(sorted(coha.items()))!=summary.get('cohort_membership_appearances'):fail('cohort membership appearance counts mismatch')
 if actual.get('P')!=23 or actual.get('I')!=7:fail('P/I identity reconciliation mismatch')
 if actual.get('E1',0) or actual.get('E2',0) or actual.get('D',0) or actual.get('A',0):fail('unexpected definitive stage appears')
 if len(p23)!=23 or {r['referenced_work_id'] for r in p23}!={r['referenced_work_id'] for r in rows if r['current_official_status']=='P'}:fail('P priority ledger is incomplete/duplicated')
 for r in p23:
  x=next(q for q in rows if q['referenced_work_id']==r['referenced_work_id'])
  if r['canonical_key']!=x['matched_canonical_key'] or r['current_status']!='P':fail('P priority identity/status mismatch')
  if r['cohort_membership']!='IN_FROZEN_2346':fail('P marked outside cohort')
 pc=collections.Counter(r['priority_bucket'][0] for r in p23)
 if pc!={'A':2,'B':4,'C':8,'D':5,'E':4}:fail('P evidence priority bucket counts mismatch')
 if sum(r['summary_level_conflicts_with_inventory_flag']=='yes' for r in p23)!=12:fail('summary/inventory evidence conflict count mismatch')
 if sum(r['summary_evidence_flag']=='si' and r['prior_query_flag']=='si' for r in p23)!=2:fail('archived summary/consultation flag count mismatch')
 return True
def main(snapshot):
 snap=pathlib.Path(snapshot); pp=snap/'registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/inventario-pd-1969.csv'
 sha=hashlib.sha256(pp.read_bytes()).hexdigest()
 if sha!='e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded':fail('inventory exact input hash mismatch')
 manifest=json.loads((snap/'registro-investigacion/replicacion/fase-1-roles/disposicion-saldo-historico-1791-20261224/manifiesto.json').read_text(encoding='utf8'))
 if manifest.get('externas_fuera_del_universo')!=sorted(EXCLUDED) and set(manifest.get('externas_fuera_del_universo',[]))!=EXCLUDED:fail('manifest excluded-ID list mismatch')
 if manifest.get('conteos',{}).get('universo')!=2346 or manifest.get('conteos',{}).get('piloto_historico')!=568:fail('historical manifest count mismatch')
 if manifest.get('anclas',{}).get('PILOTO_CONGELADO',{}).get('blob')!=EXPECTED_BLOB:fail('manifest frozen-pilot blob anchor mismatch')
 summary=json.loads((ROOT/'full-intersection-v2-summary.json').read_text(encoding='utf8'))
 rows=readcsv(ROOT/'full-intersection-v2-w1241.csv');blob=readcsv(ROOT/'piloto-congelado-572.csv');p23=readcsv(ROOT/'p23-priority.csv')
 validate(summary,rows,blob,p23)
 # In-memory negative controls: mutate identity, excluded-set effect, status and count; each must fail.
 tests=[]
 for label,mut in [
  ('omitted W row',lambda s,r,b,p:r.pop()),
  ('duplicated W row',lambda s,r,b,p:r.append(copy.deepcopy(r[0]))),
  ('status label changed',lambda s,r,b,p:r[0].update(current_official_status='P' if r[0]['current_official_status']!='P' else 'I')),
  ('wrong exclusion / 568 input',lambda s,r,b,p:b.pop()),
  ('P ledger omission',lambda s,r,b,p:p.pop()),
  ('cohort count corruption',lambda s,r,b,p:s.update(historical_union_keys=2345)),
 ]:
  s=copy.deepcopy(summary);r=copy.deepcopy(rows);b=copy.deepcopy(blob);p=copy.deepcopy(p23)
  mut(s,r,b,p)
  try:validate(s,r,b,p)
  except (ValueError,StopIteration):tests.append(label)
  else:fail('negative control did not detect '+label)
 if len(tests)!=6:fail('negative control count mismatch')
 print('PASS read-only; blob '+EXPECTED_BLOB+' rows=572 exclusions=4 retained=568; inventory=1969; union=2346; refs=1241/1300; I=7, P=23; negatives='+', '.join(tests))
if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--snapshot-dir',required=True);main(ap.parse_args().snapshot_dir)
