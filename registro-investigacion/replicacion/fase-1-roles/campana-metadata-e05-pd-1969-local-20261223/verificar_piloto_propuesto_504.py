#!/usr/bin/env python3
"""Valida localmente unión 61+259 y piloto propuesto de 504 filas."""
import csv,copy,json
from pathlib import Path
PKG=Path(__file__).resolve().parent
ROOT=PKG.parents[3]
def read(p):
 with open(p,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def check(k61,k259,cross88,rev259,sem,prev,pilotbase,pilot,formal,rec320,extras,e1list):
 a61={(r['lote'],r['identidad']):r for r in k61}; a259={(r['lote'],r['identidad']):r for r in k259}
 assert len(k61)==len(a61)==61 and len(k259)==len(a259)==259
 assert not set(a61)&set(a259)
 by88={r['identidad_candidata']:r for r in cross88}; assert len(cross88)==len(by88)==88
 assert set(r['identidad'] for r in k61)<=set(by88)
 semby={r['identidad']:r for r in sem}; prevby={r['identidad']:r for r in prev}
 assert len(sem)==len(semby)==1708 and len(prev)==len(prevby)==1708
 reviewby={r['identidad']:r for r in rev259}; assert len(rev259)==len(reviewby)==259
 recby={r['identidad']:r for r in rec320}; assert len(rec320)==len(recby)==320
 assert set(recby)=={r['identidad'] for r in k61+k259}
 for row in k61:
  k=row['identidad']; source=by88[k]; s=semby[k]
  assert s['lote']==row['lote'] and source['decision_revisada']==s['decision_semantica']
  assert recby[k]['decision_del_bloque']==source['decision_revisada']
 for row in k259:
  k=row['identidad']; assert semby[k]['lote']==row['lote']
  assert semby[k]['decision_semantica']==reviewby[k]['decision_revisada']==recby[k]['decision_del_bloque']
 assert sum(r['decision_del_bloque']=='E1' for r in rec320)==89
 assert sum(r['decision_del_bloque']=='P' for r in rec320)==231
 extrasby={r['identidad']:r for r in extras}
 assert len(extras)==len(extrasby)==27
 assert set(extrasby)==set(by88)-{r['identidad'] for r in k61}
 assert sum(r['decision_revisada']=='E1' for r in extras)==21
 assert sum(r['decision_revisada']=='P' for r in extras)==6
 prior_e1={r['identidad'] for r in prev if r['decision_semantica']=='E1'}
 current_e1={r['identidad'] for r in sem if r['decision_semantica']=='E1'}
 assert len(prior_e1)==66 and prior_e1<=current_e1
 assert len(current_e1)==125 and len(current_e1-prior_e1)==59
 assert {r['identidad'] for r in e1list}==current_e1 and len(e1list)==125
 candidate_ids=set(recby)
 assert sum(k in candidate_ids for k in current_e1)==89
 assert sum(k not in candidate_ids for k in current_e1)==36
 # Exact ID and DOI/edition reconciliation, never title-based.
 seen_doi={}
 for r in e1list:
  doi=r['doi_esperado'].strip().lower()
  if doi:
   assert doi not in seen_doi,(doi,seen_doi.get(doi),r['identidad'])
   seen_doi[doi]=r['identidad']
  assert not semby[r['identidad']]['alias_a_superviviente']
 base_ids={r['id'] for r in pilotbase}; assert len(pilotbase)==379
 assert not (base_ids&current_e1)
 assert len(pilot)==504 and len({r['id'] for r in pilot})==504
 assert pilot[:len(pilotbase)]==pilotbase
 assert {r['id'] for r in pilot[-125:]}==current_e1
 assert all(r['etapa1']=='E1' for r in pilot[-125:])
 assert formal==pilot, 'formal piloto.csv differs from the validated 504-row proposal'
 counts={'I':sum(r['etapa2']=='I' for r in formal),'E1':sum(r['etapa1']=='E1' for r in formal)+sum(r['etapa2']=='E1' for r in formal),'E2':sum(r['etapa2']=='E2' for r in formal),'D':sum(bool(r['duplicado_de']) or r['etapa1']=='D' for r in formal),'A':sum(r['etapa2']=='A' for r in formal)}
 assert counts=={'I':75,'E1':406,'E2':7,'D':3,'A':13},counts
 assert sum(counts[k] for k in ('I','E1','E2','D'))==491
 assert 2346-491==1855
 return True

def main():
 p=lambda n:PKG/n
 a=[read(p('propuestas-e1-61-historicas-entrada.csv')),read(p('propuestas-e1-259-entrada.csv')),read(p('validacion-subconjunto-propuestas-e1.csv')),read(p('revision-propuestas-e1-259.csv')),read(p('adjudicacion-semantica-1708.csv')),read(p('adjudicacion-semantica-1708-antes-259.csv')),read(p('piloto-base-379-snapshot.csv')),read(p('piloto-propuesto-504.csv')),read(ROOT/'registro-investigacion/piloto.csv'),read(p('propuestas-e1-320-reconciliacion.csv')),read(p('propuestas-e1-88-extra-27.csv')),read(p('e1-semanticas-validas-125.csv'))]
 check(*a)
 def reject(label,mut):
  b=copy.deepcopy(a); mut(*b)
  try:check(*b)
  except (AssertionError,KeyError):return label
  raise AssertionError('negative control accepted: '+label)
 def drop_old_e1(x,y,z,w,sem,prev,*_):
  key=next(r['identidad'] for r in prev if r['decision_semantica']=='E1')
  next(r for r in sem if r['identidad']==key)['decision_semantica']='P'
 tests=[]
 tests.append(reject('61 identity substitution',lambda x,*_:x[0].update(identidad='W0000000000')))
 tests.append(reject('61 duplicate',lambda x,*_:x.append(copy.deepcopy(x[0]))))
 tests.append(reject('61 omission',lambda x,*_:x.pop()))
 tests.append(reject('259 identity substitution',lambda x,y,*_:y[0].__setitem__('identidad','W0000000000')))
 tests.append(reject('259 duplicate',lambda x,y,*_:y.append(copy.deepcopy(y[0]))))
 tests.append(reject('candidate decision changed',lambda x,y,z,w,*_:w[0].__setitem__('decision_revisada','E2')))
 tests.append(reject('prior E1 omitted from pilot',lambda x,y,z,w,s,prev,pb,p,*_:p.pop()))
 tests.append(reject('pilot prefix mutation',lambda x,y,z,w,s,prev,pb,*_:pb[0].__setitem__('id','SRC-BAD')))
 tests.append(reject('formal pilot differs',lambda x,y,z,w,s,prev,pb,p,formal,*_:formal[0].__setitem__('id','SRC-BAD')))
 tests.append(reject('formal category changed',lambda x,y,z,w,s,prev,pb,p,formal,*_:formal[-1].__setitem__('etapa1','P')))
 tests.append(reject('duplicate DOI/edition',lambda x,y,z,w,s,prev,pb,p,formal,rec,ex,e1:e1[1].__setitem__('doi_esperado',e1[0]['doi_esperado'])))
 tests.append(reject('old E1 correction lost',drop_old_e1))
 m=json.loads((p('piloto-propuesto-504-manifest.json')).read_text())
 print(json.dumps({'result':'PASS','historical_61':{'E1':30,'P':31},'new_259':{'E1':59,'P':200},'combined_320':{'E1':89,'P':231},'outside_27':{'E1':21,'P':6},'all_semantic_E1':125,'other_E1_outside_320':36,'pilot_base':379,'pilot_proposed':504,'negative_controls_rejected':tests,'manifest':m['pilot']['proposed_sha256']},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
