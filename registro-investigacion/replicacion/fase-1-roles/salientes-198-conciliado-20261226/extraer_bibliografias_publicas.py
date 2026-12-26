from __future__ import annotations
import csv, hashlib, json, re, subprocess, unicodedata
from pathlib import Path

# Ajustar ambas rutas por argumentos; los textos extraídos se conservan localmente.
import argparse
ROOT = None
OUT = None
PDF = None

# Páginas físicas delimitadas mediante inspección visual de cada PDF.
SOURCES = [
    ('W3024064975','SRC-0235','SRC-0235_daniel-ifejika-speranza-2020.pdf',7,8,'autor-año'),
    ('W7239473325','SRC-0236','SRC-0236_keet-2022.pdf',9,10,'numerada'),
    ('W7239515272','SRC-0240','SRC-0240_tuzun-et-al-2025.pdf',13,14,'numerada'),
    ('W7239825939','SRC-0246','SRC-0246_sartor-et-al-2026.pdf',18,20,'autor-año'),
    ('W4391645829','SRC-0251','SRC-0251_beretta-2024.pdf',26,29,'autor-año'),
    ('W7239580970','SRC-0252','SRC-0252_toyoshima-massin-2025.pdf',11,13,'numerada'),
    ('W7239631131','SRC-0253','SRC-0253_aguiar-souza-2024.pdf',12,13,'numerada'),
    ('W7135599665','SRC-0255','SRC-0255_magagna-et-al-2024.pdf',12,14,'numerada'),
    ('W7239627625','SRC-0256','SRC-0256_emeruem-et-al-2022.pdf',12,13,'numerada'),
    ('W4414847913','SRC-0311','SRC-0311_audrito-collective-processes-2025.pdf',36,41,'clave'),
]

# Entradas autor-año comprobadas contra el orden alfabético visible. Las claves
# impiden tratar líneas de continuación de coautoría o editorial como registros.
AUTHOR_KEYS = {
 'SRC-0235':['Anand','Andoni','Arsenault','Bromley','Chimhowu','Chimhowu','Chironga','Choplin','Daniel','Deininger','Deininger','Delville','Ferraris','Ferraris','GEF','Holden','Holden','IFAD','Ifejika Speranza','Janowicz','Lavery','Lemel','Lemieux','Lemieux','Lengoiboni','Lowery','Mathieu','McCarthy','Nasarre-Aznar','Oprunenco','Reese','Reyna','Ribot','Ryan','Saad','Shin','Smith','Smith','Stanfield','Swan','Townsend','Trendov','UNCTAD','Vos','Walport','WBG'],
 'SRC-0246':['Ashley','Association for Standardization of Automation and Measuring Systems','Bench-Capon','Bhuiyan','Billi','Bommasani','Cappelli','Chi','Ciatto','Collenette','Committee','Dang','Department for Transport','Di Caro','Fabiano','Favarò','Feigenbaum','Fidelangeli','Francesconi','Garcez','Glimm','Guizzardi','Horner','Horrocks','Huang','Hubert','Hülsen','Janeček','Kautz','Keet','Kusano','Lai','Lamy','Leone','Lewis','Ma','Magesh','Manas','McNamara','Meng','Mistral','Nebot','NVIDIA','Poveda-Villalón','Provine','Regele','Richter','Rizaldi','Rodrigues','Sartor','Schmidt-Schauß','Shearer','Stardog Union','Sun','Ulbrich','United Nations','Van Engers','Vaswani','Widen','Wyner','Zhao','Zin'],
 'SRC-0251':['Andreouli','Beretta','Beretta','Beretta','Beretta','Borgo','Borgo','Borgo','Campenhoudt','Doerr','Doerr','Dörpinghaus','Gangemi','Gangemi','Guarino','Guizzardi','Guizzardi','Holmen','Marrou','Masolo','Mons','Pasin','Porello','Rowley','Sanfilippo','Searle','Teo','Wilkinson'],
}

def page_text(path: Path, page: int) -> str:
    return subprocess.check_output(['pdftotext','-f',str(page),'-l',str(page),'-raw',str(path),'-'],text=True)

def marker_pattern(style: str, src: str):
    if style == 'numerada':
        return re.compile(r'(?m)^\s*\[(\d+)\]\s+')
    if style == 'clave':
        return re.compile(r'(?m)^\s*\[([A-Z][A-Za-z0-9+ ]*\d{2,4}[a-z]?)\]\s+')
    if src == 'SRC-0235':
        return re.compile(r'(?m)^(?:[A-Z][\wÀ-ž.’\'-]{2,}(?:\s+[A-Z][\wÀ-ž.’\'-]+)*,\s+|(?:GEF|IFAD|UNCTAD|WBG)\s+\(\d{4}\))')
    if src == 'SRC-0246':
        return re.compile(r'(?m)^(?:[A-Z][\wÀ-ž.’\'-]*(?:-[A-Z][\wÀ-ž.’\'-]*)?(?:\s+[A-Z][\wÀ-ž.’\'-]+)*,\s+|(?:Association for Standardization of Automation and Measuring Systems|Department for Transport|Mistral|NVIDIA|Stardog Union|United Nations)\b)')
    if src == 'SRC-0251':
        return re.compile(r'(?m)^[A-Z][\wÀ-ž.’\'-]+,\s+')
    raise ValueError((style,src))

def clean_entry(s: str) -> str:
    s=s.replace('\f',' ')
    lines=[]
    for line in s.splitlines():
        z=' '.join(line.split())
        if not z or z.lower()=='references': continue
        if z.startswith(('Frontiers in Blockchain |','Frontiers in Artiﬁcial Intelligence','Frontiers in Artificial Intelligence')): continue
        if re.fullmatch(r'\d{1,3}',z): continue
        if z.startswith(('Daniel and Ifejika Speranza Blockchain for Documenting Land Rights','Sartor et al. 10.3389/frai.2026.1931148')): continue
        if re.fullmatch(r'Vol\. 21:4|G\. Audrito, R\. Casadei, F\. Damiani, G\. Torta, and M\. Viroli',z): continue
        lines.append(z)
    return ' '.join(lines)

def main():
    global ROOT, OUT, PDF
    ap=argparse.ArgumentParser()
    ap.add_argument('--raiz',required=True,type=Path)
    ap.add_argument('--salida',required=True,type=Path)
    args=ap.parse_args()
    ROOT=args.raiz; OUT=args.salida; PDF=ROOT/'ref/pub'
    rows=[]; manifest=[]
    with (ROOT/'02-bibliografia/fuentes.csv').open(encoding='utf-8-sig',newline='') as f:
        catalog={x['id']:x for x in csv.DictReader(f)}
    for wid,src,fn,first,last,style in SOURCES:
        path=PDF/fn
        raw=unicodedata.normalize('NFC','\f'.join(page_text(path,p).replace('\f','') for p in range(first,last+1)))
        # Poppler places the final two digits of several LMCS citation keys on
        # the next line; join only that bracket-internal line break.
        raw=re.sub(r'(?m)^\s*\[([A-Z][A-Z0-9+ ]*\+)\s*\n\s*(\d{2,4}[a-z]?)\]',r'[\1\2]',raw)
        # Start at the first bibliography heading; continuation headers are removed below.
        heading=re.search(r'(?im)^\s*references\s*$',raw)
        if not heading: raise AssertionError(f'no se localizó encabezado References: {src}')
        raw=raw[heading.end():]
        if src in AUTHOR_KEYS:
            # Match the first-author key even when Poppler joins it to a short
            # preceding line. Coauthors and wrapped publisher lines are excluded.
            keys=AUTHOR_KEYS[src]
            author_alt='|'.join(re.escape(k) for k in sorted(set(keys),key=len,reverse=True))
            if src=='SRC-0251':
                pat=re.compile(r'(?m)^(?P<author>'+author_alt+r')(?=,|\s+\()|^(?P<dash>–)\s+')
            else:
                pat=re.compile(r'(?m)^(?P<author>'+author_alt+r')(?=,|\s+\()')
            matches=list(pat.finditer(raw))
            observed=[m.group('author') for m in matches if m.groupdict().get('author')]
            if observed != keys:
                raise AssertionError(f'orden/autoría de límites distinto para {src}: {observed}')
        else:
            pat=marker_pattern(style,src)
            matches=list(pat.finditer(raw))
        if not matches: raise AssertionError('sin entradas '+src)
        for i,m in enumerate(matches):
            end=matches[i+1].start() if i+1<len(matches) else len(raw)
            block=clean_entry(raw[m.start():end])
            if src=='SRC-0235': block=re.split(r'\bConflict of interest\b',block,1)[0].strip()
            if src=='SRC-0311': block=re.split(r'\bThis work is licensed\b',block,1)[0].strip()
            # Leading header/footer fragments can precede a key on a continued page.
            if style in {'numerada','clave'}: key=m.group(1).strip()
            else: key=(m.groupdict().get('author') or '').strip()
            doi_vals=[]
            doi_block=re.sub(r'(?<=-)\s+(?=[A-Za-z0-9])','',block)
            for d in re.findall(r'(?i)10\.\d{4,9}/[^\s,;<>"\]]+',doi_block):
                d=d.rstrip(' .:)')
                if d not in doi_vals: doi_vals.append(d)
            doi_norm=[re.sub(r'(?i)^https?://(?:dx\.)?doi\.org/','',d).lower() for d in doi_vals]
            page=first+raw[:m.start()].count('\f')
            if style=='numerada': shown=key
            elif style=='clave': shown='['+key+']'
            else: shown=(m.groupdict().get('author') or 'Beretta (entrada con guion de continuidad)').strip()
            printed = ''
            if src=='SRC-0235': printed=str(page)
            elif src=='SRC-0246': printed=str(page)
            elif src=='SRC-0251': printed=str(page+72)
            elif src=='SRC-0311': printed='3:'+str(page)
            rows.append({'source_work_id':wid,'source_id':src,'ordinal':i+1,'citation_marker':shown,
                         'page_pdf_first':page,'printed_page':printed or 'sin paginación impresa recuperable',
                         'citation_text':block,'doi_literal':' | '.join(doi_vals),'doi_normalized':' | '.join(doi_norm),
                         'extraction_style':style,'boundary_review':'visual-range checked; parsed boundary'})
        meta=catalog[src]
        manifest.append({'source_work_id':wid,'source_id':src,'title':meta.get('title',''),
                         'authors':meta.get('authors',''),'year':meta.get('year',''),'doi':meta.get('doi',''),
                         'access_level_public_record':meta.get('access_level',''),
                         'file':'ref/pub/'+fn,'pdf_pages':[first,last],
                         'sha256':hashlib.sha256(path.read_bytes()).hexdigest(),'bytes':path.stat().st_size,
                         'entries':len(matches),'style':style})
    # Expected counts are from numbered printed locators or direct visual count of
    # the alphabetic reference starts, and are checked by the companion verifier.
    OUT.mkdir(exist_ok=True)
    with (OUT/'bibliografias-10-origenes.csv').open('w',encoding='utf-8',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0])); w.writeheader(); w.writerows(rows)
    (OUT/'manifest-bibliografias-10.json').write_text(json.dumps({'base':'26ddc1c0994ca30b9bcaedaebbaf01202df45b04','sources':manifest},ensure_ascii=False,indent=2)+'\n',encoding='utf-8')
    expected={'SRC-0235':46,'SRC-0236':34,'SRC-0240':43,'SRC-0246':62,'SRC-0251':31,
              'SRC-0252':53,'SRC-0253':28,'SRC-0255':24,'SRC-0256':23,'SRC-0311':79}
    assert {x['source_id']:x['entries'] for x in manifest}==expected
    assert len(rows)==423
    print('entries',len(rows))
    for x in manifest: print(x['source_id'],x['entries'])

if __name__=='__main__': main()
