#!/usr/bin/env python3
"""Verificación local sin red del expediente documental OTRA126."""
import argparse,csv,collections,hashlib,json,pathlib,re
root=pathlib.Path(__file__).parent
def require(x,msg):
 if not x: raise ValueError(msg)
def verify(p=root):
 files={f.name:f for f in p.glob('*') if f.is_file()}
 allowed={'README.md','rutas-126.csv','recibos-2.json','manifest.json','verificar.py','preparar.py','SHA256SUMS'}
 require(set(files)==allowed,'inventario de archivos inesperado')
 for f in files.values():
  v=f.read_bytes()
  require(not v.startswith(b'%PDF'),'original no permitido')
  require(not re.search(rb'(?:libfile_|file_000000|completion_token|download_url|https?://|/workspace/)',v) if f.name in {'rutas-126.csv','recibos-2.json','manifest.json'} else True,'dato privado/literal URL')
 checks={n:h for h,n in (x.split() for x in files['SHA256SUMS'].read_text().splitlines())}
 require(set(checks)==allowed-{'SHA256SUMS'},'lista SHA inexacta')
 for n,h in checks.items():require(hashlib.sha256(files[n].read_bytes()).hexdigest()==h,'hash alterado '+n)
 m=json.loads(files['manifest.json'].read_text()); r=list(csv.DictReader(files['rutas-126.csv'].open())); rec=json.loads(files['recibos-2.json'].read_text())
 require(len(r)==126==m['n_rutas'],'126 rutas')
 require(len({x['clave'] for x in r})==122==m['n_claves'],'122 claves')
 require([int(x['ordinal']) for x in r]==list(range(1,127)),'orden exacto')
 require(len({x['raw_sha'] for x in r})==16==m['raw_archivos'],'16 raws')
 require(all(re.fullmatch('[0-9a-f]{64}',x['sha_url']) and re.fullmatch('[0-9a-f]{64}',x['raw_sha']) for x in r),'huellas exactas')
 require(all(x['delta_integrado']=='0' and x['estado_cientifico_maestro']=='P_NO_MODIFICADA' for x in r),'delta maestro alterado')
 def counts(k):return dict(collections.Counter(x[k] or 'VACIA' for x in r))
 require(counts('estado_cribado_previo')==m['conteos_estado_previo'],'conteo estados iniciales')
 require(counts('estado_final_documental')==m['conteos_estado_final'],'conteo estados finales')
 require(counts('version_metadata')==m['conteos_version']=={'publishedVersion':100,'VACIA':26},'version')
 require(counts('licencia_metadata')==m['conteos_licencia']=={'VACIA':97,'cc-by':17,'other-oa':11,'cc-by-nc-nd':1},'licencia')
 require(all(x['derechos']=='SIN_LICENCIA_METADATA_NO_INFERIR_PERMISO' for x in r if not x['licencia_metadata']),'licencia ausente inferencia indebida')
 require(all(x['derechos']=='OTHER_OA_METADATA_NO_DERECHO_REDISTRIBUCION' for x in r if x['licencia_metadata']=='other-oa'),'licencia other-oa no permite republicar')
 require(len(rec)==2==m['intentos_nuevos'] and m['http_200']==m['http_403']==1,'2 recibos')
 new=[x for x in r if x['gestion_nueva']!='SIN_NUEVO_INTENTO'];require(len(new)==2,'dos gestiones')
 by={x['clave']:x for x in new};rr={x['clave']:x for x in rec}
 require(set(by)==set(rr)=={'W2538601868','W3006834538'},'identidades gestiones')
 for k,x in rr.items():
  require(x['sha_url']==by[k]['sha_url'] and x['raw_sha']==by[k]['raw_sha'] and x['puntero']==by[k]['puntero'],'recibo enlazado')
  require(x['metodo']=='GET' and x['numero_intentos_nuevos']==1 and x['reintento'] is False,'una consulta sin reiteración')
 require(rr['W2538601868']['http']==403 and rr['W2538601868']['bytes_original'] is None and rr['W2538601868']['sha_original'] is None and by['W2538601868']['estado_final_documental']=='CIERRE_RUTA_403_NO_REINTENTAR','cierre 403')
 require(rr['W3006834538']['http']==200 and rr['W3006834538']['bytes_original']==3869420 and rr['W3006834538']['sha_original']=='889e60d602b8e90e8a852d20534450c750d75cf3ecc9c8968a4feabef3cd7d54' and rr['W3006834538']['paginas_pdf']==189 and by['W3006834538']['estado_final_documental']=='ORIGINAL_PRIVADO_I_RATIFICADA_NO_INTEGRADA','original 200 íntegro')
 require(sum(x['propuesta_cientifica']=='I_PARCIAL_RATIFICADA_PENDIENTE_INTEGRACION' for x in r)==1==m['propuesta_I_ratificada_no_integrada'] and m['delta_integrado']==0,'ratificación separada de integración')
 for key,state in [('SRC-S-0687','CUSTODIA_PREEXISTENTE_NO_REPETIR'),('W2522026380','CUSTODIA_RECIENTE_NO_REPETIR')]:
  require(any(x['clave']==key and x['estado_final_documental']==state and x['propuesta_cientifica']=='P_CONSERVADA' for x in r),'custodia previa P '+key)
 for f,h in m['archivos'].items():require(hashlib.sha256(files[f].read_bytes()).hexdigest()==h,'hash manifest '+f)
 print('OK 126/122, 16 raws anclados; 97 licencias vacías sin inferencia; 2 GET: 1×403, 1×200 privado; 1 I ratificada NO integrada; delta=0.')
if __name__=='__main__':verify()
