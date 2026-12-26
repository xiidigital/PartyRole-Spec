#!/usr/bin/env python3
"""Localizadores numéricos de la bibliografía impresa; sin cuerpo técnico."""
import argparse,csv,re,subprocess
from pathlib import Path
def extract(pdf):
 s=subprocess.check_output(['pdftotext','-f','17','-l','18','-raw',str(pdf),'-'],text=True,stderr=subprocess.DEVNULL).split('\f')
 out=[]
 for n,page in enumerate(s[:2],17):
  for m in re.finditer(r'(?m)^\s*(\d{1,2})\.\s+\S',page):
   if int(m[1])==len(out)+1 and int(m[1])<=34:
    out.append({'origen_w':'W7202167234','numero':int(m[1]),'pagina_pdf_inicio':n,'pagina_impresa_inicio':n+64})
 assert [x['numero'] for x in out]==list(range(1,35))
 return out
if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--pdf',type=Path,required=True);a.add_argument('--salida',type=Path,required=True);z=a.parse_args();r=extract(z.pdf)
 with z.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(r[0]),lineterminator='\n');w.writeheader();w.writerows(r)
 print('34 referencias numeradas, pp.81–82.')
