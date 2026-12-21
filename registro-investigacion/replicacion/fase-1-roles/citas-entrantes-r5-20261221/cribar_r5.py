#!/usr/bin/env python3
"""Cribado titular reproducible para las 15 semillas autorizadas; conserva cada arista."""
import csv, json, re
from pathlib import Path
ROOT=Path(__file__).resolve().parent
IDS=['W1577370705','W2213201536','W2019546779','W2130485792','W2171475148','W4387492937','W4400020954','W4385073874','W4311858218','W4405376743','W7140189198','W4319881075','W3199651620','W2145906432','W2160536524']
CUES=re.compile(r'\b(role|roles|party|parties|organization|organizational|organisation|agent|collective|stakeholder|relationship|relational|identity|social|commitment|participation|collaboration|group|business|enterprise|capabilit\w*|disposition|actor|legal person|conceptual model|conceptual modell?ing)\b',re.I)
PRIOR=ROOT.parent

def prior_ids():
    out=set()
    for pkg in PRIOR.glob('citas-entrantes-r[1-4]-*'):
        for f in pkg.rglob('*'):
            if not f.is_file(): continue
            if f.suffix=='.jsonl':
                for line in f.read_text(encoding='utf-8').splitlines():
                    try: d=json.loads(line)
                    except: continue
                    for key in ('citing_work','seed_id','openalex_id'):
                        v=d.get(key)
                        if isinstance(v,dict): v=v.get('openalex_id')
                        if isinstance(v,str) and re.fullmatch(r'W\d+',v): out.add(v)
            elif f.suffix=='.csv':
                try:
                    for row in csv.DictReader(f.open(encoding='utf-8-sig')):
                        for k,v in row.items():
                            if k and ('id' in k.lower()) and v and re.fullmatch(r'W\d+',v.strip()): out.add(v.strip())
                except Exception: pass
    return out

def main():
    prior=prior_ids(); rows=[]
    for seed in IDS:
        pages=sorted(ROOT.joinpath('datos').glob(seed+'-p*.json'),key=lambda p:int(re.search(r'-p(\d+)',p.name).group(1)))
        for path in pages:
            d=json.loads(path.read_text(encoding='utf-8'))
            for n,x in enumerate(d.get('results',[]),1):
                title=x.get('title','').strip(); ident=x.get('citing_openalex_id',''); doi=(x.get('doi') or '').lower().removeprefix('https://doi.org/').removeprefix('http://doi.org/').strip()
                if ident in prior: decision='D'; reason='ID OpenAlex exacto ya aparece en R1–R4; se conserva esta arista sin sumar obra nueva.'
                elif re.search(r'\brole of (ontolog\w*|interoperability|abstractions)\b',title,re.I) and not re.search(r'party|organization|agent|social role|business role',title,re.I): decision='E1'; reason='El objeto del título es la función de un artefacto/concepto; no hace visible un mecanismo transferible de party, identidad, rol o relación organizacional.'
                elif CUES.search(title): decision='P'; reason='El título deja visible un mecanismo potencialmente comparable de parties/roles/organización/identidad/relación o modelado; candidato titular, pendiente de resumen/texto y no inclusión.'
                else: decision='E1'; reason='El título nombra otro objeto y no hace visible mecanismo transferible de party, identidad, rol, relación organizacional o participación; decisión titular, revisable con evidencia adicional.'
                rows.append([seed,d['page'],n,ident,doi,title,x.get('publication_year') or '',(x.get('authors') or [''])[0],decision,reason])
    out=ROOT/'cribado-r5.csv'
    with out.open('w',newline='',encoding='utf-8') as f:
        w=csv.writer(f,lineterminator='\n');w.writerow(['semilla_id','pagina','ordinal','citante_id','doi_normalizado','titulo','anio','autor_inicial','decision_titular','motivo']);w.writerows(rows)
    counts={k:sum(r[8]==k for r in rows) for k in ('D','P','E1')}
    summary={'seed_count':len(IDS),'seed_ids':IDS,'appearances':len(rows),'unique_citing_ids':len(set(r[3] for r in rows)),'directed_edges':len(set((r[0],r[3]) for r in rows)),'decisions':counts,'eligible_confirmed':0,'candidate_ids':len({r[3] for r in rows if r[8]=='P'}),'pages':len(list((ROOT/'datos').glob('W*-p*.json')))}
    (ROOT/'resumen-r5.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2)+'\n')
    print(json.dumps(summary,ensure_ascii=False))
if __name__=='__main__': main()
