"""Proyección de razones logísticas; no interpreta títulos ni reproduce razones privadas."""
import hashlib,json
CODES={
'D_DELEGACION':('DIRECTA','Delegación, transferencia de potestad o mandato; relación de atribución explícita.'),
'D_ROL_ASIGNACION':('DIRECTA','Asignación, transferencia, coordinación o posición de rol explícita.'),
'D_AGENCIA_IDENTIDAD':('DIRECTA','Agente/actor/entidad, identidad o personalidad jurídica como objeto formal.'),
'D_RENDICION_RELACIONAL':('DIRECTA','Responsabilidad/rendición de cuentas relacional entre participantes, foro o titulares.'),
'D_NORMA_CONTRATO':('DIRECTA','Regla, obligación, contrato o modelo normativo formal vinculante.'),
'D_AUTORIDAD_CONTROL':('DIRECTA','Potestad, autorización, ejercicio, control o reasignación de autoridad explícita.'),
'D_PARTICIPACION_REPRESENTACION':('DIRECTA','Participación o representación institucional explicitada como relación.'),
'D_RELACION_DEPENDENCIA':('DIRECTA','Dependencia o estructura relacional explícita entre clases de participantes.'),
'D_ROL_REPRESENTACION':('DIRECTA','Señal compuesta de participación, representación o rol formal; no se distingue sin más evidencia.'),
'D_IDENTIDAD_RELACION':('DIRECTA','Señal compuesta de identidad o relación formal explícita.'),
'D_CUENTAS_POSICIONES':('DIRECTA','Señal compuesta de cuentas relacionales o posiciones explícitas.'),
'P_APLAZADA':('POSIBLE','Sin prioridad titular suficiente en el bloque original; conservar posible.'),
'P_COMPARACION':('POSIBLE','Comparación conceptual priorizada, no mecanismo explícito suficiente.'),
'P_RELACION_INCIERTA':('POSIBLE','Constructo o contexto posiblemente pertinente, mecanismo transferible no acreditado.'),
'A_OBJETO_DISTINTO':('AJENA_PROVISIONAL','Objeto dominante titular distinto, aplicado, descriptivo o de otro dominio; no exclusión.'),
'R_CORTE':('RESERVA','Solo año 2026; fecha exacta hasta el 12 de diciembre no acreditada.'),
'R_IDENTIDAD':('RESERVA','Cautela documental por identidad, DOI, versión, colisión o manifestación.'),
'R_IDIOMA':('RESERVA','Comprensión/idioma no suficiente para priorizar.'),
'R_ALCANCE':('RESERVA','Reserva de alcance preventiva; no se divulgan ni explotan detalles.'),
'R_PREVENTIVA':('RESERVA','Reserva preventiva original sin precisión segura de una causa única.'),
'NT_REFERENCIA':('SIN_TITULO','Solo referencia sin título útil; no inferir.'),
'NT_NULO':('SIN_TITULO','Título vacío o no asignable en copia exacta; no inferir.'),
}
# Tabla de concordancia adjudicada por ordinal, derivada exclusivamente del motivo original.
# No contiene títulos. El hash de razones originales de cada fila permite el cotejo en custodia.
def mk():
 d={}
 groups={
 'D_DELEGACION':[1040,1273,1484,2145,2554,2915,2968],
 'D_ROL_ASIGNACION':[1290,1731,1823,1824,1828,2292,2819,5145],
 'D_AGENCIA_IDENTIDAD':[1094,1124,1900,2116,2125,2293,2963,2983,4518],
 'D_RENDICION_RELACIONAL':[1037,1303,1344,1433,1459,1615,1640,1708,1756,1869,1939,2050,2130,2202,2664,2745,2750,2850,2871,2969,4010,4523],
 'D_NORMA_CONTRATO':[2068,2321,2478,2923,5469,5533],
 'D_AUTORIDAD_CONTROL':[1309,1681,2244,2455,4784],
 'D_PARTICIPACION_REPRESENTACION':[1559,1835],
 'D_RELACION_DEPENDENCIA':[1345,1876,2196,2479,2551,4982],
 'D_IDENTIDAD_RELACION':[3209,3564],
 'D_CUENTAS_POSICIONES':[3248,3948],
 'D_ROL_REPRESENTACION':[3347,3363,3397,3399],
 }
 for code,ordinals in groups.items():
  for n in ordinals:assert n not in d;d[n]=code
 return d
DIRECT=mk()
FIRST={'01_DELEGACION_ROL':'D_DELEGACION','02_ASIGNACION_ROL':'D_ROL_ASIGNACION','03_ROL_AGENTE':'D_ROL_ASIGNACION','04_COORDINACION_ROL':'D_ROL_ASIGNACION','05_PRINCIPAL_AGENTE':'D_RELACION_DEPENDENCIA','06_DELEGACION_RESPONSABILIDAD':'D_DELEGACION','07_RELACION_CUENTAS':'D_RENDICION_RELACIONAL','08_MODELO_NORMATIVO':'D_NORMA_CONTRATO'}
def source_reason(row):
 # Preserva la procedencia del juicio, no el título ni el resumen.
 keys=('motivo','motivo_titular_previo','categoria_titular_previa','motivo_titular_aux','categoria_titular_aux','grupo_original','disposicion_original','indicio_original','cautela_original','marcas_originales','senal_titular_condicional','directa_condicionada_corte')
 return {k:row[k] for k in keys if k in row}
def reason_sha(row):
 return hashlib.sha256(json.dumps(source_reason(row),ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def code(row,projection):
 cat=projection['categoria_logistica'];n=int(projection['ordinal']);m=(row.get('motivo') or '').casefold();g=row.get('grupo_original','');caution=row.get('cautela_original','')
 if cat=='DIRECTA':
  if n<=1000:return FIRST[row['indicio_original']]
  return DIRECT[n]
 if cat=='POSIBLE':
  if g=='COMPARAR':return 'P_COMPARACION'
  if g=='SIN_PRIORIDAD':return 'P_APLAZADA'
  return 'P_RELACION_INCIERTA'
 if cat=='AJENA_PROVISIONAL':return 'A_OBJETO_DISTINTO'
 if cat=='SIN_TITULO':return 'NT_REFERENCIA' if g=='REFERENCIA' or 'solo referencia' in m else 'NT_NULO'
 if cat=='RESERVA':
  # Antecedente temporal prevalece, incluso si además existe reserva temática.
  if projection['alerta_corte']=='1':return 'R_CORTE'
  if g=='IDIOMA' or 'comprensión documental' in m:return 'R_IDIOMA'
  if 'SIN_DOI' in caution or 'COLISION' in caution or any(t in m for t in ('identidad','edición','variante','manifestación','contenedor','volumen genérico')):return 'R_IDENTIDAD'
  if ('alcance' in m and 'preventiva de alcance, datos o unidad' not in m) or g=='RESERVA':return 'R_ALCANCE' if g!='RESERVA' else 'R_PREVENTIVA'
  return 'R_PREVENTIVA'
 raise ValueError(cat)
