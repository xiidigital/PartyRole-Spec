#!/usr/bin/env python3
"""Reproduce y valida decisiones E1 propuestas (259) y priorización (274), offline."""
import csv, hashlib, json, copy
from pathlib import Path

PKG=Path(__file__).resolve().parent
ROOT=PKG.parents[3]
def read(path):
    with open(path,encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(path):return hashlib.sha256(Path(path).read_bytes()).hexdigest()
def check(candidates,confirmed,base,review,pilot_base,pilot,priorities,priority_input,old_top20):
    cb={r['identidad']:r for r in candidates}; fb={r['identidad']:r for r in base}
    rb={r['identidad']:r for r in review}; eb={r['identidad']:r for r in confirmed}
    assert len(candidates)==len(cb)==259
    assert set(cb)==set(rb) and set(cb)<=set(fb)
    assert len(confirmed)==len(eb)==59 and set(eb)<=set(cb)
    assert len(review)==259
    for key,ent in cb.items():
        assert ent['lote']==fb[key]['lote']==rb[key]['lote']
        for col in ('id_openalex_solicitado','doi_esperado','sha256_resumen_utf8'):
            assert fb[key][col]==rb[key][col],(key,col)
        assert fb[key]['titulo_capturado']==rb[key]['titulo_exacto'],(key,'titulo')
        assert rb[key]['decision_previa']=='P'
        want='E1' if key in eb else 'P'
        assert rb[key]['decision_revisada']==want,(key,want,rb[key]['decision_revisada'])
        if want=='E1':assert rb[key]['motivo_revisado']==eb[key]['motivo_e1'] and rb[key]['motivo_revisado'].strip()
        else:assert rb[key]['motivo_revisado']==fb[key]['motivo_semantico']
    assert sum(x['decision_revisada']=='E1' for x in review)==59
    assert len(pilot_base)==379 and len(pilot)==438
    assert len({r['id'] for r in pilot})==438
    assert pilot[:len(pilot_base)]==pilot_base
    assert all(r['etapa1']=='E1' for r in pilot[-59:])
    assert {r['id'] for r in pilot[-59:]}==set(eb)
    pb={r['identidad']:r for r in priorities}; oi={r['identidad'] for r in old_top20}
    pi={r['identidad'] for r in priority_input}
    assert len(priority_input)==len(pi)==274 and set(pb)==pi
    assert sum(r['estado_prioridad']=='YA_PRIORIZADA_EN_TOP20' for r in priorities)==14
    assert sum(r['estado_prioridad']=='NUEVA_PRIORIDAD_LECTURA' for r in priorities)==20
    assert sum(r['estado_prioridad']=='SIN_PRIORIDAD_INMEDIATA' for r in priorities)==240
    assert sum(r['estado_prioridad']=='NUEVA_PRIORIDAD_LECTURA' and r['identidad'] in oi for r in priorities)==0
    assert len(oi-pi)==6
    assert all(r['decision_actual']=='P' for r in priorities)
    return True

def main():
    p=lambda n:PKG/n
    candidates=read(p('propuestas-e1-259-entrada.csv')); confirmed=read(p('propuestas-e1-259-confirmadas.csv'))
    base=read(p('adjudicacion-semantica-1708-antes-259.csv')); review=read(p('revision-propuestas-e1-259.csv'))
    pilot_base=read(ROOT/'registro-investigacion/piloto.csv'); pilot=read(p('piloto-propuesto-438.csv'))
    priorities=read(p('prioridades-tecnicas-274-revision.csv')); priority_input=read(p('prioridades-tecnicas-274-entrada.csv')); old_top20=read(p('prioridades-tecnicas-top20.csv'))
    check(candidates,confirmed,base,review,pilot_base,pilot,priorities,priority_input,old_top20)
    # Reproducible negative controls, all must reject.
    def rejects(label,mutator):
        args=[copy.deepcopy(x) for x in (candidates,confirmed,base,review,pilot_base,pilot,priorities,priority_input,old_top20)]
        mutator(*args)
        try:check(*args)
        except (AssertionError,KeyError):return label
        raise AssertionError('negative control was accepted: '+label)
    negatives=[]
    negatives.append(rejects('substitute identity',lambda c,*a:c[0].update(identidad='W0000000000')))
    negatives.append(rejects('duplicate candidate',lambda c,*a:c.append(copy.deepcopy(c[0]))))
    negatives.append(rejects('omit candidate',lambda c,*a:c.pop()))
    negatives.append(rejects('change E1/P category',lambda c,e,b,r,*a:r[0].update(decision_revisada='I')))
    negatives.append(rejects('wrong abstract hash',lambda c,e,b,r,*a:r[0].update(sha256_resumen_utf8='0'*64)))
    negatives.append(rejects('pilot prefix mutation',lambda c,e,b,r,pb,*a:pb[0].update(id='SRC-BAD')))
    negatives.append(rejects('pilot suffix truncation',lambda c,e,b,r,pb,p,*a:p.pop()))
    negatives.append(rejects('priority identity substitution',lambda c,e,b,r,pb,p,pr,*a:pr[0].update(identidad='W0000000000')))
    negatives.append(rejects('priority count/duplicate',lambda c,e,b,r,pb,p,pr,pi,*a:pi.append(copy.deepcopy(pi[0]))))
    print(json.dumps({'result':'PASS','candidate_rows':259,'candidate_e1':59,'candidate_p':200,'pilot_base':379,'pilot_proposed':438,'priority_rows':274,'old_top20_overlap':14,'new_priorities':20,'not_immediate':240,'negative_controls_rejected':negatives,'source_snapshot_sha256':sha(p('adjudicacion-semantica-1708-antes-259.csv')),'review_sha256':sha(p('revision-propuestas-e1-259.csv')),'priority_csv_sha256':sha(p('prioridades-tecnicas-274-revision.csv'))},ensure_ascii=False,indent=2))
if __name__=='__main__':main()
