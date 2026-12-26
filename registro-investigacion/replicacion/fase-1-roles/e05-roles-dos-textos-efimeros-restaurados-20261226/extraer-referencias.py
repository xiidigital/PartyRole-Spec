#!/usr/bin/env python3
"""Extrae localizadores numéricos e identificadores visibles de la lista principal."""
import argparse,csv,re,subprocess
from pathlib import Path
def extract(pdf):
 pages=subprocess.check_output(['pdftotext','-raw',str(pdf),'-'],text=True,stderr=subprocess.DEVNULL).split('\f')
 block=''
 for n in range(35,63):
  s=pages[n-1]
  if n==35:s=re.split(r'(?m)^References\s*$',s,maxsplit=1)[1]
  s=re.sub(r'(?m)^\s*\d+\s*$','',s)
  s=re.sub(r'(?m)^(\[\d+\])\s+',rf'\1{{PDF:{n}}} ',s)
  block+=s+'\n'
 result=[]
 for a,n,ref in re.findall(r'(?ms)^\[(\d+)\]\{PDF:(\d+)\}\s+(.*?)(?=^\[\d+\]\{PDF:|\Z)',block):
  doi={x.rstrip('.,;)') for x in re.findall(r'(?i)(?:doi:\s*|doi\.org/)(10\.\d{4,9}/[^\s]+)',ref)}
  arxiv=set(re.findall(r'(?i)arXiv\s*:\s*(\d{4}\.\d{4,5})(?:v\d+)?',ref))
  result.append(dict(origen_w='W7204132066',numero=a,pagina_pdf_inicio=n,doi_token_observado=';'.join(sorted(d for d in doi if not d.endswith('/'))),arxiv_token_observado=';'.join(sorted(arxiv))))
 assert [int(x['numero']) for x in result]==list(range(1,518))
 return result
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args()
 rows=extract(z.pdf)
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 print('517 localizadores impresos en pp.35–62.')
