# Inventario offline para campaña E-05 de metadata/resúmenes

Estado: campaña exacta autorizada y ejecutada el 2026-12-23; la rama de #254 incorpora las 125 E1 semánticas en `piloto.csv` y conserva byte por byte las 379 filas históricas. `main` permanece en 379 filas hasta integrar el PR. No se ampliaron semillas, bibliografía ni corpus.

La autorización expresa se conserva en [`authorization.json`](authorization.json) y está ligada al SHA-256 del manifiesto de transporte. Se ejecutaron una sola vez las 19 llamadas agrupadas previstas (15 lotes de IDs + 4 lotes de DOI), sin reintentos. Todas devolvieron HTTP 200. Las 1.708 filas se conciliaron por ID/DOI exactos: 1.170 resúmenes asignables, 522 registros sin resumen, 13 coincidencias solo en DOI de `locations[]` y 3 faltantes. La reconstrucción íntegra y los 19 cuerpos de respuesta tienen hashes en sus respectivos manifiestos y ledgers. Ningún registro se excluyó por tener un resumen ni por una coincidencia solo en `locations[]`.

La propuesta semántica inicial conservó 18 E1 y 1.690 P. Tras el cotejo individual de 259 claves entregadas para el saldo de propuestas, el paquete contiene 125 E1/1.583 P en total: 59 E1 nuevas (55 respaldadas por abstract atribuible a la edición y 4 por título inequívoco) y 200 P conservadas dentro del bloque de 259. El snapshot intermedio `piloto-propuesto-438.csv` conserva el prefijo de 379 y agrega las 59 E1 nuevas; fue supersedido por `piloto-propuesto-504.csv`. La rama formaliza en el instrumento las 125 E1 semánticas vigentes sobre el mismo prefijo histórico; `main` cambia solo al fusionar #254. Cada P conserva motivo específico y mecanismo plausible que requiere texto.

| Lotes lógicos | Filas | E1 propuestas | P conservados | Resumen asignable |
|---|---:|---:|---:|---:|
| L01–L05 | 500 | 48 | 452 | 248 |
| L06–L10 | 500 | 34 | 466 | 375 |
| L11–L14 | 400 | 14 | 386 | 287 |
| L15–L18 | 308 | 29 | 279 | 260 |
| **Total semántico** | **1.708** | **125** | **1.583** | **1.170** |

## Corte y denominadores

Se inventariaron 1.969 filas pendientes antes de integrar las dos propuestas I asociadas con #253: 1.280 P de R6 y 689 de #247 (648 P y 41 D). Las 13 A del piloto se mantienen fuera de estos saldos. El saldo prospectivo comunicado para cuando esas dos I se formalicen es 1.967; el inventario conserva su corte de 1.969. Las dos obras identificadas entre las 13 consultas previas ya están excluidas del plan de consultas, por lo que el volumen planificado no vuelve a contarlas.

| Estado en el inventario | Filas | Acción prevista |
|---|---:|---|
| Consulta exacta pendiente | 1.708 | Una consulta por identidad, únicamente tras autorización |
| R6 ya consultado con resumen evaluado | 7 | No repetir |
| R6 ya consultado sin resumen | 6 | No repetir automáticamente |
| Resumen exacto ya cotejado en la tabla de resúmenes | 24 | No repetir |
| Resumen o pasaje ya registrado en la evidencia de #247 | 181 | No repetir; conservar P/D actuales |
| D preservado de #247 | 41 | No reabrir |
| Impedimento explícito sin reintento | 2 | No consultar |
| **Total** | **1.969** | |

Las 24 filas del CSV de resúmenes y las 181 filas con resumen/pasaje registrado son conjuntos no solapados en esta salida. El script comprueba estos saldos.

Los dos impedimentos son distintos: SRC-S-0704 conserva un GET 403 y está marcado `GET_403_NO_REINTENTAR`; SRC-S-0894 sigue P por fecha de publicación sin resolver y está marcado `FECHA_PUBLICACION_PENDIENTE`. Solo el primero es una denegación de acceso. Ninguno entra a los lotes.

Las 1.708 solicitudes se separaron por ruta: 1.407 con OpenAlex ID verificado y 301 con DOI exacto, sin OpenAlex ID consignado. Los 1.407 incluyen filas con y sin DOI; la respuesta comprueba el DOI cuando la fuente base lo tiene. Los 18 lotes lógicos son disjuntos y deterministas: 17 de 100 filas y uno de 8.

R6 y la cola residual de #247 no comparten ID OpenAlex ni DOI exacto en este corte. Las filas solo se cotejan por ID/DOI normalizados explícitos; no se unen por título.

## Qué representa el inventario

- R6 ya tuvo revisión individual de título en cuatro cohortes. Este paquete no repite ese cribado.
- Las 13 respuestas OpenAlex fijadas quedan fuera de consultas futuras: 7 contenían resumen y 6 no. No hay reintento.
- Los 24 resúmenes exactos previamente cotejados de #247 quedan fuera. Además, 181 filas registran un resumen/pasaje en el campo versionado de evidencia; tampoco se vuelven a consultar.
- Los 41 D no son candidatos a consulta. Las dos filas de impedimentos sin reintento se conservan como tales; no se infiere que otras menciones de “sin acceso” equivalgan a un 403.
- “Consulta pendiente” significa solamente que una llamada exacta a OpenAlex podría añadir metadata/resumen. Una respuesta, incluso con resumen, **no cambia por sí sola** P a E1/E2/I. La adjudicación exige la lectura y el criterio E-05 ya vigentes.
- El inventario no declara saturación, completitud de cobertura ni cierre de fase.

## Reproducir sin red

Desde la raíz del checkout local que contiene estos insumos:

```bash
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/construir.py build
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/construir.py verify
```

`build` solo lee CSV versionados/locales y escribe el inventario, el CSV de solicitudes condicionales, lotes y `manifest.json`. No importa cliente HTTP ni acepta una opción de ejecución. `verify` controla cantidades, rutas, manifiesto, fuentes, IDs/DOI y negativos de sustitución, duplicación, omisión e intento de promover una fila solo por tener resumen.

## Ejecución autorizada y resultado

La ejecución procesó exactamente `consultas-planificadas-si-autorizacion.csv`: 1.407 IDs y 301 DOI mediante 19 respuestas raw conservadas en `responses/raw/`. `attempts.jsonl` registra un inicio y una finalización por llamada; `response-ledger.csv` mantiene una fila por identidad y timestamps America/Mexico_City. No hubo reintentos ni fallos HTTP.

`registro-respuestas.schema.json` describe las filas de `response-ledger.csv`, que se generó para esta campaña. No se guardó el secreto de OpenAlex ni una URL con credenciales; las respuestas son registros de metadata de las 1.708 identidades fijadas.

## Entradas fijadas

`entradas/resumenes-json-exactos.csv` es una copia local de la tabla versionada de resúmenes ya evaluados. Su procedencia y SHA-256 están en `manifest.json`. Los demás insumos se leen en sus rutas actuales y sus hashes se fijan en ese mismo manifiesto. Si cambia cualquier entrada, la verificación falla hasta regenerar conscientemente el paquete.

## Transporte por lotes, aún offline

La documentación primaria de OpenAlex ([merged entities](https://help.openalex.org/api/get-single-entities/#merged-entities)) indica filtro de lista `ids.openalex` con hasta 100 IDs y documenta `meta.merged_ids` (`id` → `merge_into_id`). La documentación [Finding a work by any of its DOIs](https://help.openalex.org/data/works/dois/) y [Batch-fetching by ID](https://help.openalex.org/how-to/api-recipes/) confirma filtros DOI OR con `|` y hasta 100 valores. El transporte agrupa exactamente los 1.407 IDs en 15 GET (14×100 y uno de 7), y los 301 DOI en cuatro GET (3×100 y uno de 1): 19 transportes para 1.708 identidades, manteniendo intactos los 18 lotes de adjudicación. El campo `select` incluye `locations`. Las URL codificadas se validan offline con un límite conservador de 8.192 caracteres; la mayor del corte actual es 5.802.

Cada respuesta se reconcilia por separado contra el DOI solicitado, el DOI primario (`work.doi`) y todos los DOI de `locations[].doi`; se registra cualquier convergencia de varios DOI en una obra. Una coincidencia solo en `locations[].doi` queda como `DOI_LOCATION_ONLY_NOT_EQUIVALENT`: conserva el DOI y resumen del registro OpenAlex, pero `resumen_asignable_a_edicion=no`. Una discrepancia, ausencia o resultado ambiguo tampoco recibe un abstract como si fuera de la edición solicitada. Los IDs fusionados conservan una fila por identidad y se registran superviviente y convergencia explícita. No se une por orden, título ni conteo.

`transport-calls.csv` y `transport-membership.csv` fijan el filtro, los miembros y el campo `select` antes de cualquier red. El filtro DOI solo se construye a partir de valores individuales validados (sin `|` dentro de un DOI, sin duplicados y máximo 100); la codificación URL se prueba con caracteres sensibles. Los registros de ledger previstos separan `doi_respuesta`, `dois_locations_respuesta`, `doi_match_kind`, DOI/IDs convergentes y `resumen_asignable_a_edicion`.

`openalex_transport_runner.py --plan` solo lee el plan. `--self-test` solo ejecuta fixtures sintéticos. La ruta `--execute` exige un archivo JSON con `authorized: true`, scope `OPENALEX_E05_1708_EXACT_REQUESTS` y `plan_sha256` igual al SHA-256 del `transport-manifest.json` congelado. La autorización usada para esta ejecución consta en `authorization.json`; los fixtures siguen siendo offline.

El runner guardó cada cuerpo de respuesta en `responses/raw/<call_id>.json` y su SHA-256 en `response-ledger.csv`, con hora CDMX por identidad original. Diferencia ID directo, alias a superviviente, superviviente no devuelto, missing, ausencia de resumen, DOI/edición discrepante, error HTTP y HTTP 403. No reintenta. No transforma respuestas en dictámenes ni actualiza el piloto. En esta campaña no hubo 403 ni errores de red. Nunca imprimió cabeceras ni secretos.

Fixtures offline comprobados: dos IDs fusionados en un superviviente; DOI primario discordante; DOI solo en `locations`; dos DOI que convergen en una obra; un DOI no devuelto dentro de un lote OR; DOI ausente; resultado faltante; respuesta sin abstract; 403; límites de 100; codificación URL sensible; `select=locations`; y barrera de autorización. `network_calls: 0`. También se comprobó `--execute` sin autorización: termina antes de abrir conexión.

`ledger-cohortes.json` preserva cortes distintos: denominador fijo 2.346; 366 dictámenes formales en `main` tras #253; 13 A separadas; residual 93 = 7+6+24+41+2+13. El residual distingue 41 D, un 403 sin reintento y un impedimento de fecha; no son 93 casos bloqueados y no se suman a las 1.708 solicitudes.

### Reproducir preparación completa

```bash
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/construir.py build
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/construir.py verify
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/plan_transporte.py build
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/plan_transporte.py verify
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/openalex_transport_runner.py --self-test
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/reconstruir_respuestas.py verify
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_reconstruccion_limpia.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicar_respuestas.py --verify
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_adjudicacion_limpia.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_inventario_limpio.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/consolidar_adjudicacion_semantica.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_adjudicacion_semantica.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_manifiestos_fragmentos.py
(cd registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223 && sha256sum -c SHA256SUMS)
```

Ninguno de esos comandos hace consultas de red. `reconstruir_respuestas.py verify` reconstruye los bytes esperados en memoria y los compara con el CSV y el manifiesto congelados; no modifica los originales. `verificar_reconstruccion_limpia.py` comprueba el caso limpio y controles negativos para CSV y manifiesto corruptos; cada alteración se rechaza sin reparación ni reescritura.

## Lectura semántica ampliada de las respuestas

Sobre el snapshot original `adjudicacion-propuesta-1708.csv` (1.708 filas, 18 E1 propuestas y 1.690 P) se añadieron cuatro tablas disjuntas, una por rango de lotes. Cada fila conserva el ID/DOI, la asignación de resumen, su hash UTF-8 y una razón semántica basada en el texto capturado o, cuando no hay resumen asignable, solo en el título y estado registrados. Se distingue mecanismo central plausible, aplicación de agentes/roles funcionales, duda concreta y objeto ajeno inequívoco; las categorías describen la justificación, no son una regla automática. No se infiere inclusión I o E2 de un abstract.

La capa semántica combinada tiene 1.708 identidades exactas únicas: 125 E1 y 1.583 P. Conserva el snapshot histórico de 18 E1; 17 siguen E1 y una vuelve a P mediante override explícito y hash-ligado. Las 108 altas semánticas comprenden 49 del cotejo anterior y 59 de la revisión de 259 claves (55 por abstracts atribuibles y 4 por títulos inequívocos). Entre 1.170 respuestas con abstract asignable quedan 108 E1 y 1.062 P; entre las 538 sin resumen asignable, 17 E1 y 521 P. En la rama de #254, las 125 E1 ya se incorporan al instrumento, que pasa de 366 a 491 decisiones definitivas propuestas; `main` conserva 366 hasta la fusión.

`adjudicacion-semantica-1708.csv` une las cuatro tablas con el snapshot por `(cohorte, identidad)` y vuelve a comparar ID OpenAlex, DOI, título, hash de resumen, asignabilidad de edición y decisión fuente. `consolidar_adjudicacion_semantica.py` construye esa salida y el manifest; `verificar_adjudicacion_semantica.py` rechaza sustitución de ID/DOI, duplicación, omisión, sustitución E1 sin revisión, regresión E1 de W2647408970, excepción E1→P no válida y razón ausente. `verificar_manifiestos_fragmentos.py` coteja los hashes, cantidades y categorías de los cuatro manifiestos directamente con sus CSV actuales, valida el cuadro de saldos por lote en este README y rechaza una fila de saldo alterada. El manifest general conserva hashes de cada fragmento. Todo el análisis es offline. La capa semántica no declara cerrada fase 1.

Para inspeccionar primero el texto completo ya capturado, los candidatos de mayor potencial incluyen la asignación dinámica de roles en sistemas multi-robot (W45942704; sin DOI en el registro), la extensión de matrimonio estable a coaliciones de agentes (W49619584; DOI `10.1007/978-3-642-03251-6_1`), la reorganización dinámica de estructuras organizacionales multiagente (W2056265290; DOI `10.3724/sp.j.1001.2009.00041`), los vínculos organizacionales y roles sociales en MAS (SRC-S-1035; DOI `10.1109/kimas.2003.1245051`), y los protocolos de interacción/compromisos sociales entre agentes (W7155966901; DOI `10.1007/978-3-032-22940-3_4`). Son prioridades de lectura basadas en abstract; siguen P y no se hicieron nuevas consultas ni descargas.


### Cotejo completo de las 259 claves restantes y auditoría de prioridades

Se cotejaron las 259 claves exactas entregadas, todas únicas y presentes una vez en la campaña por identidad y lote. Se propusieron 59 E1 y se conservaron 200 P; 55 E1 se apoyan en abstract reconstruido asignable a la edición, con SHA-256 y puntero guardados, y 4 en títulos inequívocos. Los dos DOI distintos que comparten el título *E-Commerce Taxation Issues* permanecen separados. No se hicieron consultas ni descargas. `revision-propuestas-e1-259.csv` conserva fila por fila identidad, DOI, ID OpenAlex, título, SHA, motivo y localizador; `adjudicar_propuestas_e1_259.py` reproduce las decisiones. En esta rama, `piloto.csv` y `piloto-propuesto-504.csv` contienen el mismo instrumento de 504 filas; el snapshot intermedio de 438 queda como historial. `main` no cambia hasta la fusión.

El usuario entregó las 61 claves históricas, ya conciliadas con las 88 filas revisadas: 30 E1 y 31 P; las otras 27 filas son ajenas al bloque (21 E1 y 6 P) y se conservan aparte. Junto con las 259 claves nuevas, se verifican 320 identidades únicas: 89 E1 y 231 P. Las 30 E1 de las 61 están ya en la capa semántica anterior; no se suman otra vez. Entre los 125 E1 vigentes de toda la capa semántica, 89 pertenecen a las 320 y 36 quedan fuera de ese bloque, también se incluyen en el piloto propuesto porque están sustentadas por la capa semántica vigente. La revisión anterior de 88 conserva sus decisiones y se etiqueta la membresía exacta en archivos separados.

Las 274 prioridades fueron cotejadas por clave exacta: 14 ya estaban en la shortlist anterior, 20 nuevas se seleccionan para lectura dirigida y 240 no quedan como prioridad inmediata. Las 274 permanecen P; no priorizar no equivale a excluir. Seis filas de la shortlist previa están fuera del conjunto de 274 y se documentan en el manifest, no se suman.

La revisión devolvió a P, entre otros, W2647408970 (agentes que representan instalaciones en plantas virtuales dinámicas), W4411095839 (recomendador que asigna expertos a revisión), W2912402120 (ontología parte-todo), y los comparadores de coaliciones/asignación W1480865297 y W1506480526. Se conserva una revisión explícita y hash-ligada de W4411095839 a P; la decisión E1 original y el snapshot fuente permanecen intactos.

## Reproducir la revisión de 259 claves y 274 prioridades

Desde la raíz del checkout:

```bash
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/adjudicar_propuestas_e1_259.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_propuestas_259_y_prioridades_274.py
```

La segunda orden verifica claves exactas, título/ID/DOI/SHA contra snapshot, decisiones, piloto propuesto, y los 274 estados de prioridad. Rechaza sustitución, duplicación, omisión, cambio de categoría, hash falso, prefijo alterado, sufijo truncado y prioridad sustituida. La primera orden no usa red y es repetible byte por byte. La membresía de las 61 claves históricas queda explícita en `propuestas-e1-61-historicas-entrada.csv` y se verifica frente a las 88 filas por identidad exacta.


## Conciliación local final de E1 y piloto propuesto

La entrada exacta de 61 claves y la lista de 259 se verifican por `(lote, identidad)`, con unión de 320 claves únicas. El bloque de 61 aporta 30 E1/31 P; el de 259, 59 E1/200 P; por tanto, las 320 suman 89 E1/231 P. Las otras 27 filas de la tabla de 88 están fuera de ese universo (21 E1/6 P). No se usa título como clave ni se une por nombre parecido.

La capa semántica vigente conserva 66 E1 anteriores y añade 59, para 125 E1/1.583 P de 1.708. Las 30 E1 históricas de las 61 ya pertenecen a esas 66; no se duplican. De las 125 E1 vigentes, 89 pertenecen al bloque de 320 y 36 a otros registros válidos de la misma capa. La rama incorpora las 125 al instrumento: 379 filas históricas más 125 E1 = 504. Las 379 filas iniciales son byte idénticas. Se encontraron cero DOI esperados duplicados entre las 125, cero alias de identidad sin resolver y cero ID de esas E1 ya presentes en el piloto; no se deduplicó por título. Las P siguen pendientes, no exclusiones.

Ejecutar el generador y verificador:

```bash
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/construir_piloto_propuesto_504.py
python registro-investigacion/replicacion/fase-1-roles/campana-metadata-e05-pd-1969-local-20261223/verificar_piloto_propuesto_504.py
```

El verificador rechaza sustitución, duplicación y omisión de claves en ambos bloques, cambio de decisión, E1 previa omitida del piloto, prefijo alterado, DOI duplicado, pérdida de E1 histórica, diferencia entre propuesta y `piloto.csv` y alteración de categorías. En esta rama, el instrumento contiene 75 I, 406 E1, 7 E2, 3 D y 13 A; las categorías suman 504 filas. I+E1+E2+D producen 491 decisiones definitivas propuestas y 1.855 pendientes del denominador fijo 2.346. Las 13 A no se suman como decisiones. `main` conserva las 366 decisiones hasta integrar el PR. No se declara cierre ni saturación.
