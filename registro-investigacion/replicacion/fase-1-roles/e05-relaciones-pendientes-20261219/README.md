# PR-12 · Recuperación E-05 de las 16 combinaciones pendientes

## Alcance y resultado de este corte

Este paquete cubre exclusivamente las ocho cadenas autorizadas en OpenAlex y Crossref. Conserva la consulta literal, los parámetros saneados, la fecha de captura en CDMX, el total declarado, el bruto por página, los campos permitidos y el cribado por título. No ejecuta Scopus, búsquedas de citas ni otras cadenas, y no modifica el protocolo.

La rama `pr-12-e05-first-relations-page-20261219` continúa el [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240), vinculado a [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131). El entorno quedó listo con 30 GB libres; la identidad del conector GitHub se verificó como `cesarbenjamindotnet`. La variable de OpenAlex se verificó solo como presente, sin leer ni registrar el valor.

**Resultado:** las 16 combinaciones proveedor×consulta están documentadas con respuesta, filas —o cero real—, cribado y condición de parada E-05. OpenAlex aporta 441 filas y 20 apariciones P; Crossref aporta 900 filas y 38 apariciones P. Las 58 apariciones P son candidatas por título para evaluación posterior, no obras incluidas. Los ocho HTTP 400 iniciales de OpenAlex se conservan como historial de sintaxis incorrecta; la forma del filtro se corrigió y funcionó. No se adjudicó inclusión formal.

| N.º | Consulta literal | OpenAlex: páginas / filas / obras por DOI o clave / P | Parada OpenAlex | Crossref: páginas / filas / obras por DOI o clave / P | Parada Crossref |
|---:|---|---|---|---|---|
| 1 | `"rol social" ontología` | 1 / 2 / 2 / 0 | total 2; agotamiento real | 1 / 100 / 100 / 0 | página 1: 0/100 P |
| 2 | `"identity" "individuation" ontology` | 1 / 100 / 100 / 3 | página 1: 3/100 P | 1 / 100 / 100 / 1 | página 1: 1/100 P; páginas 2–3 separadas como sobrelectura |
| 3 | `"agent" "organizational ontology"` | 1 / 18 / 18 / 8 | total 18; agotamiento real | 2 / 200 / 200 / 27 | página 2: 7/100 P; páginas 3–5 separadas como sobrelectura |
| 4 | `"identidad" "modelado conceptual"` | 1 / 0 / 0 / 0 | total 0; cero real | 1 / 100 / 100 / 0 | página 1: 0/100 P |
| 5 | `"party relationship" model` | 1 / 100 / 100 / 4 | total 141; página 1: 4/100 P | 1 / 100 / 100 / 3 | página 1: 3/100 P; páginas 2–5 preliminares separadas |
| 6 | `"party role" model` | 1 / 100 / 100 / 2 | página 1: 2/100 P | 1 / 100 / 100 / 0 | página 1: 0/100 P |
| 7 | `"participation" "foundational ontology"` | 1 / 21 / 21 / 1 | total 21; agotamiento real | 1 / 100 / 100 / 7 | página 1: 7/100 P; página 2 separada como sobrelectura |
| 8 | `"participación" ontología` | 1 / 100 / 100 / 2 | total 169; página 1: 2/100 P | 1 / 100 / 100 / 0 | página 1: 0/100 P |

Los 58 renglones P —20 OpenAlex y 38 Crossref— son **candidatos por título para evaluación posterior**, no obras incluidas. Las filas y las obras no son unidades equivalentes: cada archivo por celda conserva su ordinal y procedencia; el verificador agrupa por DOI o, cuando falta, título, autor inicial y año. Tampoco se suman filas repetidas entre consultas o proveedores como obras distintas.

## Protocolo aplicado

Para OpenAlex, E-05 requiere que `title_and_abstract.search` vaya dentro del parámetro `filter`, junto con el corte: `filter=to_publication_date:2026-12-12,title_and_abstract.search:<cadena literal>`, `per_page=100` y cursor inicial `*`. Los ocho HTTP 400 iniciales se debieron a que el cliente envió `title_and_abstract.search` como parámetro independiente. Sus recibos se conservan aparte y su causa quedó corregida. Las ocho consultas se repitieron con la sintaxis exacta, construida con `urlencode`; se obtuvo HTTP 200 en las ocho. La clave de API viajó solo en el encabezado Bearer; no aparece en URL, recibos ni registros. La forma del filtro coincide con la [documentación de búsqueda](https://help.openalex.org/api/searching/) y la [documentación de filtros](https://help.openalex.org/api/filtering/).

Para Crossref se usó `/works` con `query.title=<cadena literal>`, `filter=until-pub-date:2026-12-12`, `rows=100`, cursor inicial `*`, `sort=score` y `order=desc`. El total se registra por celda/página. Cada CSV conserva solo proveedor, consulta literal, página, ordinal, ID del proveedor, DOI, título, año, autor inicial, clasificación y razón. No se publican cursores opacos.

El cribado de página distingue:

- `PERTINENTE_TITULO`: el título identifica un artefacto o modelo formal y un concepto del alcance con transferencia plausible a parties, roles o participación.
- `DUDOSO_TITULO`: menciona un concepto cercano, pero el título no permite confirmar un mecanismo formal transferible. No cuenta como pertinente para la parada.
- `AJENO_TITULO`: el título no muestra aporte técnico transferible al alcance.

La etiqueta se asigna al título y los metadatos disponibles; no prueba contenido, inclusión ni equivalencia entre obras. Las expectativas socioculturales o la aparición aislada de “party”, “role”, “relationship”, “model” u “ontology” no bastan por sí solas. Se conserva la incertidumbre como dudosa cuando el título apunta al tema sin exponer mecanismo.

### Revisión de `"party relationship" model`

La corrida de reemplazo Crossref conservaba inicialmente cinco páginas de 100. Su cribado automático inicial produjo falsos positivos y alcanzó el límite de 500 antes de revisión. Al revisar el título de la página 1 se confirmó P=3, D=20 y A=77. P corresponden a los ordinales 21 (“A multi-party contract model”), 38 (“A Systemic Approach to Multi-Party Relationship Modeling”) y 83 (“MET: Multi-party E-Commerce Transaction Model”): cada uno formula en el título un modelo de relaciones/partes o transacciones multipartitas. Se dejan dudosos los ordinales 1, 2, 6, 8, 9, 23, 27, 28, 30, 32, 35, 42, 49, 59, 61, 63, 70, 75, 88 y 93; no se cuentan como P. El ordinal 49, “Affirming the research party reference model”, permanece dudoso: el título menciona un modelo de referencia, pero no permite determinar qué significa “party” ni qué relación representa. La segunda lectura también lo mantiene D, como el CSV, recibo y cruce originales. La página 1 cumple la parada E-05; las filas de páginas 2–5 se conservan en `datos/crossref-05-preliminar.csv`, con su recibo histórico, pero fuera del conjunto válido.

## Datos y reproducción

- `datos/openalex-NN.json`: captura válida, parámetros saneados, campos permitidos, cribado y recibo por página.
- `datos/crossref-NN.csv` / `.json`: filas y recibo de las páginas que cuentan para E-05.
- `datos/crossref-NN-excedente.csv` / `.json`: páginas ya descargadas que, tras corregir el cribado, quedaron más allá de la primera parada. Se conservan sin borrado y no entran a los conteos válidos.
- `datos/crossref-05-preliminar.csv` / `.json`: captura original de 500 filas antes de la revisión. No cuenta para la corrida reemplazo válida.
- `capturar_openalex.py`: captura una página, la guarda antes del cribado y espera la decisión humana P/D/A para detener o solicitar el siguiente cursor; nunca registra el cursor opaco.
- `recuperar.py`: bloqueo de la paginación automática preliminar; no consulta proveedores.
- Los recibos `datos/openalex-NN-http400.json` preservan los errores iniciales de forma separada; no cuentan como celdas ni como resultados cero.
- Los recibos de excedente de las celdas 2, 3 y 7 conservan total declarado, estado HTTP y bruto por página. Su hora exacta por página no quedó preservada durante la segmentación correctiva y se señala como no conservada; no se inventa. El recibo de la sobrelectura Crossref-05 preserva sus cinco horas de captura.
- `verificar.py`: verificador offline de estructura, errores, conteos por página, separación de excedentes y parada E-05.

Para repetir solo la comprobación local, desde este directorio:

```sh
python verificar.py
```

```mermaid
flowchart TD
  A[8 cadenas exactas × 2 proveedores] --> B{Proveedor}
  B -->|OpenAlex| C[filter incluye fecha y title_and_abstract.search]
  B -->|Crossref| D[Recuperar página y conservar recibo]
  D --> E[Revisar títulos: P / D / A]
  E --> F{Página completa con P < 10 %?}
  F -->|Sí| G[Detener la celda]
  F -->|No| H[Continuar solo tras revisar esa página]
  E --> I[Separar obras, filas y candidatos]
```

## Excepción y siguiente paso

Las ocho celdas OpenAlex ya tienen una página válida y una condición E-05 comprobada: páginas 1 completas con P menor a 10 % o agotamiento real antes de 100 filas. Crossref conserva sus ocho paradas E-05. El verificador offline pasa sobre las 16 celdas. No se consultaron resúmenes/textos completos ni se adjudicó inclusión formal.

## Conciliación de cobertura: 22 combinaciones

Se añadieron las seis combinaciones integradas en `main` a las 16 de este borrador. La línea base se fijó en `main` `8c9785b2907fdf7841b778afcf1a26d377f60db0`; las cuatro celdas de `role` + modelado conceptual provienen del paquete integrado por [#183](https://github.com/xiidigital/PartyRole-Spec/pull/183) (head verificado `b036e885e5c8d745ba9c9ffb07a5327d31451ca7`). Las otras dos son "social roles" ontology en ambos proveedores, documentadas por [#182](https://github.com/xiidigital/PartyRole-Spec/pull/182), con dos páginas OpenAlex (continuación HTTP 200 de consultas.json) y una Crossref. La matriz incluye consulta, proveedor, total declarado, páginas, bruto, etiquetas P/D/A, condición de parada y recibo o ruta de procedencia por celda.

| Grupo | Celdas | Filas de proveedor | P por título | D | A |
|---|---:|---:|---:|---:|---:|
| Integradas en main | 6 | 900 | 66 | 367 | 467 |
| En borrador #240 | 16 | 1 341 | 58 | 645 | 638 |
| Total conciliado | 22 | 2 241 | 124 | 1 012 | 1 105 |

Las cifras P/D/A de `matriz-22-combinaciones.csv` son sumas de los conteos de página de recibos/resúmenes históricos. Las columnas `P_cruce`, `D_cruce` y `A_cruce` muestran el corte recalculado desde las etiquetas de fila; las 22 celdas coinciden en ambos cortes. `auditoria-etiquetas-por-pagina.csv` registra fuente de conteo, archivo con la lectura/clasificación de filas, recibo, cruce y deltas por cada una de las 26 páginas. Todos los deltas son cero. Los enlaces de la matriz apuntan a un archivo individual por campo; no concatenan rutas. Para OpenAlex `"social roles" ontology`, el resumen histórico da p1 22/33/45 y p2 0/10/90 (P/D/A); las etiquetas de filas derivadas de `decisiones.json` en p1 y del CSV clasificado en p2 dan exactamente lo mismo. No hay diferencia histórica de D/A en esa celda.

La cifra anterior del README y del primer comentario de #131 (931 D/1,186 A) no está respaldada por conteos por página ni por el cruce de filas. Subestimaba D y sobrestimaba A en 81 en el agregado de las 16 celdas nuevas. No corresponde a una clasificación histórica distinta ni a una divergencia entre matriz y cruce. Los valores respaldados por los recibos y filas son 645 D/638 A para el lote nuevo y 1,012 D/1,105 A en las 22 celdas. Se añadió un control negativo que intercambia D/A en una página no simétrica (OpenAlex `"social roles"` p1, 22/33/45) y confirma que el verificador detecta el intercambio.

Las 2,241 filas son apariciones por proveedor, consulta y página; no son 2,241 obras. `cruce-filas-validas-22.csv` conserva cada ocurrencia, su etiqueta, motivo, identificador/DOI, ordinal, fuente y grupo de cruce. La clave primaria es DOI normalizado; si falta DOI se usa título, autor inicial y año normalizados. El cruce produce 1,915 claves de agrupación (no 1,915 obras comprobadas) y 326 ocurrencias adicionales en grupos repetidos. En las 58 apariciones P nuevas hay 57 claves; la repetición primaria verificada es `10.1007/978-3-642-29764-9_17`, OpenAlex-05 ordinal 5 y Crossref-05 ordinal 38. No se extrapola ese resultado al conjunto global.

Solo cuentan las filas E-05 válidas. Las páginas excedentes Crossref `02`, `03`, `05` y `07`, el lote preliminar de Crossref-05 y los ocho recibos HTTP 400 de OpenAlex permanecen excluidos. OpenAlex-04 contiene cero filas por respuesta vacía real y no es error. Todas las 22 celdas mantienen su condición de parada; las filas P son candidatas por título, las D siguen pendientes y A describe únicamente el cribado titular. No se cambió ninguna D a exclusión definitiva y no se decide inclusión.

La validación de integridad de cobertura no significa que se haya adjudicado una segunda clasificación final. El [registro aditivo de segunda lectura](registro-segunda-lectura.csv) conserva las 659 filas anteriores como prefijo byte a byte y añade 472 apariciones remitidas en los comentarios [7879356228](https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879356228) y [7879597501](https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879597501). Total: **1.131 apariciones en 20 celdas con casos**, más las dos celdas sin casos aplicables; **22/22 cubiertas en esta etapa**. Cada fila conserva proveedor/celda/página/ordinal, identidad de origen, etiqueta original, propuesta no final, razón y comentario fijado. La unión D + cada décimo ordinal mantiene ambos indicadores cuando se solapan.

Las 131 apariciones históricas de "social roles" ontology provienen únicamente del cruce de filas versionado. OpenAlex aporta 61 (41 p1 y 20 p2); Crossref, 70. No se modifican las etiquetas ni los archivos históricos. El comentario de las tres celdas restantes aporta 341: Crossref-02 98, OpenAlex-02 84 y Crossref-03 159. No se hicieron consultas nuevas.

**Relectura homogénea de parada, Crossref-03 p2:** la [adenda de rúbrica titular](adenda-rubrica-titular-crossref03-p2.md) y la [matriz de 100 filas](dictamen-titular-crossref03-p2.csv) aplican la misma rúbrica solo al título y a toda la página p2. Mantienen aparte las etiquetas de origen **7 P / 83 D / 10 A** y el nuevo dictamen titular **11 P / 44 D / 45 A**. El numerador del dictamen es 11/100.

La rúbrica exige que el título nombre un mecanismo técnico/formal que organice o conecte participantes —estructura, jerarquía, workflow/composición, coordinación, negociación, incentivos o control— para P. La mera presencia de “agent”, “organization” u “ontology” no basta. D conserva la duda, sin excluir; A se reserva para aplicaciones, artefactos, dominios o temas sin estructura de participantes visible. Bajo E-05, el dictamen homogéneo 11/100 no cumpliría la parada de menos de 10 %; p2 no sería parada si se adoptara esta relectura. El resultado es una adenda de dictamen: no sobreescribe el corte histórico de 7/100, no declara formalmente modificada la parada y no ejecuta ni autoriza p3.

La matriz reexamina las siete P de origen: conserva #169 y #183, y deja como D #147, #155, #156, #164 y #184 porque sus títulos no explicitan un mecanismo de participantes. De las diez candidatas D→P anteriores, sostiene siete (#115, #126, #127, #130, #191, #196 y #200), mantiene D en #118, #190 y #199, y detecta además mecanismos titulares explícitos en #189 y #194. Cada una de las 100 filas tiene razón y conserva título, ID, DOI y etiqueta original. Ninguna usa texto completo.

Las comprobaciones documentales de comentarios previos se mantienen separadas del numerador: #147 tiene un cotejo textual reportado; #190/#196, pasajes reproducidos; #115, un pasaje localizado que no se reabrió; #118/#126, resúmenes; y las otras candidatas y seis P originales no tienen cotejo textual equivalente reportado. Esto informa la pertinencia a texto completo, pero no altera el dictamen titular.

**Reconstrucción condicional de páginas excedentes:** si se adoptara p2=11/100, las p3–p5 ya archivadas fueron reexaminadas por título con la misma rúbrica, sin reconsulta. Dan **26/100, 22/100 y 31/100 P**; ninguna queda bajo 10 %, así que la secuencia condicional llegaría al máximo de 500 filas al terminar p5. La [adenda condicional](adenda-condicional-crossref03-excedente.md) y la [matriz de 300 excedentes](dictamen-condicional-crossref03-excedente.csv) distinguen los nuevos dictámenes de las etiquetas originales y de las 2.241 filas E-05 operativas. No se ratifica la parada histórica ni se agregan estas filas al corpus válido.

El CSV y recibo de excedentes conservan HTTP 200 y 100 filas por página, pero no la hora exacta ni los cursores originales; no se reconstruyen. El escenario llega al límite de 500, no a agotamiento real, y no existe p6 guardada. No se infiere su numerador ni se extrapola a partir de p3–p5.

Los dos casos sin filas secundarias no se representan como revisiones de cero filas: OpenAlex-01 tiene dos A y ningún D ni décimo ordinal; OpenAlex-04 es un cero real, sin filas. Las 1.131 apariciones no son obras únicas ni decisiones finales de inclusión/exclusión. Se conservan todos los controles y casos no listados con su etiqueta de origen. La raíz mantiene lecturas independientes fuera de este corte; no se duplican en el paquete.

| Estado | Celda y consulta | Filas y orden guardado | P/D/A por página | D / M10 / ∩ / unión |
|---|---|---|---|---:|
| Cubierta | OpenAlex · histórico "social roles" ontology | p1 #1–100; p2 #1–100 | p1 22/33/45; p2 0/10/90 | 43 / 20 / 2 / 61 |
| Cubierta | Crossref · histórico "social roles" ontology | p1 #1–100 | p1 7/67/26 | 67 / 10 / 7 / 70 |
| Cubierta | OpenAlex · histórico "role" "conceptual modelling" | p1 #1–100; p2 #1–100 | p1 12/60/28; p2 4/58/38 | 118 / 20 / 15 / 123 |
| Cubierta | Crossref · histórico "role" "conceptual modelling" | p1 #1–100 | p1 1/14/85 | 14 / 10 / 1 / 23 |
| Cubierta | OpenAlex · histórico "role" "conceptual modeling" | p1 #1–100; p2 #1–100 | p1 12/60/28; p2 4/58/38 | 118 / 20 / 15 / 123 |
| Cubierta | Crossref · histórico "role" "conceptual modeling" | p1 #1–100 | p1 4/7/89 | 7 / 10 / 0 / 17 |
| Cubierta | Crossref-01 · "rol social" ontología | p1 #1–100 | p1 0/18/82 | 18 / 10 / 2 / 26 |
| Sin casos aplicables | OpenAlex-01 · "rol social" ontología | p1 #1–2 | p1 0/0/2 | 0 / 0 / 0 / 0 |
| Cubierta | Crossref-02 · "identity" "individuation" ontology | p1 #1–100 | p1 1/98/1 | 98 / 10 / 10 / 98 |
| Cubierta | OpenAlex-02 · "identity" "individuation" ontology | p1 #1–100 | p1 3/82/15 | 82 / 10 / 8 / 84 |
| Cubierta · parada histórica p2=7/100; relectura homogénea 11/100 no adjudicada | Crossref-03 · "agent" "organizational ontology" | p1 #1–100; p2 #101–200 | p1 20/72/8; p2 7/83/10 | 155 / 20 / 16 / 159 |
| Cubierta | OpenAlex-03 · "agent" "organizational ontology" | p1 #1–18 | p1 8/9/1 | 9 / 1 / 1 / 9 |
| Cubierta | Crossref-04 · "identidad" "modelado conceptual" | p1 #1–100 | p1 0/58/42 | 58 / 10 / 7 / 61 |
| Sin casos aplicables | OpenAlex-04 · "identidad" "modelado conceptual" | cero filas; sin ordinal | vacío real | 0 |
| Cubierta | Crossref-08 · "participación" ontología | p1 #1–100 | p1 0/6/94 | 6 / 10 / 0 / 16 |
| Cubierta | OpenAlex-08 · "participación" ontología | p1 #1–100 | p1 2/26/72 | 26 / 10 / 1 / 35 |

Las 472 apariciones nuevas se desglosan en 131 históricas (61 OpenAlex + 70 Crossref) y 341 E-05 (Crossref-02 98 + OpenAlex-02 84 + Crossref-03 159). Las etiquetas originales de las 22 combinaciones permanecen idénticas a **2,241/124/1,012/1,105/1,915**; son cifras del corte E-05, independientes del número de apariciones de segunda lectura. Las propuestas para D→P/D→A se conservan como hipótesis de cribado titular y no reemplazan la decisión original.

### Reproducción offline y controles

Desde esta carpeta, con Python 3:

```sh
python3 conciliar_22.py
python3 -B verificar_22.py
python3 -B regenerar_dictamen_crossref03_p2.py
python3 -B regenerar_condicional_crossref03_excedente.py
python3 -B verificar_condicional_crossref03.py
python3 -B probar_condicional_crossref03.py
python3 reproducir_22.py
python3 -B probar_verificador_lectura.py
```

La etiqueta de esta prueba es **integridad de cobertura**, no segunda clasificación. `conciliar_22.py` solo escribe los tres productos cuando se ejecuta como programa; importar sus helpers puros no produce archivos. `verificar_22.py` solo lee los seis CSV protegidos, filas y recibos y fuerza `dont_write_bytecode`, así no altera los artefactos ni deja `.pyc`.

`probar_verificador_lectura.py` lanza el verificador como proceso en copias temporales limpias. Comprueba que pase sin cambiar los hashes de los seis CSV; luego altera una etiqueta P→D, exige salida no cero por discrepancia y coteja byte a byte los seis CSV contra el estado previo a la verificación, incluido el archivo deliberadamente alterado. También comprueba negativos de omisión y duplicado de filas del registro, identidad de proveedor/obra y propuesta alterada; exige error no cero sin mutación de los seis archivos. También regenera dos veces la sensibilidad previa y el dictamen homogéneo de Crossref-03 p2; en la nueva matriz exige 100 filas, identidad p2 y compara bytes, origen y etiqueta. Los controles negativos retiran una fila, duplican otra y alteran una etiqueta titular. También hace dos reconstrucciones limpias, coteja hashes de los mismos insumos y productos y exige 2,241/124/1,012/1,105/1,915. El resultado detallado queda en `readonly-test-report.json`. Los subprocesos usan `-B` y no crean `__pycache__`.

`verificar_22.py` coteja los dos cortes por página y celda, cada fila cruzada, paradas, procedencias y el registro de segunda lectura: 1.131 filas y 20 celdas exactas, más dos celdas sin casos; prefijos versionados de 226 y 659 filas fijados por hash, claves proveedor/celda/página/ordinal, originales, propuestas, indicadores D/M10 y estado no final. La sensibilidad previa de 17 casos se conserva aparte. El nuevo dictamen recorre las 100 filas p2, compara cada identidad y etiqueta original, conserva el origen 7/83/10, obtiene 11/44/45 con numerador titular 11/100 y marca que no usa texto completo. Verifica además las 123 parejas OpenAlex por igualdad de ocho campos, ambos localizadores y la sensibilidad histórica de Crossref-03 p2: 7 P originales frente a 17 P propuestas. Detecta omisiones y duplicados y confirma que ninguna propuesta alteró los originales. Además excluye artefactos excedentes/HTTP 400. Los controles negativos prueban normalización de DOI con URL/mayúsculas, no colisión entre DOI distintos, detección del intercambio D/A, procedencia por ocurrencia y el duplicado conocido de las dos P nuevas. `reproducir_22.py` ejecuta dos reconstrucciones en copias temporales limpias y compara todos los CSV byte a byte; no accede a la red. Ver `reproduction_22.json` para los hashes de ambas corridas.

`verificar_condicional_crossref03.py` y `probar_condicional_crossref03.py` verifican en forma separada las 300 filas históricas excedentes: identidad/ordinal, fuente fijada, conteos condicionales, separación del conjunto operativo, dos regeneraciones idénticas y negativos de omisión, duplicidad y etiqueta. Su resultado no sustituye el verificador ni el conteo E-05 de 22 celdas.

`SHA256SUMS-22` fija el resumen, código, productos y copias de insumos de `main` usados por esta conciliación.

```mermaid
flowchart LR
  M[6 celdas ya integradas en main] --> R[2 241 ocurrencias válidas]
  D[16 celdas del borrador #240] --> R
  R --> L[Etiquetas P / D / A preservadas]
  L --> K[1 915 claves DOI o respaldo; no obras comprobadas]
  K --> X[326 ocurrencias adicionales en grupos repetidos]
  X --> V[Verificador y dos reconstrucciones offline]
  V --> F[Lecturas secundarias y decisiones de corpus pendientes]
```

## Decisión de cobertura para la integración de #240

20-12-2026, Ciudad de México. **El conjunto operativo conserva las 22 combinaciones y 2.241 apariciones, y la discrepancia Crossref-03 se publica como sensibilidad separada.** Es una decisión sobre qué se puede auditar e integrar como trayectoria histórica, no una afirmación de que 7/100 sea el mejor dictamen titular ni de que el índice se agotó. Las actas históricas tienen prioridad para reconstruir lo ejecutado; la revisión uniforme tiene prioridad para describir la sensibilidad de ese corte.

| Vista | Crossref-03 | Total de las 22 celdas · apariciones/P/D/A | Uso |
| --- | --- | --- | --- |
| Histórica operativa | p1 20/72/8, p2 7/83/10; 200 apariciones. | **2.241 / 124 / 1.012 / 1.105** | Recuperación efectivamente contabilizada. |
| Sensibilidad reproducida | p1 intacta; p2 11/44/45; p3–p5, 79/30/191 en total; tope de 500 apariciones. | **2.541 / 207 / 1.003 / 1.331** | Solo impacto aritmético de sustituir el dictamen de p2 y agregar los 300 excedentes con la misma rúbrica. No es un corpus alternativo validado, no estima obras únicas y no entra a selección. |
| Propuesta preliminar 17/100 | Propuesta parcial D→P, sin releer las 100 filas. | No se agrega a ninguna vista. | Rastro histórico de discusión; no es un tercer resultado de cribado ni define una parada. |

En p2, el cruce fila a fila arroja 39 D→D, 35 D→A, 9 D→P, 10 A→A, 5 P→D y 2 P→P. El saldo es +4 P, no diez altas. Con 11/100 y hasta con 10/100, la regla estricta de **menos de 10 %** no detendría en p2. La captura excedente conserva las tres páginas y HTTP 200, pero no hora exacta ni cursores. Por ello el resultado se conserva para reportar el sesgo del corte, no se atribuye retrospectivamente al conjunto que pasó E-05. En ambos casos no se pide una p6: en el operativo hubo parada en p2 y en el escenario se alcanza el tope en p5.

**Comprobación de esta decisión.** Leí los tres CSV sin modificarlos. Verifiqué 22 celdas, 100 ordinales consecutivos de p2 y 300 de p3–p5. Dos cómputos dieron el mismo resultado; quitar una fila de p2 y duplicar una excedente fallaron como se esperaba. El operador puede repetir la comprobación desde esta carpeta en la [revisión de los insumos](https://github.com/xiidigital/PartyRole-Spec/commit/53fe75d0ea55723878f6cd2378618021049c9b5a) con el siguiente bloque Node.js (archivo temporal, sin red):

```js
import {readFileSync} from "node:fs";
function parse(s){let rows=[],r=[],f="",q=false;for(let i=0;i<s.length;i++){const c=s[i];if(c==='"'){if(q&&s[i+1]==='"'){f+='"';i++}else q=!q}else if(c===","&&!q){r.push(f);f=""}else if(c==="\n"&&!q){r.push(f);rows.push(r);r=[];f=""}else if(c!=="\r")f+=c}if(q)throw Error("comillas");if(r.length||f)rows.push([...r,f]);return rows}
function audit(p2,ex,m){const a=parse(p2),b=parse(ex),base=parse(m).slice(1);const sum=base.reduce((t,r)=>t.map((n,j)=>n+Number(r[5+j])),[0,0,0,0]);const tri={PERTINENTE_TITULO:0,DUDOSO_TITULO:1,AJENO_TITULO:2},old=[0,0,0],p=[0,0,0],extra=[0,0,0],moves={};const ord=(ar,col,n,from)=>ar.length===n&&ar.every((r,i)=>r.length===20&&Number(r[col])===from+i);if(base.length!==22||!ord(a,2,100,101)||!ord(b,4,300,201))throw Error("corte"); a.forEach(r=>{old[tri[r[10]]]++;p[tri[r[11]]]++;let k=r[10][0]+r[11][0];moves[k]=(moves[k]||0)+1});b.forEach(r=>extra[tri[r[11]]]++);if([...old,...p,...extra].some(n=>!Number.isFinite(n))||String(old)!=="7,83,10"||String(p)!=="11,44,45"||String(extra)!=="79,30,191"||String(sum)!=="2241,124,1012,1105")throw Error("conteos");return {sum,old,p,extra,moves,p2Stops:p[0]<10,exactTenStops:10<10,conditional:[sum[0]+300,...sum.slice(1).map((n,i)=>n-old[i]+p[i]+extra[i])]}}
const read=p=>readFileSync(p,"utf8").trimEnd();
const args=[read("dictamen-titular-crossref03-p2.csv").split("\n").slice(1).join("\n"),
  read("dictamen-condicional-crossref03-excedente.csv").split("\n").slice(1).join("\n"),
  read("matriz-22-combinaciones.csv")];
const out=JSON.stringify(audit(...args));
if(out!==JSON.stringify(audit(...args)))throw Error("réplica");
for(const inputs of [[args[0].split("\n").slice(0,-1).join("\n"),args[1],args[2]],
    [args[0],args[1]+"\n"+args[1].split("\n").at(-1),args[2]]]){
  let detected=false;
  try{audit(...inputs)}catch{detected=true}
  if(!detected)throw Error("control negativo no detectado");
}
console.log(out);
```

Esto permite revisar la **cobertura operativa** sin esperar una nueva campaña o ratificar 17/100. La incorporación a main y las decisiones de selección/ronda de citas conservan sus comprobaciones separadas; esta adenda no declara que la fase 1 cerró.
