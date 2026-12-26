#!/usr/bin/env python3
"""Reenumerar las etiquetas del PDF CC BY 4.0 ya integrado, sin obtener otra copia."""
import argparse,csv,hashlib,re,subprocess
from pathlib import Path
def enumerar(path):
    assert hashlib.sha256(path.read_bytes()).hexdigest()=="965a06381359953f9a5c959012086883a978d7951635830eec1dfc5a789801ff"
    pages=[]
    for n in range(36,42):
        t=subprocess.check_output(['pdftotext','-raw','-f',str(n),'-l',str(n),str(path),'-']).decode().strip('\f\n')
        if n==36:t=t.split('\nReferences\n',1)[1]
        else:t='\n'.join(t.splitlines()[1:])
        if n==41:t=t.split('\nThis work is licensed under',1)[0]
        pages.append(t)
    t='\f\n'.join(pages)
    pat=r'(?m)^\s*\[([A-Za-z][A-Za-z0-9+\s]*\d{2}[a-z]?)\]\s*'
    m=list(re.finditer(pat,t))
    labels=[''.join(x[1].split()) for x in m]
    assert len(labels)==len(set(labels))==79 and labels[0]=='AAC+23' and labels[-1]=='WM04'
    assert {'ACD+21a','ACD+21b','Cas23a','Cas23b'} <= set(labels)
    rows=[]
    for i,x in enumerate(m):
        end=m[i+1].start() if i+1<len(m) else len(t)
        ref=' '.join(t[x.end():end].split())
        ref=re.sub(r'\b[\w.+-]+@[\w.-]+\.[A-Za-z]{2,}\b','[contacto omitido]',ref)
        rows.append({'origen':'W4414847913','ordinal':i+1,'etiqueta_impresa':labels[i],'pagina_pdf_inicio':36+t[:x.start(1)].count('\f'),'referencia':ref,'limite':'Cotejo de etiquetas impresas, no adjudicación'})
    return rows
def main():
    parser=argparse.ArgumentParser()
    parser.add_argument('pdf',type=Path)
    parser.add_argument('output',type=Path)
    args=parser.parse_args()
    rows=enumerar(args.pdf)
    with args.output.open('w',newline='',encoding='utf-8') as f:
        w=csv.DictWriter(f,fieldnames=rows[0]);w.writeheader();w.writerows(rows)
    print('79 etiquetas; 4 sufijos recuperados')
if __name__=='__main__':main()
