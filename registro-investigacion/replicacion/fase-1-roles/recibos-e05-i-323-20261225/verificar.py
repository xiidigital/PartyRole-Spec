#!/usr/bin/env python3
from __future__ import annotations
import argparse, csv, hashlib, json, subprocess
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

PACKAGE=Path(__file__).resolve().parent
EXPECTED={
 'W7235365858':('W7235365858','SRC-0263','10.48550/arxiv.2611.18952','I'),
 'W4400932824':('W4400932824','SRC-0264','','I'),
 'W3029173285':('SRC-097','SRC-0265','10.11591/ijeecs.v12.i3.pp1394-1400','I'),
}
SELECT='id,doi,title,publication_year,authorships'

def require(ok: bool, message: str) -> None:
    if not ok: raise ValueError(message)

def read_json(path: Path): return json.loads(path.read_text(encoding='utf-8'))
def rows(path: Path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def sha(data: bytes): return hashlib.sha256(data).hexdigest()

def verify(repo: Path, package: Path) -> dict:
    m=read_json(package/'manifest.json'); ledger=read_json(package/'ledger.json')
    require(m['base_main']=='d35184fde97598ca0259fa60a6277dba67576df3','Base main no coincide con #323 integrado.')
    base=m['base_main']
    pilot=subprocess.check_output(['git','show',f'{base}:registro-investigacion/piloto.csv'],cwd=repo)
    pilot_rows=list(csv.DictReader(pilot.decode('utf-8-sig').splitlines()))
    require(len(pilot_rows)==662,'El piloto base cambió de filas.')
    require(sum(r.get('etapa2')=='I' for r in pilot_rows)==158,'El total de I de etapa 2 no coincide con #323.')
    decision_path='registro-investigacion/replicacion/fase-1-roles/matriz-e05-w7235365858-20261225/dictamenes.csv'
    decisions=list(csv.DictReader(subprocess.check_output(['git','show',f'{base}:{decision_path}'],cwd=repo).decode('utf-8-sig').splitlines()))
    decision_map={r['openalex_id']:r for r in decisions if r.get('decision')=='I' and r.get('openalex_id')}
    for wid,(identity,source_id,doi,decision) in EXPECTED.items():
        r=decision_map.get(wid)
        require(r is not None, f'No existe dictamen I integrado para {wid}.')
        require((r['identidad'],r['source_id'],r['doi'],r['decision'])==(identity,source_id,doi,decision),f'Cruce de fuente/ID/DOI alterado para {wid}.')
    entries=ledger.get('identities',[])
    require(len(entries)==3 and {x.get('seed_id') for x in entries}==set(EXPECTED),'Las tres semillas no son el conjunto exacto esperado.')
    details={x['openalex_id']:x for x in m.get('receipts',[])}
    require(set(details)==set(EXPECTED),'El manifiesto no tiene exactamente las tres semillas.')
    pair_rows=rows(package/'pares-entrantes.csv')
    expected_pairs=[]
    for wid,(identity,source_id,doi,_) in EXPECTED.items():
        item=next(x for x in entries if x['seed_id']==wid)
        detail=details[wid]
        require((detail['identity'],detail['source_id'],detail['doi'])==(identity,source_id,doi),f'Identidad exacta del manifiesto alterada para {wid}.')
        require(item.get('status')=='complete' and item.get('terminal') is True,'La serie no está terminal.')
        require(item.get('filter')==f'cites:{wid},to_publication_date:2026-12-12' and item.get('per_page')==100 and item.get('select')==SELECT,'Filtro, corte o campos cambiaron.')
        require(item.get('total_declared')==detail.get('total_declared'),'Conteo declarado no coincide con manifiesto.')
        pages=item.get('pages',[]); require(pages and len(pages)==len(detail.get('pages',[])),'Páginas incompletas.')
        next_cursor='*'
        for idx,(page,pdetail) in enumerate(zip(pages,detail['pages']),1):
            require(page.get('page')==idx and page.get('cursor_used')==next_cursor,'Secuencia de páginas/cursor inválida.')
            require(pdetail.get('page')==idx,'Número de página del manifiesto inválido.')
            # El ledger de transporte conserva metadatos de respuesta; la ruta del
            # archivo bruto vive en el manifiesto. No inferirla del ledger.
            raw_rel=pdetail.get('raw_file','')
            rel=Path(raw_rel)
            require(not rel.is_absolute() and '..' not in rel.parts,'Ruta raw fuera del paquete.')
            raw_path=package/rel; raw=raw_path.read_bytes()
            require(len(raw)==page.get('bytes')==pdetail.get('bytes'),'Tamaño bruto alterado.')
            require(sha(raw)==page.get('sha256')==pdetail.get('sha256'),'SHA-256 bruto alterado.')
            require(page.get('http_status')==200 and pdetail.get('http_status')==200,'Respuesta no HTTP 200.')
            require(page.get('count')==pdetail.get('count') and page.get('next_cursor')==pdetail.get('next_cursor'),'Ledger/manifiesto difieren en conteo o cursor.')
            require(page.get('cursor_used')==pdetail.get('cursor_used'),'Ledger/manifiesto difieren en cursor solicitado.')
            require(page.get('request_url_without_credentials')==pdetail.get('request_url_without_credentials'),'Ledger/manifiesto difieren en URL de consulta.')
            u=urlsplit(page.get('request_url_without_credentials',''))
            q=parse_qs(u.query,keep_blank_values=True)
            require(u.scheme=='https' and u.netloc=='api.openalex.org' and u.path=='/works','Host/ruta de solicitud alterados.')
            require('api_key' not in q and 'mailto' not in q,'La URL contiene credenciales o contacto.')
            require(q.get('filter')==[item['filter']] and q.get('per_page')==['100'] and q.get('cursor')==[page['cursor_used']] and q.get('select')==[SELECT],'URL no coincide con ledger.')
            payload=json.loads(raw); meta=payload.get('meta') or {}; results=payload.get('results') or []
            require(meta.get('count')==page.get('count')==pdetail.get('count'),'Conteo bruto no coincide.')
            require(meta.get('per_page')==100 and len(results)==page.get('results'),'Respuesta/cantidad por página incorrecta.')
            require(meta.get('next_cursor')==page.get('next_cursor')==pdetail.get('next_cursor'),'Cursor bruto no coincide.')
            for pos,r in enumerate(results,1):
                expected_pairs.append({'seed_openalex_id':wid,'seed_identity':identity,'seed_source_id':source_id,'seed_doi':doi,'citing_openalex_id':(r.get('id') or '').rsplit('/',1)[-1],'citing_doi':(r.get('doi') or '').removeprefix('https://doi.org/'),'citing_title':r.get('title') or r.get('display_name') or '','citing_year':str(r.get('publication_year') or ''),'page':str(idx),'position':str(pos),'raw_file':raw_rel})
            next_cursor=meta.get('next_cursor')
            if idx<len(pages): require(next_cursor,'Nonterminal page is missing its next cursor.')
            else: require(next_cursor is None and item['terminal'] is True,'La última página no es terminal.')
        if wid=='W7235365858': require(item.get('total_declared')==0 and sum(p.get('results',0) for p in pages)==0,'El cero terminal de W723 cambió.')
    fields=['seed_openalex_id','seed_identity','seed_source_id','seed_doi','citing_openalex_id','citing_doi','citing_title','citing_year','page','position','raw_file']
    normalized=[{k:r.get(k,'') for k in fields} for r in pair_rows]
    require(normalized==expected_pairs,'CSV de pares no reconstruye exactamente las respuestas brutas.')
    keys=[(r['seed_openalex_id'],r['citing_openalex_id']) for r in normalized]
    require(len(keys)==len(set(keys)),'Par dirigido duplicado.')
    totals=m['totals']
    require(totals['target_series']==3 and totals['terminal_series']==3 and totals['declared_citing_works']==9 and totals['pair_rows']==9 and totals['distinct_directed_pairs']==9,'Totales del manifiesto incorrectos.')
    require(totals['distinct_citing_openalex_ids']==len({r['citing_openalex_id'] for r in normalized}),'Conteo de citantes distintos incorrecto.')
    cov=m['coverage_projection']
    require(cov['prior_cut_terminal']==153 and cov['prior_cut_denominator']==154 and cov['new_terminal_series']==3 and cov['new_inclusions_after_323']==4 and cov['denominator_after_323']==158 and cov['terminal_series_after_new_receipts']==156,'Proyección de cobertura incorrecta.')
    require(set(cov['pending_after'])=={'ECGI (sin W exacto)','SRC-S-0285 (sin W exacto; no se trató como cero)'},'Pendientes de cobertura cambiaron.')
    return {'terminal_series':3,'results':9,'directed_pairs':len(keys),'distinct_citing_works':len({r['citing_openalex_id'] for r in normalized}),'coverage':'156/158','pilot_rows':662,'stage2_I':158}

def self_test(repo: Path, package: Path) -> int:
    baseline=verify(repo,package)
    m=read_json(package/'manifest.json'); led=read_json(package/'ledger.json'); pairs=rows(package/'pares-entrantes.csv')
    def rejects(mutator):
        mm=json.loads(json.dumps(m)); ll=json.loads(json.dumps(led)); pp=[dict(x) for x in pairs]
        mutator(mm,ll,pp)
        # Materialize mutated JSON/CSV only in a disposable temp directory.
        import tempfile, shutil
        with tempfile.TemporaryDirectory(prefix='.receipt-verify-',dir=package.parent) as td:
            q=Path(td); shutil.copytree(package,q/'pkg',dirs_exist_ok=True)
            (q/'pkg'/'manifest.json').write_text(json.dumps(mm),encoding='utf-8')
            (q/'pkg'/'ledger.json').write_text(json.dumps(ll),encoding='utf-8')
            with (q/'pkg'/'pares-entrantes.csv').open('w',newline='',encoding='utf-8') as f:
                w=csv.DictWriter(f,fieldnames=list(pp[0]) if pp else ['seed_openalex_id']); w.writeheader(); w.writerows(pp)
            try: verify(repo,q/'pkg')
            except (ValueError,KeyError,FileNotFoundError,IndexError): return
            raise AssertionError('Una mutación inválida fue aceptada.')
    rejects(lambda m,l,p: l['identities'][0].update(seed_id='W0000000000'))
    rejects(lambda m,l,p: l['identities'][0]['pages'][0].update(sha256='0'*64))
    rejects(lambda m,l,p: p.pop())
    rejects(lambda m,l,p: l['identities'][0].update(terminal=False))
    rejects(lambda m,l,p: m['receipts'][1]['pages'][0].update(raw_file='raw/W7235365858-p001.json'))
    rejects(lambda m,l,p: p[0].update(citing_openalex_id='W0000000000'))
    rejects(lambda m,l,p: m['receipts'][0]['pages'][0].update(request_url_without_credentials='https://api.openalex.org/works'))
    return 7

def main():
    ap=argparse.ArgumentParser(); ap.add_argument('--repo',type=Path,required=True); ap.add_argument('--self-test',action='store_true'); args=ap.parse_args()
    result=verify(args.repo.resolve(),PACKAGE)
    if args.self_test: result['negative_controls']=self_test(args.repo.resolve(),PACKAGE)
    else: result['negative_controls']=0
    result['ok']=True
    print(json.dumps(result,ensure_ascii=False,sort_keys=True))
if __name__=='__main__': main()
