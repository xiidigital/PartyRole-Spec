#!/usr/bin/env python3
"""Enumeración de las siete listas bibliográficas, sin texto de capítulos ni entrevistas."""
import argparse,csv,re,subprocess
from pathlib import Path
RANGES=[('tesis',170,188),('paper-I',218,220),('paper-II',254,256),('paper-III',275,277),('paper-IV',300,303),('paper-V',334,337),('paper-VI',365,368)]
def extract(pdf):
 pages=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],stderr=subprocess.DEVNULL,text=True).split('\f')
 rows=[]
 for name,start,end in RANGES:
  seq=[]
  for n in range(start,end+1):
   text=pages[n-1]
   if n==start:
    m=re.search(r'(?mi)^\s*\d+\.?\s+References\s*$',text)
    assert m,(name,n);text=text[m.end():]
   for line in text.splitlines():
    if not line.strip() or re.fullmatch(r'\s*\d+\s*',line):continue
    if re.match(r'^\S',line):
     if name=='paper-II':
      if not re.match(r'^\d+\.\s+',line):continue
     seq.append([n,line])
    elif seq:seq[-1][1]+=' '+line.strip()
  for j,(n,b) in enumerate(seq,1):
   if name=='paper-II':
    m=re.match(r'^(\d+)\.\s+(.*)',b);assert m and int(m[1])==j
    b=m[2]
   # Los autores y títulos impresos son datos bibliográficos; se minimiza el extracto.
   year=re.search(r'\((19\d{2}|20\d{2})[a-z]?\)',b)
   q=re.search(r'"([^"]+)"',b)
   doi=re.search(r'(?i)(?:doi\s*:\s*|doi\.org/)(10\.\d{4,9}/\S+)',b)
   first=b.split(',')[0].split(' (')[0].strip()[:100]
   rows.append(dict(origen_w='W3089998448',lista=name,ordinal=j,pagina_pdf_inicio=n,pagina_impresa_inicio=n-2,autor_o_entidad_inicial=first,anio_observado=year[1] if year else '',titulo_entrecomillado=q[1] if q else '',doi_token_observado=doi[1].rstrip('.,;)') if doi else ''))
 return rows
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args()
 rows=extract(z.pdf)
 from collections import Counter
 print(len(rows),dict(Counter(x['lista'] for x in rows)))
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
