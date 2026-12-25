#!/usr/bin/env python3
"""Receta offline de conservación. Requiere PyMuPDF 1.26.6 y NumPy; no obtiene ni publica originales."""
from pathlib import Path
import fitz, hashlib, re, json, argparse, tempfile
import numpy as np
D=None
EXPECTED={
'steimann':('1e93f17530d5327c50580f0bf3c4b2933a5a2d76ae93d6643f513e66ed371741','e6cbe6a6956cc877987bcc03071055f8d6b139a2',15),
'hulstijn':('94e7af9ade3267d27f86c0fa93c77fa898b8248af04ce77f018a8e066a91d5bd','7f3ed4ddd7c0a8f97b62eb802f771349d5b9b147',16)}
# Rectangles measured from exact source and kept separate from substantive text/figures.
REGIONS={
'steimann':{0:[('correo', (107.0,182.3,188.0,193.1)),('pictograma_CC', (106.8,737.9,148.2,753.0)),('logotipo_editorial', (108.0,771.0,171.0,785.0))]},
'hulstijn':{0:[('correo_y_etiqueta',(53.0,576.3,136.0,586.2)),('marca_crossmark',(352.8,60.8,386.8,95.0)),('icono_ORCID',(114.0,118.8,124.0,128.8))],1:[('imagen_fig8_1_credito_terceros',(224.5,514.0,386.1,584.8))],15:[('pictograma_CC',(53.0,577.8,111.2,599.0))]}}
RX=re.compile(r'[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}')
def h(x): return hashlib.sha256(x).hexdigest()
def gh(x): return hashlib.sha1(f'blob {len(x)}\0'.encode()+x).hexdigest()
def norm(x): return re.sub(r'\s+',' ',x).strip()
def derive(name, dest):
 doc=fitz.open(D/(name+'.pdf'))
 for i,regs in REGIONS[name].items():
  p=doc[i]; rects=[fitz.Rect(x[1]) for x in regs]
  for link in p.get_links():
   u=str(link.get('uri','')).lower()
   if any(fitz.Rect(link['from']).intersects(r) for r in rects) or 'mailto:' in u or 'orcid.org' in u:
    p.delete_link(link)
  for lab,box in regs: p.add_redact_annot(fitz.Rect(box),fill=False,cross_out=False)
  p.apply_redactions(images=fitz.PDF_REDACT_IMAGE_REMOVE,graphics=fitz.PDF_REDACT_LINE_ART_REMOVE_IF_TOUCHED,text=fitz.PDF_REDACT_TEXT_REMOVE)
 md=doc.metadata.copy()
 md.update({'subject':'Edición académica derivada: supresión limitada de contacto y marcas; en Hulstijn, figura 8.1 de procedencia atribuida omitida. Ver ficha de atribución y transformaciones.','keywords':'CC BY 3.0' if name=='steimann' else 'CC BY 4.0','author':'Friedrich Steimann' if name=='steimann' else 'Joris Hulstijn'})
 doc.set_metadata(md)
 # Evitar que metadatos XML originales mantengan contactos o enlaces personales.
 if doc.get_xml_metadata(): doc.del_xml_metadata()
 # El icono ORCID omitido puede dejar una alternativa de accesibilidad con la URL personal.
 # Sustituir solo esa alternativa, sin tocar el resto del árbol estructural.
 if name=='hulstijn':
  for x in range(1,doc.xref_length()):
   if doc.xref_get_key(x,'Type')[1]=='/StructElem':
    kind,alt=doc.xref_get_key(x,'Alt')
    if kind=='string' and 'orcid.org' in alt.lower():
     doc.xref_set_key(x,'Alt','(Indicador editorial omitido)')
 doc.save(dest,garbage=4,deflate=True,no_new_id=True,clean=False)
 doc.close()
def verify(name, dest):
 source=(D/(name+'.pdf')).read_bytes(); altered=dest.read_bytes(); ex=EXPECTED[name]
 assert (h(source),gh(source))==ex[:2]
 old=fitz.open(stream=source,filetype='pdf'); new=fitz.open(stream=altered,filetype='pdf')
 assert len(old)==len(new)==ex[2]
 assert new.embfile_count()==0
 removed_email_values=set(x.group(0).lower() for p in old for x in RX.finditer(p.get_text()))
 page_reports=[]; bad=[]
 for i,(p,q) in enumerate(zip(old,new)):
  ot,nt=p.get_text(),q.get_text()
  assert not RX.search(nt),f'Contact remains, p{i+1}'
  exp=RX.sub('',ot)
  if name=='hulstijn' and i==0: exp=exp.replace('e-mail:', '')
  if norm(exp)!=norm(nt): bad.append(('text',i+1))
  assert not any('mailto:' in str(x.get('uri','')).lower() or 'orcid.org' in str(x.get('uri','')).lower() for x in q.get_links())
  mat=fitz.Matrix(2,2); a=p.get_pixmap(matrix=mat,alpha=False); b=q.get_pixmap(matrix=mat,alpha=False)
  assert (a.width,a.height,a.n)==(b.width,b.height,b.n)
  aa=np.frombuffer(a.samples,dtype=np.uint8).reshape(a.height,a.width,a.n);bb=np.frombuffer(b.samples,dtype=np.uint8).reshape(b.height,b.width,b.n)
  diff=np.any(aa!=bb,axis=-1); count=int(diff.sum()); outside=diff.copy()
  for label,r in REGIONS[name].get(i,[]):
   x0,y0,x1,y1=r; pad=3
   outside[max(0,int(y0*2)-pad):min(a.height,int(y1*2)+pad+1),max(0,int(x0*2)-pad):min(a.width,int(x1*2)+pad+1)]=False
  if outside.any(): bad.append(('pixels_externos',i+1,int(outside.sum())))
  page_reports.append({'page':i+1,'changed_pixels':count,'changed_outside_regions':int(outside.sum()),'images_before':len(p.get_image_info(xrefs=True)),'images_after':len(q.get_image_info(xrefs=True)),'vector_drawings_before':len(p.get_drawings()),'vector_drawings_after':len(q.get_drawings()),'text_identical_except_contact':norm(exp)==norm(nt)})
 # Check old email values by literal text, lower ASCII, printable UTF16, and hex; no values printed.
 values=[v.encode() for v in removed_email_values]
 blobs=[altered.lower()]
 for x in range(1,new.xref_length()):
  blobs.append(new.xref_object(x).encode('utf8',errors='ignore').lower())
  if new.xref_is_stream(x):
   try: blobs.append(new.xref_stream(x).lower())
   except Exception: pass
 variants=[form for val in values for form in (val,val.hex().encode(),val.decode().encode('utf-16be'),val.decode().encode('utf-16le'))]
 if any(any(x in b for x in variants) for b in blobs): bad.append(('contact_hidden_byte',))
 if any(b'mailto:' in b or b'orcid.org' in b for b in blobs): bad.append(('link_hidden_literal',))
 # Preserve license notice and all other pages; preserve textual fig 8.1 attribution even though graphic omitted.
 assert ('CC-BY' in new[0].get_text()) if name=='steimann' else ('Creative Commons Attribution 4.0' in new[-1].get_text())
 if name=='hulstijn':
  assert len(new[1].get_image_info(xrefs=True))==0
  assert 'Fig. 8.1' in new[1].get_text()
 report={'name':name,'bytes':len(altered),'sha256':h(altered),'git_blob':gh(altered),'pages':len(new),'contact_count_original':len(removed_email_values),'regions':REGIONS[name],'unchanged_pixel_pages':sum(r['changed_pixels']==0 for r in page_reports),'pages_report':page_reports,'bad':bad}
 return report
if __name__ == "__main__":
    ap=argparse.ArgumentParser(description="Reproducir localmente los dos derivados sin red. Solo sobre originales legítimos ya custodiados.")
    ap.add_argument("--originales",type=Path,required=True,help="Directorio local con steimann.pdf y hulstijn.pdf; no se descarga nada.")
    a=ap.parse_args()
    D=a.originales.resolve()
    HERE=Path(__file__).resolve().parent
    root=HERE.parents[3]
    m=json.loads((HERE/"manifiesto.json").read_text())
    expect={r["nombre_local_original_esperado"].removesuffix(".pdf"):r for r in m["registros"]}
    results=[]
    with tempfile.TemporaryDirectory(prefix="verificacion-r2-105-374-") as tmp:
        for name in EXPECTED:
            dest1=Path(tmp)/(name+"-a.pdf");dest2=Path(tmp)/(name+"-b.pdf")
            original=(D/(name+".pdf")).read_bytes()
            assert (h(original),gh(original))==EXPECTED[name][:2],"Original exacto requerido"
            derive(name,dest1);derive(name,dest2)
            rep=verify(name,dest1);rep["deterministic_bytes"]=dest1.read_bytes()==dest2.read_bytes()
            assert rep["deterministic_bytes"] and not rep["bad"],"Reproducción o privacidad discrepante"
            assert dest1.read_bytes()==(root/expect[name]["derivado"]["ruta"]).read_bytes(),"Derivado no coincide"
            results.append(rep)
    print(json.dumps(results,ensure_ascii=False,indent=2))
