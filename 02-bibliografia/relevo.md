# Relevo y vacancia de un cargo

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#pruebas-comparativas) · [Matriz](matriz-contrastes.md#dos-episodios) · [Fuentes](fuentes.csv) · [S-0189–0194](../registro-investigacion/bitacora-busquedas.csv)

Se reutiliza el [caso de PR-06](../registro-investigacion/PR-06-relevo.csv) y su [convención diaria inclusiva](SRC-0009.md#prueba-de-interpretación). En O1 existe el cargo P1 de coordinación todo 2025. Ana lo ocupa de enero a marzo y Luis de mayo a diciembre. Se pregunta qué permite sostener que en abril siguió existiendo el cargo y estuvo vacante.

## Evidencia por artefacto

**SRC-0023.** La [Recomendación ORG del 16 de enero de 2014](https://www.w3.org/TR/2014/REC-vocab-org-20140116/), §5.3.6, distingue la posición de sus ocupantes y admite varios. En el [Turtle de W3C](https://github.com/w3c/ns/blob/7596fa41c48d5850b5ac226c9b6a63f5bb42e200/org.ttl#L927) (versionInfo 0.8), postIn sitúa P1 en O1 y [role](https://github.com/w3c/ns/blob/7596fa41c48d5850b5ac226c9b6a63f5bb42e200/org.ttl#L454) caracteriza su función. heldBy va del puesto al agente y holds recorre la inversa. Ninguna de estas dos aristas incorpora fechas. El [intervalo de membresía](episodios.md#membresía) de Ana en O1, aun con idéntica función, no selecciona P1 entre los posibles puestos de coordinación. Haría falta vincular explícitamente el episodio al puesto o documentar la fecha de cada instantánea.

**Diferencia reproducible.** Las tablas de holds y heldBy del §5.3.6 indican subpropiedades de memberOf y hasMember. En el [archivo ejecutado, líneas 956–987](https://github.com/w3c/ns/blob/7596fa41c48d5850b5ac226c9b6a63f5bb42e200/org.ttl#L956), ambas declaraciones están comentadas con fecha 2014-01-25 y la inversa sigue activa. Por ello se informa por separado el resultado del archivo. No se resolvió el estado editorial de la discrepancia.

**SRC-0009.** [Popolo 1.0.1, E9.1–3](SRC-0009.md#evidencia) y esquemas originales [Post](https://github.com/popolo-project/popolo-spec/blob/f4b5fb78c035e0eddb11c868e1cfe5945ae09caf/schemas/post.json) y [Membership](https://github.com/popolo-project/popolo-spec/blob/f4b5fb78c035e0eddb11c868e1cfe5945ae09caf/schemas/membership.json#L40), JSON Schema draft-03. P1 conserva id, organización y rol. Cada relación M1 o M2 enlaza person_id y post_id con fechas propias. El vínculo explícito permite interpretar la duración de esa ocupación en el caso. El final de M1 no elimina P1. Los datos de titularidad por sí solos no acreditan el acto formal de nombramiento ni su legalidad.

## Resultados

| Control | Observado |
| --- | --- |
| Cuatro grafos independientes con el mismo puesto | P1 solo y P1 con la membresía de Ana en O1 dan cero titulares inferidos. Añadir heldBy Ana da Ana holds P1. Partir de Luis holds P1 da P1 heldBy Luis. No se obtiene memberOf P1 ni P1 hasMember en ningún grafo. |
| Esquemas Popolo sin modificaciones | Pasan el puesto y las dos relaciones completas. También pasan las variantes sin fin, sin post_id y con fin anterior al inicio. La aceptación estructural no garantiza orden ni correspondencia temporal. |
| Regla local, solo para este registro y fechas exactas | Con cobertura exhaustiva declarada, P1 vigente, enlaces explícitos y fechas completas ordenadas, el 15 de marzo resulta Ana, el 15 de abril nadie y el 15 de mayo Luis. El intervalo entre el 31 de marzo y el 1 de mayo deja abril vacante. Las tres variantes anteriores y retirar la garantía de cobertura suspenden el cálculo. |

**Contraejemplo.** Si se omite una suplencia de abril, los mismos datos visibles son compatibles con ocupación. En mundo abierto, cero respuestas no implican vacancia. La regla local presupone cobertura y no impone exclusividad. Los grafos representan observaciones separadas, sin inferir de su unión una sucesión.

## Reproducción local

Guardar los tres archivos originales enlazados como org.ttl, post.json y membership.json en el directorio de ejecución. Se usaron RDFLib 7.6.0, owlrl 7.6.2 y jsonschema 4.26.0. Ejecutar en Python con esos archivos locales. T1 identifica el intervalo de la membresía de control. Basta su referencia para comprobar si se deriva la titularidad.

```python
import json
from jsonschema import Draft3Validator
from rdflib import Graph, Namespace, RDF
from owlrl import DeductiveClosure, OWLRL_Semantics
o=Namespace('http://www.w3.org/ns/org#')
x=Namespace('https://example.org/')
for modo in ['cargo','directo','inverso','miembro']:
 g=Graph().parse('org.ttl',format='turtle')
 g.add((x.P1,RDF.type,o.Post))
 g.add((x.P1,o.postIn,x.O1))
 g.add((x.P1,o.role,x.Coordinacion))
 if modo=='directo': g.add((x.P1,o.heldBy,x.Ana))
 if modo=='inverso': g.add((x.Luis,o.holds,x.P1))
 if modo=='miembro':
  for p,v in [(o.member,x.Ana),(o.organization,x.O1),(o.role,x.Coordinacion),(o.memberDuring,x.T1)]:
   g.add((x.M1,p,v))
 DeductiveClosure(OWLRL_Semantics).expand(g)
 print("pertenencia al puesto",list(g.objects(x.P1,o.hasMember)),list(g.subjects(o.memberOf,x.P1)))
 print(modo,[str(a).split('/')[-1] for a in g.objects(x.P1,o.heldBy)],[(a,o.holds,x.P1) in g for a in [x.Ana,x.Luis]])
def validar(tipo,d):
 Draft3Validator(json.load(open(tipo+'.json'))).validate(d)
validar('post',dict(id='P1',organization_id='O1',role='Coordinación'))
for modo in ['completo','sin fin','sin cargo','sin cobertura','invertido']:
 filas=[dict(id='M'+str(i),person_id=p,organization_id='O1',post_id='P1',start_date='2025-'+a,end_date='2025-'+b) for i,(p,a,b) in enumerate([('Ana','01-01','03-31'),('Luis','05-01','12-31')],1)]
 if modo=='sin fin':del filas[0]['end_date']
 if modo=='sin cargo':del filas[0]['post_id']
 if modo=='invertido':filas[0]['end_date']='2024-12-31'
 for f in filas:validar('membership',f)
 apto=modo!='sin cobertura' and all(f.get('post_id')=='P1' and f['start_date']<=f.get('end_date','') for f in filas)
 print(modo,[[f['person_id'] for f in filas if f['start_date']<=dia<=f['end_date']] for dia in ['2025-03-15','2025-04-15','2025-05-15']] if apto else 'fuera del cálculo')
```
