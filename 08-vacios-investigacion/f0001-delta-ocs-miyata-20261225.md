# F-0001 · Discriminación de unidades mediante OCS y Miyata

25-12-2026 · [#3, tabla de cuatro pruebas](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8058816165) · [R/R′](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8058637258) · [delta de lectura](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8062348876).

**Alcance:** contraste de dos fuentes ya incluidas parcialmente: [SRC-0176, OCS OWL v1-002](../02-bibliografia/SRC-0176.md) y [SRC-0177, Miyata](../02-bibliografia/SRC-0177.md), preprint de 2026. La comparación precisa las pruebas de reinscripción, vacancia, homonimia y participación simultánea; no transforma el hallazgo en axioma ni decide equivalencia entre marcos. No añade fuentes ni decisiones E-05.

## Evidencia y límites

| Prueba | Evidencia de fuente, localizador | Interpretación acotada | Qué permanece indeterminado |
|---|---|---|---|
| Vacancia | Miyata §5 p.4, posiciones vacantes/disputadas, disolución y reintegración | Vacancia y disputa no son meros registros ausentes, ni equivalen a disolución | Evidencia suficiente de vacancia real; identidad de una asignación individual |
| Reinscripción discontinua | Miyata §5 y §5.2 p.4, cambio de expectativas y anclaje frente a continuidad nominal | El rótulo y el portador constantes no acreditan continuidad de la unidad del rol | Persistencia del particular BFO o del tipo gUFO tras interrupción; semántica temporal de DnS |
| R frente a R′ | OCS v1-002, OWL ll.464–470,1074–1079,1254–1258,1285–1290,1554–1558,1351–1356,2130–2134 | Declarar qué relación y qué intervalo acredita un documento. La rectificación de M1 sin baja efectiva no acredita por sí una segunda asignación | Identidad del rol en dos episodios acreditados; vigencia jurídica y condiciones de alta/rectificación |
| Participación simultánea | OCS OWL ll.1351–1356 y 2130–2134, propiedades de participación; ll.8700–8704, clase Social_Role bajo BFO Role; ll.4090–4104, Authority dentro de la jerarquía de disposiciones | No equiparar participar, pertenecer, ser titular y ejercer una facultad. Las categorías y propiedades están declaradas por separado | Prueba del ejercicio o la potestad de un individuo; semántica completa con importaciones/razonador |
| Homonimia contextual | Miyata §4 p.3, §5.2 p.4, §6 pp.5–6 | El anclaje, la fijación y las expectativas de una posición pueden diferir pese a un nombre idéntico | Regla de identidad formal universal; igualdad de tipos, particulares y conceptos definidos |

La lectura de OCS es **estática** y distingue propiedades inversas de membresía formal/informal y de participación, una clase de rol bajo BFO Role, y una clase de autoridad bajo disposición; no son todas relaciones del mismo tipo. `belongsTo` declara simetría e inversa con `hasMember` (ll.464–470); no se interpreta como asimetría institucional, asignación vigente o mandato. No se ha probado disyunción lógica ni se afirma un resultado de razonamiento con las importaciones. Miyata aporta un contraste conceptual; la condición de preprint y la falta de revisión por pares acreditada limitan las inferencias.

## Regla de lectura de las pruebas, no axioma

El discriminante documental es la relación acreditada, su contexto, el acto y la evidencia de vigencia, terminación o rectificación. No usar el conteo de documentos, nombres o participaciones como conteo universal de roles o asignaciones. En R se acreditan dos altas separadas por baja; en R′ se acredita una rectificación documental sin baja efectiva. La diferencia documental no decide la identidad ontológica entre marcos. El [ensayo H de homonimia](../registro-investigacion/replicacion/fase-1-roles/f0001-homonimia-definicion-reutilizacion-20261225/README.md) prueba un caso sintético de diferencia entre concepto definido y reutilización; no valida empíricamente la ontología.

## Consecuencia para F-0001

El aporte neto es discriminación de unidades, no unificación. Se mantienen indeterminadas las celdas sobre identidad del particular tras interrupción (BFO), conteo de tipos/portadores/instancias (gUFO), semántica temporal de `played-by` (DnS) y las tres facetas de Toyoshima. No se propaga el delta donde no hay evidencia de fuente. Los [cuatro límites fundacionales conciliados](https://github.com/xiidigital/PartyRole-Spec/issues/3#issuecomment-8059295136) permanecen explícitos; no se resuelve custodia de esas manifestaciones ni sus micro-localizadores mediante OCS o Miyata. F-0001 continúa provisional, #3 abierta. E-05, piloto y fuentes intactos.
