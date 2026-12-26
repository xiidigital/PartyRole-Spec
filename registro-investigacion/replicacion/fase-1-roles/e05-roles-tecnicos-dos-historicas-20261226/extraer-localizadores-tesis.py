#!/usr/bin/env python3
"""Localizadores bibliográficos de las diez listas del texto, sin copiar capítulos."""
import argparse,csv,re,subprocess
from pathlib import Path
RANGES=[(21,21),(49,56),(67,71),(85,90),(108,112),(124,128),(199,203),(238,240),(255,257),(301,306)]
def extract(pdf):
 pages=subprocess.check_output(['pdftotext','-raw',str(pdf),'-'],text=True).split('\f')
 out=[]
 for j,(start,end) in enumerate(RANGES,1):
  block=''
  for n in range(start,end+1):
   text=pages[n-1]
   if n==start:
    assert re.search(r'(?m)^References\s*$',text)
    text=re.split(r'(?m)^References\s*$',text,maxsplit=1)[1]
   if j==1:text=text.split('1.3 About This Thesis')[0]
   text=re.sub(r'(?m)^(?:CHAPTER .*|References|[0-9]+)\s*$','',text)
   # Anotar la página donde empieza cada clave, no la longitud del pasaje.
   text=re.sub(r'(?m)^(\[[\w+]+\])\s+',rf'\1{{PDF:{n}}} ',text)
   block+=text+'\n'
  found=list(re.finditer(r'(?ms)^\[([\w+]+)\]\{PDF:(\d+)\}\s+(.*?)(?=^\[[\w+]+\]\{PDF:|\Z)',block))
  for m in found:
   lab,n,ref=m.groups()
   s=' '.join(re.sub(r'(\w)-\s*\n(\w)',r'\1\2',ref).split())
   title=re.search(r'“(.*?)”',s)
   doi=re.findall(r'(?i)\bdoi:\s*(10\.\d{4,9}/[\w.()+/;:_-]+(?:\s+[\w.()+/;:_-]+\b)?)',s)
   # Registrar solo la forma DOI visible cuando no hay ambigüedad de cortes.
   doi1=re.search(r'(?i)\bdoi:\s*(10\.\d{4,9}/[^\s]+)',s)
   d=doi1.group(1).rstrip('.,;') if doi1 else ''
   if d and d.endswith('/'):d=''
   out.append({'origen_w':'W3078252257','capitulo':j,'clave_impresa':lab,'pagina_pdf_inicio':n,'pagina_impresa_inicio':int(n)-16,'titulo_entrecomillado':title.group(1) if title else '', 'doi_token_observado':d})
  assert len({x['clave_impresa'] for x in out if x['capitulo']==j})==len(found)
 return out
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args()
 rows=extract(z.pdf)
 from collections import Counter
 counts=Counter(x['capitulo'] for x in rows);print(len(rows),dict(counts))
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
