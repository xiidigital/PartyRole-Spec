#!/usr/bin/env python3
"""Localizadores de la bibliografía de la tesis de Ferreira, páginas 177–183."""
import argparse,csv,re,subprocess
from pathlib import Path
def extract(pdf):
 s=subprocess.check_output(['pdftotext','-f','199','-l','205','-layout',str(pdf),'-'],stderr=subprocess.DEVNULL,text=True)
 out=[]
 for page,txt in enumerate(s.split('\f')[:7],199):
  for m in re.finditer(r'(?m)^\s*\[([^\]\n]+,\s*(?:19|20)\d{2}[a-z]?)\]\s+',txt):
   out.append(dict(origen_w='W3048956412',ordinal=len(out)+1,clave_bibliografica=m[1],pagina_pdf_inicio=page,pagina_impresa_inicio=page-22))
 assert len({x['clave_bibliografica'] for x in out})==len(out)
 return out
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--pdf',type=Path,required=True);p.add_argument('--salida',type=Path,required=True);a=p.parse_args();r=extract(a.pdf)
 with a.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(r[0]),lineterminator='\n');w.writeheader();w.writerows(r)
 print(len(r),'localizadores de referencias')
