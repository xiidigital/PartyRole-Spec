# Delegación de procedencia y alcance de un mandato

[PR-10 · #29](https://github.com/xiidigital/PartyRole-Spec/issues/29) · [Estado](../STATUS.md#pr-10) · [Índice](../incidencias/indice.md#pr-10) · [Mapa](estandares.md#organización-procedencia-y-políticas) · [Matriz](matriz-contrastes.md#permiso-y-mandato) · [Fuentes](fuentes.csv) · [S-0231–0233](../registro-investigacion/bitacora-busquedas.csv)

## Qué se registra

Las dos recomendaciones son del 30 de abril de 2013. [PROV-DM §5.3.4, SRC-0133](https://www.w3.org/TR/2013/REC-prov-dm-20130430/#term-delegation) describe una delegación de autoridad y responsabilidad en la que el responsable conserva parte de la responsabilidad por el resultado. El delegado y el responsable son los dos extremos. Tanto el identificador del vínculo como la actividad son opcionales.

En [PROV-O, SRC-0029](https://www.w3.org/TR/2013/REC-prov-o-20130430/#actedOnBehalfOf), D actedOnBehalfOf R va de quien actuó a aquel por quien actuó. [qualifiedDelegation](https://www.w3.org/TR/2013/REC-prov-o-20130430/#qualifiedDelegation) enlaza D con una [Delegation](https://www.w3.org/TR/2013/REC-prov-o-20130430/#Delegation). Desde ese nodo, agent identifica a R y [hadActivity](https://www.w3.org/TR/2013/REC-prov-o-20130430/#hadActivity) aporta el contexto de actividad. La [cadena de propiedades](https://github.com/w3c/ns/blob/01ef06069c77216629cd26ee85b169ec487d2f12/prov-o.ttl#L414) usa qualifiedDelegation y agent. La actividad queda fuera de la cadena.

## Control de contexto

En el caso ficticio D prepara un informe (a1) y lo presenta (a2) por R. Se crean dos observaciones d1 y d2, cada una con su actividad. Se comparan grafos independientes, sin declarar de entrada los tipos de los nodos del caso.

| Entrada | D actedOnBehalfOf R antes y después del cierre | Pares de nodo y actividad recuperados | Nodos tipados Delegation y actividades tipadas Activity |
| --- | --- | --- | --- |
| d1 y d2 | Ausente → presente | 2 | 2 y 2 |
| Solo d1 | Ausente → presente | 1 | 1 y 1 |
| Solo la relación directa | Presente → presente | 0 | 0 y 0 |

Los tipos se explican por los rangos de [qualifiedDelegation](https://github.com/w3c/ns/blob/01ef06069c77216629cd26ee85b169ec487d2f12/prov-o.ttl#L794) y [hadActivity](https://github.com/w3c/ns/blob/01ef06069c77216629cd26ee85b169ec487d2f12/prov-o.ttl#L585). El recuento distingue términos RDF en el grafo, sin asumir que IRI distintos obligan a individuos distintos. El cierre conserva los triples de entrada. La pérdida ocurre al guardar únicamente la relación directa. Con ella sola el procedimiento no reconstruyó los contextos. El cero no niega la existencia de actividades.

**Política local del ensayo.** Se supone un único mandato externo M de R a D. Manteniendo los dos registros, se compara cada actividad con una lista cerrada que representa el alcance supuesto de M. Si contiene preparación y presentación, coinciden dos observaciones. Si solo incluye preparación, coincide una. Esta última variante deja la presentación fuera de la lista sin cambiar la procedencia registrada. El cálculo no determina si existió otro fundamento para actuar.

**Conclusión acotada.** Contar nodos de procedencia no permite contar mandatos. Para probar cobertura real faltaría enlazar las observaciones con el instrumento aplicable y comprobar su alcance y vigencia. El grafo no acredita por sí solo autorización jurídica, continuidad, caducidad ni carácter transitorio.

## Reproducción local

Guardar el [Turtle de W3C](https://github.com/w3c/ns/blob/01ef06069c77216629cd26ee85b169ec487d2f12/prov-o.ttl) como prov-o.ttl. IRI de versión http://www.w3.org/ns/prov-o-20130430, SHA-256 `7d203989f67b38bca572253942acc5a1bf24ce3ccfece16f072dcb4be2b79a96`. Python con RDFLib 7.6.0 y owlrl 7.6.2. Cierre OWL RL local. Los dos recuentos de cobertura son operaciones de conjuntos externas al razonador. No se ejecutó un validador de restricciones PROV ni se consultó un servicio.

```python
from rdflib import Graph, Namespace, RDF
from owlrl import DeductiveClosure, OWLRL_Semantics
p = Namespace('http://www.w3.org/ns/prov#')
x = Namespace('https://example.org/')
directa = (x.D, p.actedOnBehalfOf, x.R)
for n in (2, 1, 0):
    g = Graph().parse('prov-o.ttl', format='turtle')
    for d,a in [(x.d1,x.a1),(x.d2,x.a2)][:n]:
        g.add((x.D,p.qualifiedDelegation,d))
        g.add((d,p.agent,x.R))
        g.add((d,p.hadActivity,a))
    if not n:
        g.add(directa)
    antes = directa in g
    DeductiveClosure(OWLRL_Semantics).expand(g)
    nodos = set(g.objects(x.D,p.qualifiedDelegation))
    pares = {(d,a) for d in nodos for a in g.objects(d,p.hadActivity)}
    print(n, antes, directa in g, len(pares),
          sum((d,RDF.type,p.Delegation) in g for d in nodos),
          sum((a,RDF.type,p.Activity) in g for a in [x.a1,x.a2]))
    if n==2:
        for alcance in [{x.a1,x.a2},{x.a1}]:
            print(sum(a in alcance for d,a in pares))
```
