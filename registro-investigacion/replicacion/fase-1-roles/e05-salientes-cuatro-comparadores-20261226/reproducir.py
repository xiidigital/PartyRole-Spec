#!/usr/bin/env python3
"""Extrae localizadores bibliográficos sin conservar ni emitir texto de referencia.

Uso: python reproducir.py --source-zip /ruta/PartyRole-textos.zip --repo-root /ruta/PartyRole-Spec --inventario /ruta/inventario-pd-1969.csv --cruce364 /ruta/cruce-364.csv --out /ruta/salida.csv
Requiere Python 3 y pdftotext. Los PDF se leen desde el ZIP y se escriben solo en un temporal.
"""
from __future__ import annotations
import argparse, csv, hashlib, io, re, subprocess, tempfile, zipfile, unicodedata
from pathlib import Path

EXPECTED_ZIP = '46e168a292c67a824ad7a0e09cf38bf8d5076257c499dd0b50d773ad4ee031b5'
EXPECTED_TARGETS = {
 'fuentes.csv':'d5403c7d8f29cd473818f85781b0ce31503a1ccd6379756074aaefec3270eb20',
 'inventario-pd-1969.csv':'e47017a95adc46ee23f5954470a4f54efb2a1d0e2aa43d23cd07a35e251a0ded',
 'cruce-364.csv':'b1f14b0125cc7f53463a336bfff76b0d855a1f19c7863e85fa3bcbe7a400490b',
}
SOURCES = {
 'SRC-0011': ('ref/priv/pdf/SRC-0011_steimann-2007.pdf','39f55a472bf289247f825eb42c4f60cf36442afd531bc011181e9b381a0510bd',15,'autor'),
 'SRC-0013': ('ref/priv/pdf/SRC-0013_almeida-et-al-2009.pdf','47b10d596741d683d84f388626de891167e83ceb19358b579e3ce817218c33ac',39,'numero'),
 'SRC-0014': ('ref/priv/pdf/SRC-0014_toyoshima-2018.pdf','64cf9e8085fbaffe7db82b8a8cfb7b847056fd2ad7805c69fea8572bde3ddfc5',12,'corchete'),
}
EXPECTED_COUNTS = {'SRC-0011':21,'SRC-0013':36,'SRC-0014':44}
SOURCE_W = {'SRC-0011':'W2098162728','SRC-0013':'W2166117557','SRC-0014':'W3003503245'}

def sha(b: bytes) -> str: return hashlib.sha256(b).hexdigest()
def norm(s: str) -> str:
    s=unicodedata.normalize('NFKD',s).encode('ascii','ignore').decode().lower()
    return re.sub(r'[^a-z0-9]+','',s)
def doi_norm(s: str) -> str:
    s=s.lower().strip()
    s=re.sub(r'^https?://(dx\.)?doi\.org/','',s)
    s=re.sub(r'^doi\s*:\s*','',s)
    return re.sub(r'\s+','',s).rstrip('.,;:')
def rows(path: Path):
    with path.open(encoding='utf-8-sig',newline='') as f: return list(csv.DictReader(f))
def page_text(pdf: Path, page: int) -> str:
    return subprocess.check_output(['pdftotext','-f',str(page),'-l',str(page),'-layout',str(pdf),'-'],text=True,errors='replace')
def start_match(line: str, mode: str):
    if mode=='numero': return re.match(r'^\s*(\d{1,2})\.\s+',line)
    if mode=='corchete': return re.match(r'^\s*\[(\d{1,2})\]\s+',line)
    return re.match(r'^\s*[A-ZÀ-ÖØ-Þ][^\n]{1,130}\(\d{4}\)\.',line)
def extract_refs(pdf: Path, sid: str, mode: str):
    pages=15 if sid=='SRC-0011' else (39 if sid=='SRC-0013' else 12)
    ref_start={'SRC-0011':15,'SRC-0013':37,'SRC-0014':11}[sid]
    ref_end={'SRC-0011':15,'SRC-0013':39,'SRC-0014':12}[sid]
    out=[]; cur=None
    for p in range(ref_start,ref_end+1):
        text=page_text(pdf,p)
        for line in text.splitlines():
            if re.match(r'^\s*(?:References|Bibliography)\s*$',line,re.I): continue
            m=start_match(line,mode)
            if m:
                if cur: out.append(cur)
                n=int(m.group(1)) if mode!='autor' else len(out)+1
                cur={'ordinal':n,'page':p,'block':line.strip()}
            elif cur and line.strip():
                # Avoid absorbing page furniture after the final bibliography entry.
                if re.fullmatch(r'\s*\d{1,3}\s*',line): continue
                cur['block'] += ' ' + line.strip()
    if cur: out.append(cur)
    return out

def load_targets(repo: Path, inv: Path, cross: Path):
    cat=rows(repo/'02-bibliografia/fuentes.csv')
    invrows=rows(inv); crossrows=rows(cross)
    doi_map={}; id_map={}
    for origin, rs in [('catalogo',cat),('inventario1969',invrows),('cruce364',crossrows)]:
        for r in rs:
            for k in ('doi','destino_doi'):
                v=(r.get(k) or '').strip()
                if v: doi_map.setdefault(doi_norm(v),[]).append((origin,r))
            for k in ('id','identidad','id_openalex','openalex_id','destino_ids'):
                v=(r.get(k) or '').strip()
                for wid in re.findall(r'W\d+',v): id_map.setdefault(wid,[]).append((origin,r))
    return cat,invrows,crossrows,doi_map,id_map

def target_label(origin,r):
    return (r.get('id') or r.get('identidad') or r.get('id_openalex') or r.get('openalex_id') or r.get('destino_ids') or '').strip()

def match_ref(ref, cat, invrows, crossrows, doi_map, id_map):
    block=ref['block']
    # Join a DOI broken by a printed line wrap after a hyphen, retaining the visible break separately.
    joined=re.sub(r'(?<=-)\s+','',block)
    doi_matches=[]
    for d in re.findall(r'10\.\d{4,9}/[A-Za-z0-9./()_-]+',joined,re.I):
        dn=doi_norm(d)
        if dn in doi_map:
            doi_matches.extend((dn,o,r) for o,r in doi_map[dn])
    explicit_w=set(re.findall(r'\bW\d{3,}\b',block))
    key_matches=[]
    for w in sorted(explicit_w):
        key_matches.extend((w,o,r) for o,r in id_map.get(w,[]))
    tuple_matches=[]
    bn=norm(block)
    for r in cat:
        title=(r.get('title') or '').strip(); author=(r.get('authors') or '').split(';')[0].strip(); year=(r.get('year') or '').strip()
        # Require complete title, first-author surname and exact year in the extracted entry.
        surname=author.split()[-1] if author else ''
        if title and surname and year and norm(title) in bn and norm(surname) in bn and re.search(r'(?<!\d)'+re.escape(year)+r'(?!\d)',block):
            tuple_matches.append(('catalogo',r))
    exact=[]
    for dn,o,r in doi_matches: exact.append((o,target_label(o,r),'doi:'+dn))
    for w,o,r in key_matches: exact.append((o,w,'openalex_id:'+w))
    for o,r in tuple_matches:
        label=target_label(o,r)
        exact.append((o,label,'tupla_catalogo:'+label))
        catalog_doi=doi_norm(r.get('doi') or '')
        if catalog_doi:
            for origin2,r2 in doi_map.get(catalog_doi,[]):
                if origin2=='catalogo': continue
                wlabel=target_label(origin2,r2)
                if wlabel: exact.append((origin2,wlabel,'catalog_doi_bridge:'+catalog_doi))
    # Deterministic unique triples; do not count repeated representations as distinct works.
    seen=[]
    for x in exact:
        if x not in seen: seen.append(x)
    # Join a printed line wrap after a hyphen. Keep only the DOI token, never
    # surrounding citation prose, in the output.
    doi_tokens=re.findall(r'10\.\d{4,9}/[A-Za-z0-9./()_-]+',joined,re.I)
    normalized_set={doi_norm(d) for d in doi_tokens if doi_norm(d)}
    literal=' | '.join(sorted(normalized_set))
    normalized=' | '.join(sorted(normalized_set))
    return literal,normalized,seen

def main():
    ap=argparse.ArgumentParser()
    ap.add_argument('--source-zip',required=True,type=Path); ap.add_argument('--repo-root',required=True,type=Path)
    ap.add_argument('--inventario',required=True,type=Path); ap.add_argument('--cruce364',required=True,type=Path)
    ap.add_argument('--out',required=True,type=Path)
    a=ap.parse_args(); zb=a.source_zip.read_bytes()
    if sha(zb)!=EXPECTED_ZIP: raise SystemExit('ERROR: SHA del ZIP privado de origen no coincide')
    target_paths=[a.repo_root/'02-bibliografia/fuentes.csv',a.inventario,a.cruce364]
    for path in target_paths:
        expected=EXPECTED_TARGETS[path.name]
        if sha(path.read_bytes())!=expected: raise SystemExit(f'ERROR: huella del insumo de cotejo no coincide: {path.name}')
    cat,invrows,crossrows,doi_map,id_map=load_targets(a.repo_root,a.inventario,a.cruce364)
    out=[]
    with zipfile.ZipFile(io.BytesIO(zb)) as z, tempfile.TemporaryDirectory(prefix='partyrole-bib-') as td:
        for sid,(member,expected,pages,mode) in SOURCES.items():
            b=z.read(member)
            if sha(b)!=expected: raise SystemExit(f'ERROR: SHA de {sid} no coincide')
            pdf=Path(td)/(sid+'.pdf'); pdf.write_bytes(b)
            info=subprocess.check_output(['pdfinfo',str(pdf)],text=True)
            if not re.search(r'(?m)^Pages:\s+'+str(pages)+r'\s*$',info): raise SystemExit(f'ERROR: páginas inesperadas en {sid}')
            refs=extract_refs(pdf,sid,mode)
            if len(refs)!=EXPECTED_COUNTS[sid]: raise SystemExit(f'ERROR: {sid}: conteo {len(refs)}, esperado {EXPECTED_COUNTS[sid]}')
            if [x['ordinal'] for x in refs]!=list(range(1,EXPECTED_COUNTS[sid]+1)): raise SystemExit(f'ERROR: ordinales no contiguos en {sid}')
            for ref in refs:
                lit,dnorm,mm=match_ref(ref,cat,invrows,crossrows,doi_map,id_map)
                out.append({'origen_src':sid,'origen_w_control':SOURCE_W[sid],'ordinal_bibliografia':ref['ordinal'],'pagina_pdf':ref['page'],'doi_literal_impreso':lit,'doi_normalizado':dnorm,'ids_w_explicitos':';'.join(sorted(re.findall(r'\bW\d{3,}\b',ref['block']))),'coincidencias_exactas':';'.join(f'{o}:{label}:{basis}' for o,label,basis in mm),'base_de_coincidencia':';'.join(sorted({x[2].split(':',1)[0] for x in mm})),'estado':'COINCIDENCIA_EXACTA' if mm else 'SIN_COINCIDENCIA_EXACTA_EN_CAMPOS_DISPONIBLES'})
    if len(out)!=101: raise SystemExit(f'ERROR: total {len(out)}; esperado 101')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with a.out.open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
    print(f'OK filas={len(out)} por_origen='+','.join(f'{k}:{sum(x["origen_src"]==k for x in out)}' for k in SOURCES))
    print('coincidencias_exactas_apariciones='+str(sum(bool(x['coincidencias_exactas']) for x in out)))
    print('w_destinos_encontrados='+','.join(sorted({wid for x in out for wid in re.findall(r'W\d+',x['coincidencias_exactas'])})))
if __name__=='__main__': main()
