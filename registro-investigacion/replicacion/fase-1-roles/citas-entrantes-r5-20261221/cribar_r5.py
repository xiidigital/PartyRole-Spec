#!/usr/bin/env python3
"""Cribado titular reproducible para las 15 semillas autorizadas; conserva cada arista."""
import csv, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
IDS=['W1577370705','W2213201536','W2019546779','W2130485792','W2171475148','W4387492937','W4400020954','W4385073874','W4311858218','W4405376743','W7140189198','W4319881075','W3199651620','W2145906432','W2160536524']
CUES=re.compile(r'\b(role|roles|party|parties|organization|organizational|organisation|agent|collective|stakeholder|relationship|relational|identity|social|commitment|participation|collaboration|group|business|enterprise|capabilit\w*|disposition|actor|legal person|conceptual model|conceptual modell?ing)\b',re.I)
PRIOR=ROOT.parent

def prior_ids():
    cross=ROOT/'cruce-r5-r1-r4.csv'
    if not cross.exists(): return set()
    with cross.open(encoding='utf-8') as f:
        return {r['citante_id'] for r in csv.DictReader(f) if r.get('id_match_previos')}

def main():
    prior=prior_ids(); rows=[]
    for seed in IDS:
        pages=sorted(ROOT.joinpath('datos').glob(seed+'-p*.json'),key=lambda p:int(re.search(r'-p(\d+)',p.name).group(1)))
        for path in pages:
            d=json.loads(path.read_text(encoding='utf-8'))
            for n,x in enumerate(d.get('results',[]),1):
                title=x.get('title','').strip(); ident=x.get('citing_openalex_id',''); doi=(x.get('doi') or '').lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/').strip()
                if ident in prior: decision='D'; reason='ID OpenAlex exacto ya aparece en R1–R4; se conserva esta arista sin sumar obra nueva.'
                else: decision='P'; reason='Se conserva como candidata provisional en el rastreo de citas; el título por sí solo no sustenta exclusión ni confirma elegibilidad. Requiere revisión editorial de título/resumen/texto.'
                rows.append([seed,d['page'],n,ident,doi,title,x.get('publication_year') or '',(x.get('authors') or [''])[0],decision,reason])
    out=ROOT/'cribado-r5.csv'
    with out.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['semilla_id','pagina','ordinal','citante_id','doi_normalizado','titulo','anio','autor_inicial','decision_titular','motivo']);w.writerows(rows)
    counts={k:sum(r[8]==k for r in rows) for k in ('D','P','E1')}
    summary={'seed_count':len(IDS),'seed_ids':IDS,'appearances':len(rows),'unique_citing_ids':len(set(r[3] for r in rows)),'directed_edges':len(set((r[0],r[3]) for r in rows)),'decisions':counts,'eligible_confirmed':0,'candidate_ids':len({r[3] for r in rows if r[8]=='P'}),'pages':len(list((ROOT/'datos').glob('W*-p*.json')))}
    (ROOT/'resumen-r5.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__': main()
