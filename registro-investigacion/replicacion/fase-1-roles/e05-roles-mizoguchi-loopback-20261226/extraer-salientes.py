#!/usr/bin/env python3
"""Inventario de metadatos de referencias impresas; no copia texto del artículo."""
import argparse,csv,re,subprocess,unicodedata
from pathlib import Path
def page(path,n):
 return subprocess.check_output(['pdftotext','-f',str(n),'-l',str(n),'-raw',str(path),'-'],text=True,stderr=subprocess.DEVNULL)
def norm(s):
 s=unicodedata.normalize('NFKC',s).casefold()
 return re.sub(r'[^a-z0-9]','',s)
def extract(source,pdf,group,pages,count):
 out=[]
 for n in pages:
  text=page(pdf,n)
  if n==pages[0]:text=re.split(r'(?mi)^references\s*$',text,maxsplit=1)[1]
  else:
   start=re.search(r'(?m)^\[\d+\]',text);assert start
   text=text[start.start():]
  for x,m in re.findall(r'(?ms)^\[(\d+)\]\s*(.*?)(?=^\[\d+\]|\Z)',text):
   if source=='W2159513987' and x=='9':m=m.split('to appear.')[0]+'to appear.'
   m=re.sub(r'(?m)^\s*\d+\s*$','',m)
   m=re.sub(r'(\w)-\n(\w)',r'\1\2',m)
   m=' '.join(m.split())
   assert m and not any(t in m for t in ('Figure 2.','PROCEEDINGS OF THE FEDCSIS. WROCŁAW','Preprint, October 2026'))
   aid=re.search(r'arXiv:(\d{4}\.\d{4,5})',m,re.I)
   ref={'origen_w':source,'lista':group,'numero':x,'pagina_pdf':n,'referencia_bibliografica':m,'arxiv_impreso':aid.group(1) if aid else ''}
   out.append(ref)
 assert [int(r['numero']) for r in out]==list(range(1,count+1))
 return out
def main(a,b):
 x=extract('W2159513987',a,'actas', [8],9)
 y=extract('W7213344942',b,'articulo',[7,8],47)
 z=extract('W7213344942',b,'suplemento',[28,29],50)
 assert len({norm(r['referencia_bibliografica']) for r in y}&{norm(r['referencia_bibliografica']) for r in z})==45
 return x+y+z
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--mizoguchi',type=Path,required=True);p.add_argument('--loopback',type=Path,required=True);p.add_argument('--salida',type=Path,required=True);a=p.parse_args()
 out=main(a.mizoguchi,a.loopback)
 with a.salida.open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(out[0]),lineterminator='\n');w.writeheader();w.writerows(out)
 print('106 apariciones: 9 actas + 47 artículo + 50 suplemento; listas separadas.')
