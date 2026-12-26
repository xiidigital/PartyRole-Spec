#!/usr/bin/env python3
"""Extrae números y páginas de References and Notes, sin examinar apéndices operativos."""
import argparse,csv,re,subprocess
from pathlib import Path
def extract(pdf):
 pages=subprocess.check_output(['pdftotext','-f','26','-l','30','-layout',str(pdf),'-'],stderr=subprocess.DEVNULL,text=True).split('\f')
 rows=[]
 for n,p in enumerate(pages[:5],26):
  if n==26:
   m=re.search(r'(?mi)^\s*References and Notes\s*$',p);assert m;p=p[m.end():]
  for m in re.finditer(r'(?m)^\s*(\d+)\.\s+(?=[A-Z])',p):
   rows.append(dict(origen_w='W7212292950',numero=int(m[1]),pagina_pdf_inicio=n))
 assert [x['numero'] for x in rows]==list(range(1,55))
 return rows
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args()
 rows=extract(z.pdf)
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 print('54 localizadores numerados, pp.26–30.')
