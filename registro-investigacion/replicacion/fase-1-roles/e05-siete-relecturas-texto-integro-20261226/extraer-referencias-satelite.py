#!/usr/bin/env python3
"""Sólo enumera localizadores bibliográficos, sin examinar contenido operativo."""
import argparse,csv,re,subprocess
from pathlib import Path
def extract(pdf):
 pages=subprocess.check_output(['pdftotext','-f','16','-l','18','-raw',str(pdf),'-'],stderr=subprocess.DEVNULL,text=True).split('\f')
 out=[]
 for n,p in enumerate(pages[:3],16):
  if n==16:p=re.split(r'(?mi)^References\s*$',p,maxsplit=1)[1]
  for m in re.finditer(r'(?m)^\s*(\d{1,3})\.\s+\S',p):
   if int(m[1])==len(out)+1:out.append({'origen_w':'W4315491621','numero':int(m[1]),'pagina_pdf_inicio':n})
 assert [x['numero'] for x in out]==list(range(1,45))
 return out
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args();rows=extract(z.pdf)
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(rows[0]),lineterminator='\n');w.writeheader();w.writerows(rows)
 print('44 localizadores pp.16–18.')
