#!/usr/bin/env python3
"""Localizadores numéricos de la bibliografía arXiv 2604.23090."""
import argparse,csv,re,subprocess
from pathlib import Path
def extract(pdf):
 pages=subprocess.check_output(['pdftotext','-f','19','-l','20','-layout',str(pdf),'-'],stderr=subprocess.DEVNULL,text=True).split('\f')
 rows=[]
 for i,p in enumerate(pages[:2],19):
  if i==19:p=re.split(r'(?mi)^\s*References\s*$',p,maxsplit=1)[1]
  for m in re.finditer(r'(?m)^\s*(?:\[)?(\d{1,3})[.\]]\s+[A-Z]',p):
   rows.append({'origen_w':'W7157077791','manifestacion':'arXiv:2604.23090v1','numero':int(m[1]),'pagina_pdf_inicio':i})
 assert [x['numero'] for x in rows]==list(range(1,32))
 return rows
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args();r=extract(z.pdf)
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(r[0]),lineterminator='\n');w.writeheader();w.writerows(r)
 print('31 localizadores pp.19–20.')
