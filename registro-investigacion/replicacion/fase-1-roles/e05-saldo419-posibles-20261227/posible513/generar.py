from pathlib import Path
import json,csv,hashlib,re,collections,argparse
D=Path(__file__).resolve().parent
CODES={
'POSIBLE_SIN_INDEPENDENCIA':'POSIBLE_SIN_PAREJA_DOCUMENTAL_COTEJADA',
'POSIBLE_NO_MECANISMO_E_INDEPENDENCIA_COTEJADOS':'POSIBLE_MECANISMO_O_DIFERENCIA_FAMILIAS_NO_ACREDITADOS',
'RESERVA_VARIANTE':'RESERVA_VARIANTE',
'RESERVA_SIN_DOI':'RESERVA_SIN_DOI',
'COLA_ESTRICTA_CONDICIONAL':'PRIORIDAD_CONDICIONAL',
'POSIBLE_MISMA_FAMILIA':'POSIBLE_LINEA_TEMATICA_COMUN',
'RESERVA_ANTECEDENTE':'RESERVA_ANTECEDENTE',
}
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rows(p):return list(csv.DictReader(p.open()))
def write(p,x):
 with p.open('w',newline='') as f:
  w=csv.DictWriter(f,fieldnames=list(x[0]),lineterminator='\n');w.writeheader();w.writerows(x)
def anchor(s):
 m=re.fullmatch(r'.*/private/(\d{3})\.json:\$\.results\[(\d+)\]',s);assert m
 return f"69-terminales/{m[1]}.json#$.results[{m[2]}]"
def minimal(r):
 return dict(ordinal=r['ordinal'],W=r['W'],doi_presente=int(bool(r['DOI'])),anio=r['anio'],ancla=anchor(r['ancla']),sha256_raw=r['sha256_raw'],origenes=r['origenes'],origenes_cotejados=r['origenes_verificados'],pares_bibliograficos=r['pares_biblio'],otras_W_titulo=r['alias_titulo'],otras_W_DOI=r['alias_DOI'],antecedentes_localizados=r['antecedentes'],disposicion=CODES[r['estado']])
def priority(r):
 return dict(W=r['W'],DOI=r['DOI'],anio=r['anio'],ancla=anchor(r['ancla']),sha256_raw=r['sha256_raw'],origen_1=r['origen_1'],DOI_origen_1=r['DOI_origen_1'],linea_titular_1=r['familia_1'],ancla_origen_1=r['ancla_origen_1'],arista_1=r['arista_1'],origen_2=r['origen_2'],DOI_origen_2=r['DOI_origen_2'],linea_titular_2=r['familia_2'],ancla_origen_2=r['ancla_origen_2'],arista_2=r['arista_2'],RQ_potencial=r['RQ_potencial'],indicio_logistico=r['motivo'],disposicion='CONDICIONADA_A_HISTORIAL_Y_ALCANCE')
def main():
 p=argparse.ArgumentParser();p.add_argument('--privado',type=Path,required=True);a=p.parse_args();P=a.privado
 ledger=[minimal(x) for x in rows(P/'ledger-513.csv')];q=[priority(x) for x in rows(P/'cola-estricta-5.csv')]
 assert len(ledger)==513 and len(q)==5
 write(D/'ledger-513.csv',ledger);write(D/'prioridades-5.csv',q)
 m=json.loads((P/'manifest.json').read_text())
 out={k:m[k] for k in ('universo_posible','con_multiples_origenes','con_doi','con_ge2_origenes_verificados','con_par_biblio','con_par_biblio_y_doi','cola_condicional','historial')}
 out['disposiciones']=dict(collections.Counter(x['disposicion'] for x in ledger))
 out['insumos_sha256']={Path(k).name+('69' if '9459' in k else '71-95' if '71-95' in k else ''):v for k,v in m['insumos'].items()}
 out['respaldo_sha256']={n:sha(P/n) for n in ('ledger-513.csv','cola-estricta-5.csv','privado-prueba-pares-5.json','manifest.json')}
 out.update(decisiones_e05=0,delta_universo_fijo=0,consultas_en_esta_auditoria=0,criterio='Pareja bibliográfica cotejada y líneas titulares provisoriamente diferenciadas. No acredita independencia conceptual, de resultados ni científica. Prioridades condicionadas a control de historia y alcance. No repetir capturas ya asignadas.')
 (D/'resumen.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
if __name__=='__main__':main()
