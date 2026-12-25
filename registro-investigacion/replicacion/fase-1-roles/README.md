# PR-12: primer lote de roles bajo E-05

### Referencias salientes de cuatro comparadores · 2026-12-21

Las notas conservan mecanismos y paginación del cuerpo de Tinnemeier, Balzer/Rumer, Baldoni/JADE y Pradel/Scala, pero el checkout no guarda sus cuatro copias completas ni sus bibliografías. No se pueden atribuir aristas ni concluir que no haya citas. El [informe y matriz por origen](salientes-cuatro-comparadores-20261221.md), [CSV](salientes-cuatro-comparadores-20261221.csv), [JSON](salientes-cuatro-comparadores-20261221.json) y [verificador](verificar_salientes_cuatro_comparadores.py) registran el límite, el alias JADE W1529717444/W2399729479 y controles negativos. #3 y #207 aparecen solo como contexto. La prueba no cuenta como ronda E-05 ni cambia selección/protocolo.

### Solicitudes documentales R4 · resultado del cotejo · 2026-12-21

Para los 14 expedientes de recuperación prioritaria se cotejaron issues abiertos y cerrados por DOI/título y las variantes de autor/título ya registradas. No se encontró issue por obra. La primera creación intentada (W2167427590) fue rechazada por la revisión automática; no se volvió a intentar ni se usó una vía alternativa. Balance: cero creados/reutilizados, un rechazo, 11 casos no intentados tras el rechazo y dos retenidos por metadatos editoriales incompletos o en conflicto. Véanse la [adenda por ID](solicitudes-documentales-prioridad-r4-20261221.md), [matriz](solicitudes-documentales-prioridad-r4-20261221.csv), [verificador](verificar_solicitudes_documentales_r4.py) y [salida reproducible](solicitudes-documentales-prioridad-r4-20261221.json). La pasada no altera selección, etiquetas ni E-05. Puede continuar independientemente la extracción/cotejo de citas salientes desde los cuatro textos completos ya revisados.

[Criterios E-05](../../../01-protocolo-investigacion/enmiendas.md#e-05--recuperación-para-la-fase-1) · [Issue #131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [Índice](../../../incidencias/indice.md#pr-12) · [Bitácora de consultas](../../bitacora-busquedas.csv)

## Alcance temático E-08 (propuesta pendiente de revisión)

Las etiquetas “pertinente”, “dudoso” y “ajeno” de la tabla histórica se basan en título y no equivalen a inclusión temática final. E-08 propone auditar el mecanismo transferible sin cambiar E-05, etiquetas, cortes, consultas ni hashes. No inicia otra consulta ni ratifica E-06. Véanse [enmienda](../../../01-protocolo-investigacion/enmiendas.md#e08--alcance-tematico-de-la-recuperacion-de-roles), [auditoría por fuente](auditoria-alcance-E08.md), [disposiciones](disposiciones-E08.json) y [verificador offline](verificar_enfoque.py).

La propuesta deja fuera del corpus directo solo las lecturas registradas que no aportan mecanismo formal Party–Role (SRC-0178 y #148/S-0273); mantiene OCS/KIMAS como candidatos formales acotados, Miyata como contextual y los casos no decididos como ambiguos, no activos. #149/#150 son fixtures sintéticos. La propuesta espera revisión y no reemplaza decisiones S-0268.

## Alcance, consultas y parada

El 16 de diciembre de 2026 se recuperó la primera página de cada índice mediante la cadena literal `"social roles" ontology`, con corte de publicación del 12 de diciembre de 2026. OpenAlex filtró título y resumen; Crossref consultó por título con orden de relevancia. Crossref no se interpreta como réplica exacta de OpenAlex ni se presupone que imponga una frase literal. [consultas.json](consultas.json) conserva la URL sin secretos, la hora de Ciudad de México, HTTP, el cursor recibido y el total declarado. No se usó `select` ni se conservan respuestas con resúmenes; las exportaciones locales retienen solo los campos bibliográficos.

| Índice | Total declarado | Página recuperada | Pertinentes | Dudosos | Ajenos | Resultado de la regla |
|---|---:|---:|---:|---:|---:|---|
| OpenAlex, p. 1 | 270 | 100 | 22 | 33 | 45 | 22 %: continuar según E-05. |
| OpenAlex, p. 2 | 270 | 100 | 0 | 10 | 90 | 0 %: parada E-05 por rendimiento; no agotamiento. |
| Crossref | 1 690 366 | 100 | 7 | 67 | 26 | 7 %: parada de E-05 al finalizar la primera página, porque es inferior a 10 %. Los 67 dudosos no se vuelven rechazos por esta parada. |

La página 2 se recuperó el 2026-12-16, 00:38:35–00:38:36 CDMX, con HTTP 200 mediante encabezado `Authorization: Bearer`; el valor no se registra. Se reutilizó el cursor devuelto por la primera página de OpenAlex en S-0260. El total declarado siguió en 270. El último ID de la página 1 es W7222372351 y el primero de la página 2 W4414000528; no se repiten IDs ni DOI entre esa página y la página 1 de OpenAlex o Crossref. [consultas.json](consultas.json) conserva el intento HTTP 401 previo, la continuación autenticada, ambos cursores y sus URLs sin credenciales. No se abrió una corrida nueva ni se sobrescribió el corte anterior.

El cribado manual de los 100 títulos de la página 2 dio 0 pertinentes, 10 dudosos y 90 ajenos. Conforme a E-05, la página completa queda bajo 10 % de pertinentes y la consulta OpenAlex se detiene. No se llegó al máximo de 500 ni se agotaron las 270 obras declaradas: hay 200 registros recuperados y 70 declarados no recorridos. El total del índice no equivale al corpus cribado. El resultado está sesgado por el orden de relevancia y solo evalúa títulos; los dudosos siguen sin exclusión definitiva. Crossref ya había parado con 7/100 y no se repitió.

## Selección y conciliación

- **Pertinente:** el título identifica un rol como concepto, unidad de explicación, relación, función, contexto o compromiso. **Dudoso:** términos próximos o título genérico sin estructura comprobable. **Ajeno:** el tema del título no declara una unidad Party–Role comparable. La clasificación de la página 1 está en [decisiones.json](decisiones.json); la de la página 2 está en [decisiones-pagina2.json](decisiones-pagina2.json), asociada a IDs estables de OpenAlex, no a posiciones. La exportación [openalex-pagina-2.csv](openalex-pagina-2.csv) contiene los 100 títulos y decisión y motivo por fila. No es un clasificador entrenado ni una decisión de texto completo.
- La [exportación OpenAlex](../../exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv) y la [exportación Crossref](../../exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv) contienen decisión y motivo por fila.
- La auditoría retrospectiva E-08 cubre 300 filas recuperadas: 267 residuales y 33 S-0268. En las residuales, 12 filas/9 obras enlazan antecedentes del piloto por ID/DOI exacto o duplicado explícito; 252 no tienen cruce piloto exacto y siguen ambiguas solo por metadatos; 3 conservan seguimientos previos. S-0268 añade un cruce exacto (Witt, libro 2023) y una coincidencia exacta de título sin ID/DOI que permanece ambigua y no hereda lectura. Entre las 13 filas exactas (10 obras) hay lecturas completas, dirigidas/parciales y registros sin contenido leído; ninguna decide inclusión/exclusión E-08. Véanse [auditoría completa](auditoria-lotes-E08.md), [cruce reproducible de 300 filas](cruce-piloto-E08.csv), [ambigüedades separadas](ambiguedades-piloto-E08.csv), [disposiciones residuales](disposiciones-resto-E08.csv) y [verificador offline](verificar_restantes_E08.py). Las exportaciones E-05, etiquetas y hashes originales se conservan. [conciliacion.json](conciliacion.json) registra sus cuatro DOI comunes entre índices; no equivale a un censo exhaustivo de obras.
- Fales, Natanson y Asuquo reaparecen en los dos índices; Masolo reaparece en OpenAlex como W7250647378. Son controles contra el piloto, no nuevas incorporaciones ni prueba de acceso recuperado. El cuarto DOI común corresponde a un título genérico de ontología social.
- [conciliacion-pagina2.json](conciliacion-pagina2.json) documenta total y bordes, ausencia de DOI comunes con las páginas previas y la parada E-05; no interpreta la cola no recuperada como obras excluidas.
- Contrastes a priorizar por título, pendientes de lectura: [A Foundational Ontology of Organizations and Roles](https://doi.org/10.1007/11961536_6) (rol y organización), [Ontology Design and Reuse with Conceptual Roles](https://doi.org/10.1007/978-3-540-88737-9_9) (reutilización conceptual) y [Towards an Ontology of Roles and States](https://doi.org/10.1007/s10670-025-01036-1) (rol y estado). Su presencia en un índice no valida definiciones, cobertura ni publicación primaria.

## Reproducción sin red

Desde la raíz del repositorio, con Python 3 estándar y un directorio de salida nuevo:

```sh
p=registro-investigacion/replicacion/fase-1-roles
python3 "$p/cribar.py" "$p/openalex-metadatos.csv" "$p/crossref-metadatos.csv" "$p/decisiones.json" /tmp/pr12-replica
cmp /tmp/pr12-replica/openalex-pagina-1.csv registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-1.csv
cmp /tmp/pr12-replica/crossref-pagina-1.csv registro-investigacion/exportaciones/2026-12-16-crossref-roles-e05-pagina-1.csv
cmp /tmp/pr12-replica/conciliacion.json "$p/conciliacion.json"
sha256sum -c "$p/SHA256SUMS"
```

La validación del cruce E-08 es de solo lectura sobre el árbol versionado: comprueba primero todos los hashes del manifiesto, regenera los resultados en un temporal y compara los cinco artefactos generados byte a byte con los registrados. Si falta un archivo o difiere, falla sin repararlo. La salida debe coincidir con `corrida-1-restantes-E08.json`:

```sh
p=registro-investigacion/replicacion/fase-1-roles
python3 "$p/verificar_restantes_E08.py" > /tmp/e08-validacion.json
cmp /tmp/e08-validacion.json "$p/corrida-1-restantes-E08.json"
```

La generación explícita también opera en una copia nueva fuera del repositorio; nunca sobrescribe los artefactos versionados. El destino debe no existir o estar vacío:

```sh
p=registro-investigacion/replicacion/fase-1-roles
python3 "$p/verificar_restantes_E08.py" --regenerate /tmp/e08-generacion
```

Los controles de no autoreparación se reproducen en copias temporales construidas solo con fuentes textuales y los paths de `SHA256SUMS`. Incluyen positivos repetidos y negativos de disposición y localizador de Loebe (con hash del fixture actualizado para llegar a la comparación de generación), además de un artefacto ausente. Cada fallo verifica que los bytes modificados no cambien y que el archivo faltante no se recree:

```sh
p=registro-investigacion/replicacion/fase-1-roles
python3 "$p/probar_verificador_restantes_E08.py" > /tmp/e08-guard-1.json
cmp /tmp/e08-guard-1.json "$p/prueba-verificador-restantes-E08-1.json"
python3 "$p/probar_verificador_restantes_E08.py" > /tmp/e08-guard-2.json
cmp /tmp/e08-guard-2.json "$p/prueba-verificador-restantes-E08-2.json"
```

Estas pruebas no hacen consultas, no leen ni copian PDFs y no cambian E-05 ni adjudican E-08.

La segunda página se reproduce de forma independiente, sin red, a partir de metadata y decisiones por ID:

```sh
python3 "$p/clasificar_pagina2.py" "$p/openalex-metadatos-pagina-2.csv" "$p/decisiones-pagina2.json" /tmp/pr12-p2-replica
cmp /tmp/pr12-p2-replica/openalex-pagina-2.csv "$p/openalex-pagina-2.csv"
cmp "$p/openalex-pagina-2.csv" registro-investigacion/exportaciones/2026-12-16-openalex-roles-e05-pagina-2.csv
```

Para una nueva descarga autorizada, `recuperar.py openalex DIRECTORIO_NUEVO` y `recuperar.py crossref DIRECTORIO_NUEVO` producen metadata y bitácora. El resultado de una nueva consulta puede variar aunque el filtro de publicación no cambie. No trasladar las decisiones por posición a una exportación distinta sin verificar sus IDs.

```mermaid
flowchart LR
  OA1["OpenAlex p. 1: 22/100 pertinentes"] --> OA2["OpenAlex p. 2: HTTP 200, cursor preservado"]
  OA2 --> STOP["0/100 pertinentes: parada E-05"]
  STOP --> LIMIT["200/270 recuperados; cola no agotada"]
  CR["Crossref: 7 de 100 pertinentes"] --> S["Parada E-05"]
  OA2 --> D["Conciliar por DOI sin perder procedencia"]
  CR --> D
  D --> E["Cotejar fuentes primarias; sin inclusión automática"]
```

## Citas entrantes de cuatro candidatas con P de texto · 2026-12-20

El [paquete de la tanda R3](citas-entrantes-r3-20261220/README.md), vinculado a [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y al [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240), consultó una vez cada una de las cuatro candidatas con P de etapa 2 registradas para contraste. OpenAlex devolvió HTTP 200 en las cuatro: tres ceros reales y dos pares citantes para Weigand; la respuesta de esta última consulta quedó agotada en una sola página. De los dos títulos, uno fue E1 de etapa 1 y el otro, tras revisión dirigida del texto completo, E1 por tratar evaluación de políticas organizacionales para chatbots sin mecanismo Party–Role. El lote aporta cero nuevas obras elegibles y no demuestra saturación global; faltan decisiones de la cohorte completa y las rondas correspondientes a cualquier nueva obra elegible.

## Cinco candidatas adicionales de R1/B1 · 2026-12-20

La [revisión aditiva](evaluacion-r1-b1-candidatas-20261220/README.md) contrastó con sus pasajes fijados cinco obras de R1/R2: cuatro P históricos y una prioridad B1. El instrumento histórico conserva cinco P de etapa 2 y diez pares; W3161906559 obtuvo una P nueva de etapa 1 a partir del resumen editorial, manteniendo intacto el estado B1 original. La [adjudicación posterior](adjudicacion-cohorte-15-20261220/README.md) registra cuatro como I en el instrumento y deja W2998269553 como comparador contextual, sin inclusión directa. La ronda de citas está en el paquete R4; sus P por título aún esperan revisión de texto.

## Citas entrantes de cinco candidatas R1/B1 · 2026-12-20

La [ronda R4](citas-entrantes-r4-20261220/README.md) consultó los cinco IDs una vez cada uno con el filtro `cites` y corte E-05. Las cinco respuestas fueron HTTP 200: 154 apariciones, 153 IDs en la tanda y una aparición duplicada entre semillas; 20 aristas corresponden a IDs ya registrados y se preservan sin volver a contar las obras. El cribado original de título/metadatos dejó 111 P para la siguiente revisión, 23 E1 y 20 duplicados. La relectura aditiva por título/resumen conserva intacto ese histórico y clasifica las 110 obras únicas como 40 P a texto completo, 47 D sin exclusión definitiva y 23 E1; los recibos y verificador están en el paquete R4. Ninguna P es inclusión formal. Los textos completos y los dudosos siguen abiertos; esta tanda no demuestra saturación ni termina la selección de fase 1.

## Adjudicación de la cola de #131 · 2026-12-20

La [adjudicación de 15 IDs](adjudicacion-cohorte-15-20261220/README.md) aplica el instrumento vigente y conserva E-08 como propuesta pendiente. Nueve IDs quedan `I` en `piloto.csv` con pasajes y límites; uno permanece como comparador contextual; cinco siguen pendientes por versión o falta de texto completo. La ronda R3 de las cuatro inclusiones textuales no produjo nuevas obras elegibles. En R4, la etapa aditiva deja 40 obras a texto completo y 47 dudosas; la selección sigue abierta. No se cierra fase 1.

### Conciliación de los 47 D de R4 · 2026-12-22

El expediente por ID/DOI/procedencia está en [`evaluacion-disposiciones-r4-d-20261222.csv`](evaluacion-disposiciones-r4-d-20261222.csv); el resumen reproducible, en el JSON adyacente. Ejecutar `python3 -B registro-investigacion/replicacion/fase-1-roles/reconciliar_d_r4.py` desde la raíz del repositorio. Reproduce 47 IDs únicos: 5 I formales ya reutilizables, 36 disposiciones preexistentes con evidencia versionada y 6 pendientes reales. Los negativos de omisión y duplicación se comprueban en memoria. No cambia las etiquetas R4 ni añade inclusiones formales.

### Pasada de texto de las P y D pendientes de R4 · 2026-12-21

La [adenda y lista mínima de textos pendientes](pasada-textual-r4-p-d-pendientes-20261221.md) registra una revisión directa, sin nuevas consultas a índices, de las 24 P con texto pendiente y seis D reales. Cuatro P leyeron texto íntegro y pasan a contraste; una P es duplicado de obra ya leída; permanecen 19 P y seis D sin texto exacto suficiente. No hubo inclusiones formales ni cambios a selección o etiquetas históricas. El [CSV por obra/procedencia](pasada-textual-r4-p-d-pendientes-20261221.csv), [resumen JSON](pasada-textual-r4-p-d-pendientes-20261221.json) y [verificador offline](verificar_pasada_textual_p_d_r4.py) reproducen el balance y detectan omisión, duplicación y cambio de dictamen. La fecha de ejecución fue 21 dic. CDMX; los nombres terminados en `20261222` de artefactos previos no se alteraron.

La [adenda de contraste y prioridad](pasada-textual-r4-p-d-pendientes-20261221.md#comparación-de-los-cuatro-textos-completos-con-el-contraste-integrado) compara los cuatro textos completos con las I de la rama y ordena los 25 pendientes. Recomienda dos inclusiones solo como comparadores técnicos (Balzer/Rumer y Pradel/Scala); Tinnemeier y Baldoni/JADE quedan como contraste/corroboración. Las 14 prioridades de solicitud no se enviaron; seis expedientes se difieren por solapamiento de prioridad y cinco esperan confirmación de metadatos. El CSV ampliado y el verificador reproducen categorías y controles; `piloto.csv` no cambia.

### Cotejo saliente frente al inventario · 2026-12-21

La adenda [de seis fuentes](salientes-inventario-20261221.md) amplía y actualiza el bloque previo. Se verificaron 37 filas: 36 destinos exactos en el inventario y una relación por familia no contada como arista exacta. SRC-0178 no tiene coincidencias exactas en el inventario fijado; esto no significa que no tenga citas. La [matriz](salientes-inventario-20261221.csv), [manifiesto](salientes-inventario-20261221.json) y [verificador read-only](verificar_salientes_inventario.py) incluyen huellas de las versiones y negativos. No se subieron las cuatro copias públicas temporales; tampoco se cambiaron selección, E-05, protocolo ni #3/#207. No es una ronda completa de citas.

### Revisión preintegración E-05 · 2026-12-21

La [matriz de puertas y reproducción aislada](revision-preintegracion-20261221.md) fija el diff contra main, los estados actuales y el siguiente bloque mínimo de citas entrantes. #240 dejó las 22 celdas en main. Los 15 recibos faltantes de 30 I siguen listados; el cotejo saliente de seis fuentes ya está hecho y no se repite. La diferencia E-08 de SHA256SUMS ya está en main desde `a9cdf333`; el verificador de esa capa falla por esa razón heredada y no se ha retocado. No se declara completa la ronda de citas ni la fase 1.

### Rectificación de huella E-08 · 2026-12-21

Se verificó el cambio de ocho líneas de `a9cdf333`: el SHA anterior corresponde exactamente al blob padre y el SHA actualizado al blob integrado idéntico en `main`. Se corrigió solo la línea del manifiesto. El verificador y la prueba de E-08 vuelven a pasar; se añadió un control negativo con bytes alterados en copia temporal. Véase [detalle y reproducción](revision-preintegracion-20261221.md).

## Revisión titular R5 · 2026-12-21

La [adenda titular integral](citas-entrantes-r5-20261221/README.md#revisión-titular-integral-de-los-373-restantes) documenta por obra los 373 IDs R5 sin alterar el cribado por arista. Cruza 16 identidades con archivos locales y separa 66 propuestas E1, una E1 reutilizada, 29 pases a resumen y 277 casos ambiguos. No cambia selección, E-05 ni el corpus oficial. El bloque de citas entrantes sigue sin completar la ronda de cierre.

## Cruce corregido R5 contra R1–R4 · 2026-12-21

Se añadió un cruce reproducible que corrige la inferencia de campo ID de la versión histórica sin sustituir sus archivos: R1 usa `seed_openalex_id`/`citing_openalex_id`, R2 `seed_id`/`citing_work.openalex_id` y R3/R4 el par del recibo de página. Resultado: 790 aristas previas/698 IDs; 464 aristas R5/445 IDs; 70/65 con match exacto por ID; 57/53 DOI coincidentes, todas con el mismo ID; cero alias DOI a otro ID y cero match solo por semilla. R4 directo: 29 apariciones/25 IDs (etiqueta histórica por ID P=18, D=4, E1=3). La matriz titular de 373 IDs y la disposición editorial de 383 quedan como campos separados, no se integran con etiquetas históricas. [Método, resultados y límites](citas-entrantes-r5-20261221/README.md#cruce-corregido-de-citantes-contra-r1r4--2026-12-21).


## Disponibilidad documental local de R5 · 2026-12-21

El [inventario reproducible de evidencia textual](citas-entrantes-r5-20261221/README.md#disponibilidad-de-resúmenes-y-textos-archivados--2026-12-21) coteja los 383 IDs de la matriz editorial contra resúmenes, textos y metadatos versionados: 3 E1 exactos reutilizados de R4 y 380 únicos pendientes (29 P, 8 mecanismos, 277 ambiguos, 66 propuestas E1). No se encontró resumen textual ni texto completo local identificable para esos IDs. Los 62 IDs D titulares externos a la matriz (67 apariciones) quedan listados aparte para reconciliar captura, no sumados al saldo. Este inventario offline no decide elegibilidad, no cambia selección/E-05 y no cierra la ronda.

## Resúmenes JSON locales exactos · 2026-12-22

La pasada sobre 213 respuestas JSON/JSONL/JSON-LD versionadas recuperó 156 campos de resumen con coincidencia exacta por ID/DOI para 80 identidades de la cola. La capa aditiva decide 54 E1 por el objeto descrito en el resumen (104 apariciones), conserva 26 P para cotejo (52 apariciones) y mantiene P a W2536062772 porque su descripción es solo de una sesión. La cola pasa a 840 P (901 apariciones) y 65 D (72), aparte de las E1, I y P/A existentes. No se promueve ninguna inclusión. [Matriz, localizadores JSON, razones individuales y huellas](resumenes-json-exactos-e05-20261222/README.md).

La pasada de resúmenes encuentra mecanismo RBAC, ontologías estructurales, roles profesionales/institucionales y participación de stakeholders en un subconjunto que permanece P; esos resúmenes no prueban por sí solos transferencia formal. Los 18 resúmenes R5 no coinciden con esta cola. El cruce por identidad y título normalizado de los 20 PDF versionados solo repite fuentes ya adjudicadas y las referencias exactas del inventario SRC-0012; las cinco listas completas de #241 no están preservadas íntegramente como listas locales nuevas. No se repiten búsquedas ni destinos anteriores. La fase 1 permanece abierta.


## Adjudicación E-05 y rutas de cierre de R5 · 2026-12-21

La capa aditiva [adjudica 60 de 66 propuestas E1 por título/metadatos y deja seis como P ante duda](citas-entrantes-r5-20261221/README.md#adjudicación-e1-de-etapa-1-y-priorización-de-mecanismos--2026-12-21); no otorga E2 ni inclusión. La [prioridad de 37 mecanismos](citas-entrantes-r5-20261221/prioridad-37-mecanismos-r5.csv) separa 18 comparadores directos del modelo y 19 contextuales/posiblemente redundantes. El cruce de los recibos muestra que R5 cubre las 15 I que antes faltaban: la cobertura de recibo de semilla pasa de 15/30 a 30/30 I, sin acreditar todavía la ronda completa de citas que E-05 exige. La recuperación de cobertura sigue en 22/22 celdas.


### Adjudicación textual de dos tesis R6 · 2026-12-22

El cotejo dirigido de W1485087672 y W1677686081 propone dos I de etapa 2 sustentadas en pasajes de texto completo: admisión basada en competencias y provisión posterior en Lekeas, que no se extiende a una regla general de asignación contextual; roles, contratos, derechos/deberes y autoridad legislativa en García Marqués. La identidad está fijada por captura y DOI cuando existe; se mantienen separados el artículo homónimo de 2014, la versión no especificada de Lekeas y los límites de licencia. El piloto pasa a 379 filas/75 I, sin cambiar las 377 anteriores. Véase [el expediente reproducible](adjudicacion-textual-dos-tesis-20261222/README.md). No se declara terminada la fase 1 ni la ronda de citas.


### 24 de diciembre de 2026 · Segunda lectura focalizada E-05 (#131)

[Expediente reproducible](segunda-lectura-focalizada-20261224/README.md) · [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8043462777) · [coordinación #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8043742014). Responsable: César Benjamín; autorización explícita de publicación e integración condicionada a revisión. El corte 176 de los 359 P fuera de evaluaciones dedicadas conserva 172 P y formaliza cuatro E1 de etapa 1 en la rama candidata: W7120497295, W3122888072, W4404816453, W4404938648. Se preservan las 517 filas históricas a nivel de bytes; candidato 521 filas (83 I, 415 E1, 7 E2, 3 D, 13 A), 508 definitivas/2346 identidades trazadas, 1838 pendientes. No es porcentaje de cierre de fase 1; E-05 no se modifica, sin nuevas consultas ni nuevas decisiones fuera del corte. Siguiente: revisión independiente y conciliación serial de integración.

### 24/12/2026 — Cotejo dirigido de doce textos (#131)

La segunda revisión del lote autorizado de doce identidades exactas propone cuatro I de etapa 2 (W4410404941, W2497874741, W1911903701, W201563358, fichas SRC-0192–0195) y conserva ocho P sin filas nuevas. Se preservan las 521 filas del piloto base byte por byte; candidato 525 filas (87 I, 415 E1, 7 E2, 3 D, 13 A), 512 decisiones definitivas de 2346 identidades trazadas y 1834 pendientes. Matriz y verificación: [registro-investigacion/replicacion/fase-1-roles/cotejo-dirigido-12-textos-20261224](/registro-investigacion/replicacion/fase-1-roles/cotejo-dirigido-12-textos-20261224/README.md). No se publica PDF restringido, ni se afirma equivalencia ontológica, mandato, cierre de fase o recibos propios nuevos de citas. Revisión y fusión condicionadas al control exacto.

### 24/12/2026 — Cuatro inclusiones de la campaña 171 (olas 01–05, #131)

Tras integrar #268 sobre `2bf9661979b79dfdfdbb36d2205638010dd94c34`, el [#269](https://github.com/xiidigital/PartyRole-Spec/pull/269) añade cuatro I de etapa 2, W7161224003, W2952245401, W2400648181 y W2131590212 (SRC-0196–0199), con revisión independiente de las manifestaciones exactas. El candidato conserva las 525 filas de la base byte por byte y las SRC-0192–0195: 529 filas únicas (91 I, 415 E1, 7 E2, 3 D, 13 A), 516 decisiones definitivas de 2.346 identidades trazadas y 1.830 pendientes del universo. Ningún otro estado P/E2 se ratifica ni cambia. El cotejo identifica mecanismos y pasajes; no acredita una ontología universal de rol, mandato jurídico, nuevas aristas de citas ni recibos propios de bibliografías completas. No se publican PDF restringidos ni rutas privadas. La fase 1 sigue abierta: este saldo no es su porcentaje de avance; integración condicionada a la revisión exacta y preservación del corte. [Expediente reproducible](adenda-171-olas01-05-20261224/README.md), [datos](adenda-171-olas01-05-20261224/datos.json) y [verificador](adenda-171-olas01-05-20261224/verificar.py). Dos corridas idénticas y ocho casos negativos rechazados; las cuatro fuentes se documentan sin publicar binarios.

### 24/12/2026 — Saldo de la campaña de 171 identidades (#131)

Tras la integración de #269, el corte base `803f003e2614f62f3362adae5c8de7ebcc5a6ef8` contiene 529 filas y 91 I. La matriz completa de la campaña de 171 conserva las cuatro I ya integradas de #269 y 155 P sin promoción, y propone ocho I de etapa 2 (SRC-0200–0207) y cuatro E2. El candidato asciende a 541 filas únicas (99 I, 415 E1, 11 E2, 3 D, 13 A), 528 decisiones definitivas de 2.346 identidades trazadas y 1.818 pendientes del universo. Preserva byte por byte las 529 filas y las fuentes previas; no excluye por dominio ni por falta de texto completo. Se verificaron los 171 registros históricos y las 30 constancias privadas de PDF; los pasajes y límites constan individualmente en la matriz. Se conservan dos versiones editoriales CC BY 4.0 exactas de SRC-0202 y SRC-0203 en ref/pub, con atribución y huellas públicas verificadas; no se publican binarios restringidos, huellas de PDF privados ni rutas privadas. Sin nuevas consultas, sin nuevas aristas/recibos propios de bibliografías completas, sin inferir mandato jurídico ni cierre de fase 1. La revisión exacta y la integración serial siguen pendientes. [Adenda](adenda-171-saldo-12-20261224/README.md), [matriz completa](adenda-171-saldo-12-20261224/matriz-171.csv), [dictámenes](adenda-171-saldo-12-20261224/adenda-piloto.csv) y [verificador](adenda-171-saldo-12-20261224/verificar.py).

### 24/12/2026 — Cola dirigida de 45 identidades (#131)

Tras #270 integrado, el corte de 45 identidades exactas propone diez I de etapa 2 (SRC-0208–0217), mantiene 35 P con motivos individualizados y ninguna E2 nueva. Candidato 551 filas únicas (109 I, 415 E1, 11 E2, 3 D, 13 A), 538 decisiones definitivas de 2.346 identidades trazadas y 1.808 pendientes. Se preservan las 541 filas y fuentes anteriores byte por byte; las 45 identidades se contrastaron con sus metadatos P, 45 resúmenes y 11 JSON archivados. Once copias exactas cotejadas; dos CC BY 4.0 inequívocas (SRC-0216/0217) se conservan en ref/pub, las demás siguen privadas o P. No hay nuevas consultas ni publicación de binarios restringidos, huellas privadas o rutas privadas. No se acreditan mandatos legales, nuevas aristas/recibos propios de bibliografías completas ni cierre de fase 1. Revisión exacta e integración serial pendientes. [Paquete](cotejo-45-diez-i-20261224/README.md), [matriz](cotejo-45-diez-i-20261224/matriz-45.csv), [adenda](cotejo-45-diez-i-20261224/adenda-piloto.csv).


### 24/12/2026 — Conciliación offline de 251 identidades (#131)

Tras #271 integrado en `4bb370ffece134e3f41a2782be86ae29fcbb1829`, se concilian dos bloques independientes de resúmenes archivados asignables (120 y 131). Revisión independiente de 14 E1 propuestas: cuatro ratificadas (2+2) y diez retenidas P; 247 registros continúan P sin nuevas filas. El candidato añade sólo cuatro E1 de etapa 1: 555 filas únicas (109 I, 419 E1, 11 E2, 3 D, 13 A), 542 decisiones definitivas de 2.346 identidades trazadas y 1.804 pendientes. Preserva byte por byte las 551 filas previas y fuentes existentes; no añade fuente, PDF, citas ni acceso nuevo. SRC-S-0254 = W3169639103 = DOI 10.14483/23448350.17644 se representa mediante una sola fila canónica. Cotejo exacto de 251 registros y resúmenes SHA-256; E1 por delimitación positiva del objeto, nunca por ausencia terminológica, dominio o acceso fallido. Sin cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](conciliacion-e05-251-diez-e1-20261224/README.md). Rectificación #272: W2071647554 permanece P por modelado del entorno basado en agentes; no se agrega su fila. Segunda revisión #272 (5050302030): cinco identidades adicionales conservan P por posible modelado/implementación conceptual de agentes (W2234660643, W2299131875, W2325860717, W2338242991, W4411143959); únicamente cuatro E1 de objeto inequívocamente delimitado permanecen.


### 24/12/2026 — Conciliación offline de 345 identidades (#131)

Tras #272 integrado en `ab3714c879910771be4d94ebf095bf575b6555ca`, se concilian dos bloques disjuntos de 218 y 127 P históricos con resúmenes archivados asignables. Revisión conservadora E-05: dos E1 de objeto delimitado, W2997863742 (prototipo GUI de síntesis/evaluación de decisiones de software) y W4288716088 (investigación conceptual/metodológica del desarrollo cognitivo y paradigmas de aprendizaje). 343 registros permanecen P sin nuevas filas; no se confunde duda con exclusión. Candidato de dos E1 etapa1: 557 filas (109 I, 421 E1, 11 E2, 3 D, 13 A), 544 decisiones definitivas de 2.346 identidades y 1.802 pendientes. Preserva las 555 filas anteriores byte por byte y fuentes existentes, incluidas las cuatro E1 y 247 P de #272. Cotejo archivado de 345 resúmenes con identidad, localizadores y SHA exactos; tres variantes de título ancladas en P, sin inferir identidad por título. No se añaden fuentes, citas, PDF ni nuevas consultas; no se excluye por dominio, ausencia de vocabulario o acceso fallido, ni se declara cierre de fase 1. Revisión exacta e integración serial pendientes. [Expediente](conciliacion-e05-345-dos-e1-20261224/README.md).


## E-05 · #131 / #76 · 24 de diciembre de 2026

Responsable: César Benjamín. 225 cotejos dirigidos; cinco I, dos E2 y 218 P conservadas. Los 61 pasajes son subconjunto de los 205 históricos, sin doble conteo. Base #273: 557 filas, 544 definitivas. Resultado: 564 filas, 551 definitivas de 2346, 114 I, 421 E1, 13 E2, 3 D, 13 A y 1795 pendientes. Fase 1 abierta. Sin nuevas consultas ni recibos de citas.

[Expediente y fichas](adenda-e05-225-siete-dictamenes-20261224/README.md). Próxima acción: continuar cotejos exactos pendientes; acceso, versión, permiso o mecanismo insuficientes conservan P.

### 2026-12-24 · Cuatro I candidatas residual175

**PR-12 · cuatro I de texto completo (candidato):** desde main 27b37ab32d26, tras integrar #274, se proponen cuatro I etapa2 (SRC-0223, SRC-0224, SRC-0225, SRC-0226); 568 filas (118 I, 421 E1, 13 E2, 3 D, 13 A), 555 decisiones definitivas de 2346 identidades trazadas, 1791 pendientes. Preserva prefijos históricos de piloto y fuentes, cuatro nuevas fuentes CC BY con custodia privada; 4 copias CC BY aprobadas para candidato, no agrega citas nuevas. W7134024130 se acota a preservación semántica de colectivo/relación. No cierre de fase, no ratificación E-06/E-08; sujeto a revisión e integración serial. [Expediente](adenda-residual175-cuatro-i-20261224/README.md).


## 24 de diciembre de 2026 · Recepción dirigida E-05 #131 / #76

Responsable: César Benjamín. Ronda dirigida E-05 #131/#76 (corte 2026-12-12, autorización expresa 24-XII-2026): de 40 W, 39 recibos terminales (7 ceros reales), 1 parcial W2514588022 con 100/1440 y 1340 no recuperadas. Resolución ECGI SRC-003 discordante: capítulo Cambridge 2019 como DOI primario; cero recibos exactos de esa edición, no cero citas. 560 pares, 538 W, 470 DOI únicos, 68 sin DOI; 39 coincidencias exactas y 499 sin coincidencia exacta provisional tras cruce archivado, no nuevos globales definitivos. 43 solicitudes físicas, incluidas dos recapturas exactas por fallo de custodia local y una resolución DOI; no duplicar pares. De 118 I históricas: 73 recibos previos + 39 terminales por W = 112; 111 inequívocos por edición (W2056265290 discrepante), 6 sin recibo propio terminal W (4 altas posteriores sin consultar, 1 parcial, 1 ECGI) y 7 sin propio inequívoco por edición. 555 decisiones definitivas/2346, 1791 pendientes, 118 I; sin cambio de piloto, fuentes o denominador. No adjudicar candidatos, no cerrar Fase 1 ni iniciar ampliación. La continuación de cursor requiere autorización y acceso legítimo.

[Expediente de recibos](ronda-entrantes-dirigida-40W-20261224/README.md). Próximo paso: completar sólo con autorización y credencial legítima, y después conciliar las obras resultantes sin alterar selección.


## 24 de diciembre de 2026 · Cotejo preliminar de 25 prioridades E-05 #131/#76

Responsable: César Benjamín. Cotejo de 25 prioridades exactas de la ronda archivada: 24 respuestas HTTP 200 concordantes, 17 índices presentes, 7 nulos y 1 intento sin respuesta verificable W7119525918, sin reintento. 25 P preliminares no adjudicadas, ninguna I/E1/E2; 474 prioridades diferidas del conjunto provisional de 499 sin coincidencia exacta, no ampliación del universo. Seis gestiones de texto exacto cerradas administrativamente según #131, comentario 8048815516, sin exclusión científica y sin texto íntegro recuperado; total de 112 cierres administrativos separados. Selección, piloto y fuentes intactos, 118 I, 555 decisiones definitivas de 2346 y 1791 pendientes. Fase 1 abierta.

[Expediente y verificación](cotejo-prioridades25-20261224/README.md). Próxima acción: cotejos legítimos autorizados de evidencia exacta, sin reintentos de rutas fallidas.

### 2026-12-24 · adenda de recibos R7

**PR-12 · recibos entrantes R7 (adenda candidata):** se completa W2514588022 (1440 citantes, 100 ya capturados en #277 exactamente coincidentes) y los recibos propios de cuatro I de #276 (20 pares). Delta 1360; R7 1920 pares, 1897 W, 1685 DOI presentes y 212 sin DOI: 39 coincidencias previas y 1858 provisionales sin coincidencia exacta, no novedad definitiva. 117/118 recibos propios terminales por W, 116 inequívocos por edición; ECGI edición discordante y W2056265290 conserva DOI discrepante. Se preservan piloto y fuentes: 118 I, 555 decisiones definitivas de 2346, 1791 pendientes. No se adjudican candidatos ni se declara cierre de fase. Revisión independiente pendiente. [Expediente](adenda-recibos-r7-completa-20261224/README.md).


## 24 de diciembre de 2026 · E-05 #131/#76, cotejo 32 y alta R7

Responsable: César Benjamín. Cotejo de 32 prioridades R7: 32 respuestas HTTP 200, 29 índices presentes y 3 nulos; las 32 P históricas quedan registradas sin reescribir su cotejo. Una nueva I parcial comparativa W4415532933/SRC-0227, ajena al universo original de 2346 (sin coincidencia W/DOI/título en 1969+377 históricas ni piloto/fuentes anteriores). 31 P restantes, propuesta E1 W7210725957 no ratificada. Tres gestiones administrativas cerradas por ruta no verificable, total 115, sin exclusión científica. 555 decisiones históricas/118 I/1791 pendientes de 2346 permanecen; 556 definitivas y 119 I en total al incluir la nueva R7 fuera del denominador histórico, 569 filas/214 fuentes. Fase 1 abierta. No ampliar retrospectivamente denominador ni contabilizar 1327 diferidas como adjudicadas.

[Expediente](cotejo-delta32-20261224/README.md). Siguiente acción: revisión e integración serial, continuar P mediante evidencia autorizada sin reintentar rutas fallidas.


## 24 de diciembre de 2026 · R7, cuarenta prioridades E-05 #131/#76

Responsable: César Benjamín. Cotejo bibliográfico: 40 HTTP 200, 23 índices presentes y 17 nulos; 40 P sin adjudicación, cuatro DOI ausentes, 41 aristas en 13 páginas. W7152552949 se conserva P documental: lectura comparativa plausible, pero copia pública reproducible no acreditada; ninguna nueva I/E, ficha de fuente ni copia. Diecinueve gestiones de ficha impedidas/restringidas/antibot, sin nuevos cierres de texto; acumulado 117 por dos gestiones históricas separadas. No cambia piloto, fuentes, universo ni denominador. Base main posterior a #280 `9a96882f4da3861f0ea50de3ae032fd1d8a87129`; anclas de selección y 41 orígenes comprobados. El expediente contiene el comando de verificación reproducible.

[Expediente](cotejo-R7-40-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R7: 50 cotejos y una I comparativa propuesta #131/#76

Responsable: César Benjamín. Base `f6baddd91b85212bd10e32d7fae99c8a6b9d6a3b`. Se conserva el corte histórico de 50 P (32 previas y 18 delta), 40 índices presentes/10 nulos, 52 aristas/21 páginas. Dos cierres administrativos de intentos de texto (#131 comentario 8051678819) elevan a 119 sin excluir obras; gestiones de ficha aparte. Única I parcial propuesta W3154360074/SRC-0228, fuera de universo histórico; W4309402490 P documental, W7167026317 P contextual y otras P conservadas. Proyección si se integra: 570 filas, 215 fuentes, 557 definitivas y 120 I; histórico 555 definitivas/118 I/1791 pendientes de 2346 intacto. Nueva fuente con edición académica derivada CC BY 4.0, no PDF original ni datos privados. [Expediente](cotejo-R7-50-20261224/README.md). Sin nueva búsqueda ni cita, revisión exacta antes de integrar.


## 24 de diciembre de 2026 · PR-12 · conservación documental R2 (ordinales 105 y 374)

Responsable: César Benjamín. Seguimiento [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76). Se rescataron exclusivamente los bytes de dos ediciones licenciadas previamente versionadas en las ramas de [#196](https://github.com/xiidigital/PartyRole-Spec/pull/196) y [#200](https://github.com/xiidigital/PartyRole-Spec/pull/200). Se conservaron derivados académicos atribuidos CC BY, con contactos y pictogramas depurados, y en Hulstijn se omitió únicamente la imagen acreditada de figura 8.1, sin reconstruirla y manteniendo su leyenda/crédito. Los originales no se incorporan a main. Identidades: 105/W2277366276, conserva P; 374/W7138911676, ya I formal. **0 decisiones nuevas y 0 nuevos cierres administrativos de texto.** No modifica piloto, fuentes ni denominadores, no abre una adjudicación ni una ronda de citas. Los demás impedimentos de #196 y el ordinal 383 de #200 permanecen abiertos; no se afirma resolución general de sus P1 ni cierre de PR.

[Expediente de conservación](rescate-r2-105-374-20261224/README.md).


## 24 de diciembre de 2026 · E-05 R7: dos recibos propios de inclusiones nuevas

Responsable: César Benjamín. Base de integración `9b5690265da1c0f001230ed5a358155469ad30e5`; anclas del corte de preparación tras #282 intactas. Series propias exactas por W de SRC-0227/W4415532933 y SRC-0228/W3154360074, corte 2026-12-12: dos peticiones públicas sin clave, HTTP 200 terminales 2/2 y 20/20, 22 pares y 22 W, 20 DOI y dos ausentes; 0 coincidencias identificadoras W/DOI con cruce R7 anterior e instrumentos históricos/vigentes, 22 P provisionales sin adjudicación. Unión R7 proyectada 1942 pares/1919 W frente a 1920/1897; no amplía denominador histórico ni afirma novedad absoluta o saturación. Cobertura congelada #279 117/118 W y 116/118 edición; tras altas #280/#282 117/120 y 116/120; estas dos series exactas elevan a 119/120 y 118/120. Salvedades ECGI edición exacta sin recibo y W2056265290 edición/DOI ambigua permanecen. Coste proveedor USD 0.0002 del presupuesto gratuito, sin prepago ni credencial. Piloto, fuentes, 555/118/1791 históricos de 2346 y 557/120 globales intactos. [Expediente reproducible](adenda-recibos-r7-dos-I-20261224/README.md). Sin nueva adjudicación ni consulta adicional.


## 24 de diciembre de 2026 · E-05 R7/R8: dos I parciales comparativas propuestas

Responsable: César Benjamín. Base exacta `21436fa3d0fd04476c355462960cebe47a78a111` (#284). Cotejo R8 de tres citantes P: uno con texto y dos fichas HTTP403 sin intento de texto, permanecen dos P; W7225742120/SRC-0230 propone I parcial por compatibilidad conceptual de roles simultáneos, §§2–3 y Tabla 1 textual propia, perspectiva sin datos empíricos nuevos. W7152552949/SRC-0229, candidata P documental del cotejo #281, propone I parcial únicamente a partir de la prosa §2.5 pp11–12, figura omitida; licencia v1 oficial reacreditada. Ambas CC BY4, edición académica derivada exacta y revisión independiente, no originales privados. No inferir identidad persistente, autoridad, mandato, acto real ni implementación. Preservados los cortes históricos de 40 P y 22 P. Se anexan sólo dos filas I y dos fuentes; proyección 572/217, 559 definitivas/122 I, histórico 2346/555/118/1791 intacto. Cobertura congelada #284 119/120 W y 118/120 edición, tras dos altas 119/122 y 118/122 hasta nuevas series; no se ejecutó consulta. Cero nuevos cierres de texto. [Expediente y pruebas](adenda-R7-R8-dos-I-20261224/README.md). Revisión exacta antes de integrar.


## 24 de diciembre de 2026 · E-05 R8: recibos propios de las dos inclusiones de #285

Responsable: César Benjamín. Corte de preparación `b85e3464dcf8b084d1c6816d213c6329a5c0f578` (#285). Series entrantes propias por W exacto de SRC-0229/W7152552949 y SRC-0230/W7225742120, corte 2026-12-12: dos peticiones públicas sin clave, HTTP 200 terminales 1/1 y 0/0 respectivamente. Un nuevo par dirigido y W citante, con DOI, sin coincidencia identificadora exacta con R7 anterior, #284, inventario histórico, piloto ni fuentes; P provisional, sin lectura ni estudio operativo, no implica elegibilidad ni novedad absoluta. Unión 1943 pares/1920 W frente a 1942/1919. El cero es un dato del índice con ese corte, no ausencia absoluta de citas. Corte congelado #284: 119/120 W terminales y 118/120 ediciones inequívocas; tras #285 antes de estos recibos: 119/122 W y 118/122 ediciones; tras los recibos: 121/122 W terminales y 119/122 ediciones conservadoras. La ficha oficial acredita v1 única de SRC-0229 y correspondencia documental con DOI arXiv base, pero la consulta al índice por W no acredita precisión por versión: 120/122 sólo si la revisión acepta esa correspondencia explícitamente. Persisten la edición ECGI exacta sin recibo y la ambigüedad DOI/edición de W2056265290. Coste reportado USD 0.0002 del presupuesto gratuito, saldo USD 0.0996, prepago cero; sin credencial ni consulta adicional. Sin cambios de piloto/fuentes, 555 decisiones definitivas, 118 I y 1791 P históricas de 2346 y 559 definitivas/122 I globales al corte #285. Dos ejecuciones offline idénticas, nueve anclas comprobadas y doce mutaciones negativas rechazadas. [Expediente reproducible](adenda-recibos-r8-dos-I-20261224/README.md). No ampliar denominadores ni declarar saturación.


## 24 de diciembre de 2026 · E-05 R7/R8: cotejo documental de salientes de cuatro I

Responsable: César Benjamín. Corte congelado posterior a #285, `b85e3464dcf8b084d1c6816d213c6329a5c0f578`. Cotejo offline y acotado a pasajes pertinentes de SRC-0227, SRC-0228, SRC-0229 y SRC-0230: 32 registros documentales (31 entradas bibliográficas y una mención no resuelta), 18 aristas con DOI impreso y 17 DOI distintos. Dos DOI exactos conocidos, correspondientes a tres aristas: Abbott 2017 conserva P histórica y Valenzuela 2025 conserva I efectiva SRC-0227; 15 DOI distintos sin coincidencia identificadora exacta al corte. Trece referencias sin DOI/W se conservan literalmente y con procedencia, sin deducción, fusión ni alta de identidad; la mención no resuelta permanece separada. No contar la atribución propia de una tabla como arista externa. Se preserva la diferencia entre cita documental saliente y serie entrante de índice: estos resultados no se suman a los 1943 pares/1920 W de la unión R7/R8 de citantes. Cero peticiones externas, cero nuevas semillas, cero decisiones, sin cambio de piloto/fuentes ni universo histórico. Dos pruebas CLI offline idénticas con once anclas exactas y diez mutaciones rechazadas en función Python; verificación adicional JavaScript separada. [Expediente de cotejo saliente](cotejo-salientes-4I-20261224/README.md). El alcance no es bibliografía exhaustiva ni prueba de elegibilidad o saturación.


## 24 de diciembre de 2026 · E-05: adenda OA11 y relectura focalizada

Responsable: César Benjamín. Base exacta 439471fc7d18948c01f004eefa222f3550482d67 (#287). E-05 #76/#131: 11 primeras aperturas OA11 (tres 403, cinco 503, una ficha sin intento PDF, dos PDF CC BY4), 8 gestiones textuales nuevas terminadas sin exclusión por falta de acceso (119 previas + 8 = 127), 10 P y E1 etapa 2 W4411095839 con revisión independiente (aporte propio de plataforma/recomendación, representación ajena). W4309569911 conserva P por edición no certificada. En grupo disjunto de 661 P se preseleccionaron títulos/categorías y releyeron sólo 40 resúmenes exactos; E1 etapa 1 W4389238056 por alcance afirmativo, 39 P conservadas (incluida W4410159612), 621 P no releídas íntegramente. Cero nuevas I o fuentes. #145 KIMAS: un cierre administrativo de issue separado, no gestión OA11 ni exclusión; once PR conservados en #287 no son cierres de texto. Proyección conjunta 574 filas, 561 decisiones globales definitivas (423 E1, 122 I, 13 E2, 3 D; 13 A aparte), 557 históricas y 1.789 pendientes de 2.346; fuentes217 intactas. No modifica el denominador ni declara fase completa. Revisión exacta e integración pendientes. [Expediente](adenda-historicas-oa11-20261224/README.md).


## 24 de diciembre de 2026 · E-05: cobertura de citas de 122 I

Responsable: César Benjamín. Base a036045cab1782ec3911da692e2622310029a046 (#289), seguimiento #76/#131. 122 I exactas conciliadas: 121 series propias terminales por W, 119 ediciones inequívocas conservadoras; ECGI no tiene W exacto, W2056265290 DOI discordante, W7152552949 recibo por W/DOI base no por arXiv v1. Tres gestiones de cobertura cerradas administrativamente con límite, no intentos textuales adicionales, exclusiones ni cero citas. Se conserva corte109 y delta13. Clases salientes mutuamente exclusivas: 50 B documentales acotadas, 54 A incidentales de índice (no bibliografía), 14 Ø, 2 negativas acotadas, 2 ambigüedades. Diez ediciones con 478 posiciones impresas enumeradas (incluidas 47 sensibles sólo ordinal, 58 reservas técnicas, 19 insuficientes y una abreviada irresuelta); dos cotejos acotados con 40 referencias pertinentes aparte. Metadatos variables, no inventar DOI/W ni afirmar novedad ni adjudicación exhaustiva; 0/122 bibliografías íntegramente adjudicadas. F-0001/Muse sigue separado. 53 vínculos exactos de inclusión al maestro, 69 sin vínculo exacto. No cambian piloto, fuentes, 122 I ni 2.346 históricas; no nueva consulta ni nueva fuente. Revisión exacta antes de integrar, sin cierre de Fase 1. [Expediente](adenda-cobertura-citas-122-20261224/README.md).
