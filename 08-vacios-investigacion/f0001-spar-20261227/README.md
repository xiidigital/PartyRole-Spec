# F-0001 · ¿Qué identifica una situación temporal en PRO y PSO?

Adenda provisional de [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) sobre [#426](https://github.com/xiidigital/PartyRole-Spec/commit/974a15085c0248c93fe8f993dee838965c4c675e). La unicidad del portador dentro de una situación deja abierta la identidad de dos situaciones con atributos coincidentes. PSO permite además representar el evento de adquisición y el de pérdida con relaciones distintas. Esta distinción interesa para analizar una baja y un reingreso.

## Fuentes y método

David Shotton y Silvio Peroni, con contribución de Sebastian Barzaghi. Copias íntegras, sin cambios, bajo [Creative Commons Atribución 4.0 Internacional](https://creativecommons.org/licenses/by/4.0/legalcode). Las licencias se declaran en cada ontología. El análisis es propio.

| Original oficial del 12 de noviembre de 2026 | Copia local y evidencia de versión |
|---|---|
| [The Publishing Roles Ontology (PRO) 1.6.3](https://github.com/SPAROntologies/pro/blob/422e367590080c4fc6c2aecc446e19fad9c03e58/docs/2026-11-12/pro.ttl) | [SRC-0416](../../ref/pub/SRC-0416_pro-1.6.3.ttl#L73-L77) · [licencia, fecha, importaciones y versión](../../ref/pub/SRC-0416_pro-1.6.3.ttl#L239-L257) |
| [The Publishing Status Ontology (PSO) 1.8.3](https://github.com/SPAROntologies/pso/blob/0395b66315e3b0537456f2cd8e66a7057aae641b/docs/2026-11-12/pso.ttl) | [SRC-0417](../../ref/pub/SRC-0417_pso-1.8.3.ttl#L78-L82) · [licencia, fecha, importaciones y versión](../../ref/pub/SRC-0417_pso-1.8.3.ttl#L259-L279) |

El 27-12-2026 hacia las 04:53 UTC se localizaron los repositorios de SPAROntologies con las cadenas `SPAR ontologies Publishing Roles Ontology PRO official GitHub owl license RoleInTime` y `SPAR ontologies Publishing Status Ontology PSO official Github owl license StatusInTime`. Para cada repositorio se fijó HEAD por GitHub y se consultó su contenido en esa revisión (raíz, README.md, docs, docs/2026-11-12, Turtle fechado y suma oficial en docs). Se eligió la serialización fechada porque el directorio coincide por objeto Git con docs/current y los bytes coinciden con la suma publicada para current. El [manifiesto](manifest.json) fija URI, versiones, rutas, tamaños, objetos Git y SHA-256. Los DOI FAIRsharing son metadatos del registro. La referencia bibliográfica de 2012 en ambos archivos no acredita la versión de entonces ni una lectura del artículo.

En la base se buscaron sin distinción de mayúsculas `purl.org/spar/(pro|pso)\b|Publishing (Roles|Status) Ontology` y los términos `RoleInTime` y `StatusInTime`. La comprobación de catálogo, ref/pub y registros localizó el uso en Ahmed sin encontrar estas serializaciones autónomas. El alcance del negativo se limita al corte revisado.

## Evidencia local

Las líneas corresponden a las copias anteriores. Se leen declaraciones y restricciones de clase por separado de comentarios, ejemplos y notas. Las flechas parten del sujeto. No se resolvieron importaciones FOAF, TVC o participación ni se ejecutó un razonador.

| Relación | PRO | PSO |
|---|---|---|
| Situación y valor | `RoleInTime` es subclase de `tvc:ValueInTime`. Situación → `withRole` → `Role`, inversa `isRoleIn`. La existencia y la funcionalidad dan exactamente un rol. `PublishingRole` especializa `Role` sin agotar el rango (623–639, 972–986, 1058–1071, 1101–1152). | `StatusInTime` es subclase de `tvc:ValueInTime`. Situación → `withStatus` → `Status`, inversa `isStatusIn`. Se exige al menos un estado. No hay máximo local declarado para esta propiedad. `PublicationStatus` y `ArticleProcessingChargeStatus` especializan `Status` (620–634, 1058–1071, 1087–1100, 1130–1204). |
| Portador | Agente → `holdsRoleInTime` → situación, inversa `isHeldBy`. Cardinalidad cualificada uno sobre `foaf:Agent` y rango agente. Un mismo portador puede figurar en varias situaciones (529–543, 942–955, 1124–1127). | Objeto portador → `holdsStatusInTime` → situación, inversa `isStatusHeldBy`. Cardinalidad uno sin cualificar. La nota habla de documento, pero la propiedad local no exige rango `foaf:Document` ni `part:Object` (937–949, 967–980, 1178–1189). |
| Contexto y evento | Situación → `relatesToEntity` → al menos una entidad, inversa `isRelatedToRoleInTime`. Hay pares inversos específicos para documento y organización. `relatesToPerson` e `isPersonContextFor` especializan las direcciones generales sin declaración recíproca específica (568–620, 783–798, 873–906, 1009–1025, 1074–1087, 1128–1130). | Situación → `isAcquiredAsConsequenceOf` → al menos un `part:Event`. Situación → `isLostAsConsequenceOf` → evento sin mínimo local. Inversas respectivas `resultsInAcquiring` y `resultsInLosing`. Ambas relaciones hacia eventos especializan `tvc:withinContext` (750–779, 952–964, 1043–1055, 1163–1181). |

**Tiempo.** En ambos casos la situación exige algún intervalo por `tvc:atTime`. Todos sus valores deben ser intervalos cuyos valores de `ti:hasIntervalDate`, si existen, sean `xsd:dateTime`. Esto deja abierta la falta de fechas explícitas. La propiedad funcional escrita es `tisit:atTime`, con URI distinta. No se traslada esa unicidad a `tvc:atTime` (PRO 12–14, 843–847, 992–996, 1112–1120 y PSO 13–15, 894–898, 1074–1078, 1166–1174). La nota PRO 1133–1137 califica el intervalo de opcional. La restricción existencial sigue vigente aunque falte una fecha o un intervalo nombrado.

**Diferencia de tipado.** PRO 916–921 declara dominio `tvc:ValueInTime` para `tvc:withValue`. PSO 1020–1025 declara ese tipo como rango. Por subpropiedad, en PSO el objeto de `withStatus` queda tipado también como `tvc:ValueInTime`. Esto no identifica el valor con la situación concreta. No se armonizaron ambos grafos.

## Interpretación y casos discriminantes

- **Dos registros R y R′ con igual agente, rol, contexto e intervalo.** En estos dos archivos no se declara clave OWL, funcionalidad inversa ni disjunción de clases que decida su identidad. Bajo mundo abierto dos nombres no garantizan diferencia. Dos nombres de portador en una misma situación con cardinalidad uno pueden designar al mismo individuo. A la inversa, repetir portador no obliga a fusionar situaciones. Esto deja pendientes homonimia, simultaneidad efectiva, rectificación y reingreso.
- **Vacancia.** Una situación de estas clases requiere portador incluso cuando la ficha lo omite. Una posición desocupada necesita evidencia distinta. El tipo de rol por sí solo tampoco prueba que haya una posición vacante.
- **Baja y recuperación.** PSO permite vincular eventos de ambas clases de cambio, sin exigir pérdida, eventos distintos, orden entre ellos ni una relación que determine el estado sucesor. La adquisición de un estado editorial no acredita ejercicio del rol, nombramiento o autoridad. PRO contextualiza la adscripción sin exigir aquí un acto de ejercicio.

La [lectura registrada de Ahmed, SRC-0297](../actualizacion-sintesis-198i-20261226.md#L96) (§5.5.2, pp. 156–162, figs. 5.13–5.14 y §5.6, pp. 179 y 181) ya separaba agente, rol, instancia, intervalo y contexto al aplicar PRO. Frente a [#339](../f0001-contraste-338-20261225.md#L7) se precisan ahora las restricciones locales de 2026 sin retrotraerlas a Ahmed. Frente a [#419](../f0001-contraste-3-propuestas-20261227.md), el índice de instancia de SRC-0413 y las condiciones de adopción de SRC-0414 siguen siendo discriminantes distintos de la cardinalidad de portador. El contexto de SRC-0415 tampoco proporciona aquí una clave de continuidad. No se establece equivalencia ni independencia teórica entre esos modelos.

**Límite del corte.** Dos complementos documentales fuera de E-05. Se preservan 797/2346, 1549 P/A y 292 I de 875 filas del piloto. F-0001 sigue provisional. Queda por identificar evidencia que distinga rectificación y nueva asignación después de una baja. Sin inferencia de saturación.

Desde la raíz, `python3 08-vacios-investigacion/f0001-spar-20261227/verificar.py` coteja bytes, anclas congeladas y controles negativos sin red. Requiere el objeto Git de #426. Verifica integridad y marcas textuales, sin validar consistencia OWL.
