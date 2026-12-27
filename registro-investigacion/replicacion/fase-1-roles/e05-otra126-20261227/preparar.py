"""Proyección de auditoría documental, sin originales, P no cambia en maestro."""
import csv,hashlib,json,collections,pathlib,re,urllib.parse
p=pathlib.Path(__file__).parent; base=p.parent
sha=lambda b:hashlib.sha256(b).hexdigest()
rows=list(csv.DictReader((base/'ledger-126.csv').open()))
assert len(rows)==126 and len({r['clave'] for r in rows})==122
assert [int(r['ordinal']) for r in rows]==list(range(1,127))
def sanitize(s):
 def redact(m):
  u=m.group(0); v=urllib.parse.urlsplit(u)
  if v.hostname=='github.com' and v.path.startswith('/xiidigital/PartyRole-Spec/'):
   return 'GH:'+v.path.removeprefix('/xiidigital/PartyRole-Spec/')+('#'+v.fragment if v.fragment else '')
  return 'DOMINIO='+str(v.hostname)+' SHA256_URL='+sha(u.encode())
 return re.sub(r'https?://[^\s|,;]+(?:;[^\s|,;]+)*',redact,s)
out=[]
for r in rows:
 state=r['estado'];reason=r['motivo'];gestion='SIN_NUEVO_INTENTO';prop='P_CONSERVADA'
 if r['clave']=='W2538601868' and r['prioridad']=='2':
  state='CIERRE_RUTA_403_NO_REINTENTAR';gestion='HTTP403_NO_ORIGINAL';reason='Ruta institucional WU exacta, un GET 403, no original ni reiteración, P conservada.'
 if r['clave']=='W3006834538' and r['prioridad']=='1':
  state='ORIGINAL_PRIVADO_I_RATIFICADA_NO_INTEGRADA';gestion='HTTP200_PDF_ORIGINAL_PRIVADO';prop='I_PARCIAL_RATIFICADA_PENDIENTE_INTEGRACION';reason='Ruta CIRAD distinta de ficha AgroParisTech anterior: original tesis Sept2009 189p, doble lectura de OREA conceptual. W1666452064 capítulo 2010 relacionado, no transferencia ni nueva D. Adenda científica separada.'
 if r['clave']=='SRC-S-0687':
  state='CUSTODIA_PREEXISTENTE_NO_REPETIR';reason='Gestiones89 L7 HTTP200; original privado exacto cotejado SHA27c498ef1038798a74b3961e389a206eee8463302fff28d066c1d9e64cef6c38; lectura previa P sin mecanismo transferible suficiente; no repetir.'
 if r['clave']=='W2522026380':
  state='CUSTODIA_RECIENTE_NO_REPETIR';reason='Original privado 18p ya recuperado; cotejo W1564001577 2008 muestra mismo aporte sustancial en manifestaciones distintas, P reserva edición, no D ni doble I.'
 if r['licencia']=='': rights='SIN_LICENCIA_METADATA_NO_INFERIR_PERMISO'
 elif r['licencia']=='other-oa': rights='OTHER_OA_METADATA_NO_DERECHO_REDISTRIBUCION'
 else:rights='LICENCIA_METADATA_NO_ACREDITA_EDICION_NI_DERECHO_REDISTRIBUCION'
 out.append(dict(ordinal=r['ordinal'],clave=r['clave'],W=r['W'],doi=r['doi'],version_metadata=r['version'],licencia_metadata=r['licencia'],marca_oa_metadata=r['is_oa'],derechos=rights,dominio=r['dominio'],sha_url=r['url_sha'],raw_sha=r['raw_sha'],raw=r['raw'],puntero=r['puntero'],conciliacion=r['modo_conciliacion'],estado_auditoria_previa=r['estado_auditoria'],estado_cribado_previo=r['estado'],estado_final_documental=state,gestion_nueva=gestion,motivo=reason,estado_cientifico_maestro='P_NO_MODIFICADA',propuesta_cientifica=prop,delta_integrado=0,saldo_ancla=r['saldo_ancla'],inv_ancla=r['inv_ancla'],sem_ancla=r['sem_ancla'],sha_resumen=r['sha_resumen'],antecedentes=sanitize(r['antecedentes']),historial_ruta=sanitize(r['historial_ruta']),historial_gestion=sanitize(r['historial_gestion']),referencias_github=sanitize(r['github'])))
with (p/'rutas-126.csv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=out[0].keys());w.writeheader();w.writerows(out)
receipts=[]
for k in ['W2538601868','W3006834538']:
 src=base/f'{k}-recibo.json';r=json.loads(src.read_text());v=next(x for x in out if x['clave']==k and x['gestion_nueva']!='SIN_NUEVO_INTENTO')
 assert sha(r['url'].encode())==v['sha_url'] and not r['retry']
 row=dict(clave=k,sha_url=v['sha_url'],dominio=v['dominio'],raw_sha=v['raw_sha'],puntero=v['puntero'],inicio_utc=r['start_utc'],fin_utc=r['end_utc'],metodo='GET',numero_intentos_nuevos=1,http=r['http'],reintento=False,sha_recibo_privado=sha(src.read_bytes()),estado=v['estado_final_documental'])
 if k=='W3006834538':
  row.update(bytes_original=r['bytes'],sha_original=r['sha256'],paginas_pdf=189,edicion='Tesis AgroParisTech, septiembre 2009; ID_ONLY; portada título/autor y abstract exactamente conciliados; sin DOI impreso ni VOR inferido.',licencia='other-oa metadata; sin licencia expresa impresa; original privado no redistribuido.',doble_lectura='I parcial conceptual ratificada, no integrada; adenda científica separada.',relacion='W1666452064 capítulo 2010 relacionado, reserva no transferencia ni D automática.')
 else:
  row.update(bytes_original=None,sha_original=None,paginas_pdf=None,edicion='No texto; acceso 403 terminal.',licencia='other-oa metadata no confirma permiso para redistribuir.',doble_lectura='No lectura, conservar P.',relacion='')
 receipts.append(row)
(p/'recibos-2.json').write_text(json.dumps(receipts,ensure_ascii=False,indent=2)+'\n')
m=dict(version='1',origen='partyrole-fixed-audit-1552-20261227/audit/out/rutas-oa.csv, filtro tipo=OTRA',fuente_sha256=sha(pathlib.Path('partyrole-fixed-audit-1552-20261227/audit/out/rutas-oa.csv').read_bytes()),ledger_privado_sha256=sha((base/'ledger-126.csv').read_bytes()),n_rutas=126,n_claves=122,raw_archivos=16,conteos_estado_previo=dict(collections.Counter(r['estado_cribado_previo'] for r in out)),conteos_estado_final=dict(collections.Counter(r['estado_final_documental'] for r in out)),conteos_version=dict(collections.Counter(r['version_metadata'] or 'VACIA' for r in out)),conteos_licencia=dict(collections.Counter(r['licencia_metadata'] or 'VACIA' for r in out)),intentos_nuevos=2,http_200=1,http_403=1,propuesta_I_ratificada_no_integrada=1,delta_integrado=0,archivos={x:sha((p/x).read_bytes()) for x in ('rutas-126.csv','recibos-2.json')})
(p/'manifest.json').write_text(json.dumps(m,ensure_ascii=False,indent=2)+'\n')
print(m)
