# Auditoría de los lotes recuperados fuera de S-0268 · E-08

**Alcance.** Cotejo offline de los 300 registros que ya constan en las exportaciones E-05: OpenAlex páginas 1 y 2, y Crossref página 1. No se hicieron consultas nuevas. Esta adenda amplía el inventario de las 33 filas S-0268; no reemplaza las exportaciones ni cambia E-05.

## Cobertura y clasificación

| Procedencia | Filas originales | Etiqueta histórica por título | Situación E-08 de las filas fuera de S-0268 |
|---|---:|---|---|
| OpenAlex p. 1 | 100 | 22 pertinentes; 33 dudosas; 45 ajenas | Tras separar S-0268, 7 filas enlazan 7 obras/entradas piloto (seis por DOI y Masolo→SRC-0002 por duplicado explícito); 60 filas no tienen cruce piloto exacto y siguen ambiguas solo por metadatos. |
| OpenAlex p. 2 | 100 | 0 pertinentes; 10 dudosas; 90 ajenas | 2 filas enlazan Trubina (lectura dirigida posterior) y Witt 2020 (capítulo sin lectura completa); 98 filas siguen ambiguas solo por metadatos. |
| Crossref p. 1 | 100 | 7 pertinentes; 67 dudosas; 26 ajenas | 3 filas/3 obras repiten por DOI exacto registros de OpenAlex (Fales, Natanson y Asuquo); 94 siguen ambiguas solo por metadatos y 3 conservan seguimientos previos (#139 ×2; #137 ×1). |
| **Total** | **300 filas de proveedor** | **29/110/161 etiquetas históricas** | **267 residuales: 12 filas/9 obras con cruce exacto, 252 ambiguas solo por metadatos, y 3 seguimientos previos; más 33 filas S-0268. En el total hay 13 filas/10 obras enlazadas exactamente; 236 residuales con DOI y 31 sin DOI.** |

Las etiquetas “pertinente”, “dudoso” y “ajeno” son el resultado histórico del cribado de **títulos**; aquí no se elevan a inclusión o exclusión temática. Entre las 300 filas hay 267 registros con DOI que forman 263 DOI distintos y cuatro pares con coincidencia exacta entre índices. En las 267 filas restantes tras separar los 33 IDs S-0268 hay 236 filas con DOI, 233 DOI distintos y tres repeticiones entre índices; otras 31 no tienen DOI y no se deduplican por semejanza de título. Se conservan las filas de cada índice para no perder procedencia.

La exportación contiene metadatos y títulos, no resúmenes ni textos fuente. En las 267 filas residuales, 252 no tienen cruce piloto exacto y quedan como `ambiguo_metadatos_solo`; 12 filas enlazan nueve obras ya anotadas en los registros del piloto; tres conservan seguimientos previos (#139 ×2, #137 ×1). En las 33 filas S-0268 aparece un cruce exacto adicional y una colisión de título sin ID/DOI que se registra como ambigua, sin transferir identidad ni lectura. El total es 13 filas/10 obras con coincidencia exacta de ID, DOI o duplicado explícito y una coincidencia de título separada. La lectura piloto no adjudica E-08: no activa ni excluye fuentes automáticamente. En particular, las tres filas de metadatos/título sin lectura de contenido siguen con ese límite explícito, pero ya no se confunden con filas sin antecedente piloto. E-05, sus etiquetas históricas y hashes se mantienen literalmente. La [matriz por fila](disposiciones-resto-E08.csv), el [cruce completo de 300](cruce-piloto-E08.csv) y la [lista de ambigüedades](ambiguedades-piloto-E08.csv) enlazan procedencia, localizador, nivel de lectura, mecanismo/RQ solo cuando está documentado y límite.

El registro de fuentes y BibTeX de `main` se cotejó por DOI: el único cruce con estas filas es SRC-0178/W4405883415, ya contenido entre los 33 registros tratados por S-0268. No se detectó otro DOI de las filas restantes como fuente activa. Esto no afirma exhaustividad fuera de esos registros.

## Antecedentes del piloto vinculados por ID/DOI

El cruce comprende cinco filas de proveedor con lectura completa registrada (cuatro obras), cinco filas con lectura dirigida/parcial (cuatro obras) y tres filas de proveedor con solo metadatos o título sin lectura de contenido (dos obras). La fila de Masolo se vincula a SRC-0002 mediante `duplicado_de`, sin DOI propio. El libro de Witt 2023 pertenece a la capa S-0268; el capítulo de Witt 2020 es otra obra. Se enlazan los antecedentes versionados; no se volvió a abrir ni leer ninguna fuente primaria en esta auditoría:

| Obra y filas E-08 | Localizador de lectura registrado | Mecanismo descrito en el pase y RQ asociado | Límite E-08 |
|---|---|---|---|
| Loebe, DOI `10.3233/APO-2007-031`, `W2121939662` (OpenAlex p. 1) | [pases-piloto.md · Loebe](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L23-L29) | Jugador–individuo/universal de rol–contexto; criterios de identidad del individuo de rol (RQ-03); tensiones sobre dinamicidad/transferencia (RQ-06). | Lectura piloto acreditada; mecanismo transferible E-08 no re-adjudicado. |
| Boella y van der Torre, DOI `10.1007/s10506-007-9030-8`, `W2099405401` (OpenAlex p. 1) | [pases-piloto.md · Boella y van der Torre](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L31-L37) | Dependencia institución–rol y poderes institucionales; RQ-05. El pase identifica manuscrito de autor de 2005, pp. 1–15. | Versión de autor; no se cotejaron cambios editoriales ni se adjudicó E-08. |
| Calafiore et al., DOI `10.4230/LIPIcs.COSIT.2017.6`, `W2760571717` (OpenAlex p. 1) | [pases-piloto.md · Calafiore et al.](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L39-L45) | Roles antirrígidos/fundados, prácticas colectivas y temporalidad (RQ-03/04); marco estático y recurrencia sin formalizar. | Lectura piloto acreditada; mecanismo transferible E-08 no re-adjudicado. |
| Asuquo y Usip, DOI `10.25046/aj030235`, `W2804814898` (OpenAlex p. 1 y Crossref p. 1) | [pases-piloto.md · Asuquo y Usip](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L55-L61) | Roles como modos de interacción determinados por interfaces, con límite sobre identidad, normatividad y vigencia (RQ-03/05/06). | Una obra, dos filas de proveedor por DOI; caso límite, no definición ni adjudicación E-08. |
| Masolo / SRC-0002, `W7250647378` (OpenAlex p. 1) | [piloto.csv](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/piloto.csv#L14) declara `duplicado_de=SRC-0002`; [semillas.md](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/semillas.md#L15-L21) registra §§3.2–3.3 y §4.1. | Lectura dirigida de la semilla: concepto/descripción social separados, rol antirrígido y fundado, clasificación temporal; se enlaza solo a las RQ anotadas en la semilla. | El registro no aporta DOI para W725; el ID más el campo de duplicado vinculan la fila a la semilla. No es una segunda lectura ni una obra adicional. |
| Natanson, DOI `10.1007/978-3-642-85978-6_18`, `W2198544034` (OpenAlex p. 1 y Crossref p. 1) | [pases-piloto.md](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L15-L21) | Vista previa editorial pp. 255–256; el pase documenta rol/unidad cultural, posición/unidad social, self/unidad de personalidad (RQ-03/04). | Dos filas de proveedor, una obra; solo dos páginas de vista previa, no lectura completa. |
| Trubina, DOI `10.32326/2618-9267-2023-6-3-105-117`, `W4405285128` (OpenAlex p. 2) | Estado inicial en [pases-piloto.md](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L7-L13); cierre en [piloto-cierre-fase-0.csv](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/piloto-cierre-fase-0.csv#L3), [#79](https://github.com/xiidigital/PartyRole-Spec/issues/79#issuecomment-7716474816). | Lectura dirigida posterior de pp. 112–114: posibilidad de elegir un rol se separa de su manifestación actual; el pase asocia RQ-03. | El pase inicial de metadatos no anula el cotejo posterior; tampoco es lectura completa ni prueba una asignación/ejercicio concreto. |
| Witt, *Social Goodness*, DOI `10.1093/oso/9780197574799.001.0001`, `W4381888725` (S-0268) | Estado inicial en [pases-piloto.md](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/02-bibliografia/pases-piloto.md#L47-L53); lectura dirigida posterior en [cierre piloto](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/piloto-cierre-fase-0.csv#L8) y [#81](https://github.com/xiidigital/PartyRole-Spec/issues/81#issuecomment-7716478534). | El pase posterior registra pp. 12–16, 40–44 y 119–122; la tabla vincula páginas/alcance y RQ-04/05 según el pase, no por el cruce. | Libro 2023, lectura dirigida, no libro completo. La decisión S-0268 de E-05 y el estado E-08 `ambiguo_en_espera` permanecen intactos. |
| Fales, DOI `10.1177/004839317700700202`, `W2013175759` (OpenAlex p. 1 y Crossref p. 1) | [piloto.csv](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/piloto.csv#L5), [cierre piloto](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/piloto-cierre-fase-0.csv#L2), [#78](https://github.com/xiidigital/PartyRole-Spec/issues/78). | Sin pasaje leído registrado; no se atribuye mecanismo ni RQ. | Dos filas de proveedor, una obra identificada; el contenido sigue sin lectura. |
| Witt, “What Explains Social Role Normativity?”, DOI `10.4324/9780429435393-7`, `W3012288473` (OpenAlex p. 2) | [cierre piloto](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/piloto-cierre-fase-0.csv#L10), [salida de fase 0](https://github.com/xiidigital/PartyRole-Spec/blob/44b4fcfc3d1a5ea4373cca7ccbd68e147a71511b/registro-investigacion/salida-fase-0.md#piloto-décimo-registro-nuevo). | El piloto registra identidad del capítulo y que no se leyó completo; no se asigna mecanismo/RQ. | Capítulo 2020 distinto del libro 2023 de Witt; no hereda su lectura dirigida. |

Conteo: 13 filas exactas (12 en residuales y 1 en S-0268), 10 obras distintas; las filas de Fales, Natanson y Asuquo conservan dos procedencias cada una. La colisión de título `W4402326894` con Witt no se une: falta ID/DOI exacto. En 267 residuales, 252 no tienen cruce piloto exacto, 12 sí tienen antecedente exacto, y 3 mantienen seguimientos previos. Las obras con lectura previa parcial, dirigida o sin lectura siguen con su nivel/límite propio; ninguno de estos vínculos decide inclusión/exclusión E-08.

## Fuentes ya seguidas y casos prioritarios

| Obra / identificador en el lote | Seguimiento | Aporte comprobable en el registro existente | Estado de esta auditoría |
|---|---|---|---|
| Boella y van der Torre (2006), DOI `10.1007/11961536_6`, Crossref p. 1 fila 40, SRC-0172 | [PR-13 / #139](https://github.com/xiidigital/PartyRole-Spec/pull/139) y [#133](https://github.com/xiidigital/PartyRole-Spec/issues/133) | La nota histórica describe roles institucionales dentro de una organización y el alcance de conductas; lo trata como candidato formal para RQ-03–RQ-06. | No excluir. El PR-13 sigue fuera de `main`; su problema de conservación/durabilidad sigue abierto. No se leyó, descargó ni copió ningún PDF en este bloque. |
| Henriksson et al. (2008), DOI `10.1007/978-3-540-88737-9_9`, Crossref p. 1 fila 42, SRC-0173 | [PR-13 / #139](https://github.com/xiidigital/PartyRole-Spec/pull/139) y [#133](https://github.com/xiidigital/PartyRole-Spec/issues/133) | La nota histórica distingue tipo base, modelo contextual de roles y axiomas puente; identifica un modelo formal estático. | No excluir. Se mantiene candidato pendiente de reconciliación y del mismo problema de conservación; no se rehace su lectura. |
| *Towards an Ontology of Roles and States*, DOI `10.1007/s10670-025-01036-1`, Crossref p. 1 fila 45 | Lista de contrastes por priorizar en el README histórico | Solo se conoce el título y los metadatos del lote. | Prioridad de lectura ya anotada, no decisión de pertinencia. El título no prueba una teoría transferible. |
| *A common ontology of agent communication languages*, DOI `10.3233/apo-2007-043`, Crossref p. 1 fila 96 | [PR-14 / #137](https://github.com/xiidigital/PartyRole-Spec/pull/137), integrado en `4a9c3deaad8533a0bb680fbd330cd76d8f9128ea` | Contraste de roles, agentes y compromisos ya registrado en su alcance. | Reutilizar esa evidencia y sus límites; no crear una lectura duplicada ni una inclusión E-08 por título. |

Los derivados ya inspeccionados se mantienen separados por artefacto: [S-0273/#148](https://github.com/xiidigital/PartyRole-Spec/pull/148) se excluye del corpus directo por la lectura registrada de expectativas socioculturales sin mecanismo formal transferible; su P1 de conservación no queda resuelto por esa decisión. En [#155](https://github.com/xiidigital/PartyRole-Spec/pull/155), OCS/SRC-0176 sigue como candidato formal acotado y Miyata/SRC-0177 como fuente contextual; no se excluye el PR entero. KIMAS/S-0272/#170 es un contraste formal exploratorio con límites de versión y reproducción. #149/#150 son fixtures sintéticos, no fuentes bibliográficas. Ninguno de estos estados se deduce solo de una etiqueta del título.

## Alertas léxicas sin exclusión

Siete títulos restantes de OpenAlex p. 2 contienen términos de género, feminismo, relaciones de género o vulnerabilidad de mujeres. Se registran solo como alertas para que una revisión posterior lea constructo y mecanismo, no como exclusiones:

- W2789474909, DOI `10.13140/rg.2.2.18288.97283`, *The Status of Gender and its Roles in the Narrative of Actor-Network Theory* (histórico: dudoso).
- W2913464775, sin DOI, *Examining precontact Inuit gender complexity...* (histórico: ajeno).
- W2905575552, DOI `10.4324/9780429495243-10`, *Existentialist, Poststructural, and Postmodern Feminisms* (histórico: ajeno).
- W7218772746, DOI `10.31004/joecy.v6i1.8210`, reconstrucción de igualdad de género en el Corán (histórico: ajeno).
- W3154425413, DOI `10.31982/knts.2018.03.25.1.109`, controversia de género en 1 Corintios (histórico: dudoso).
- W7147214303, DOI `10.23917/qist.v5i2.15375`, relaciones de género en el Corán (histórico: ajeno).
- W7134249745, DOI `10.3390/healthcare14050693`, experiencia de mujeres en el periodo posparto (histórico: ajeno).

No se dispone aquí de los abstracts o fuentes de estas siete obras para determinar si contienen un mecanismo formal adicional. La decisión segura es mantenerlas fuera de la bibliografía activa y sin exclusión temática definitiva.

## Consultas futuras propuestas, no ejecutadas

La E-08 publicada todavía no especificaba strings de búsqueda futuros. Esta adenda propone un conjunto delimitado **solo como plan sujeto a revisión**: OpenAlex, campo `title_and_abstract.search`, fecha superior `2026-12-12`, seis expresiones (dos por dimensión), una primera página por expresión y sin continuar cursor. No se ejecutaron. Esto no cambia cuotas, parada ni alcance de E-05; cualquier recuperación requeriría revisar E-08 y aprobar por separado los parámetros operativos.

| Dimensión | Expresiones propuestas | Pregunta a la que apuntan |
|---|---|---|
| Parte e identidad | `"party identity" ontology`; `"party model" identity role` | RQ-03: identidad/individuación de parte o agente. |
| Asignación contextual y temporal | `"role assignment" context time`; `"temporal role" party` | RQ-04–RQ-05: vínculo de asignación, contexto e intervalo. |
| Facultad, delegación y ejercicio | `"role delegation" authority`; `"agent commitment" delegation authority` | RQ-05–RQ-06: facultad, delegación y acto observado. |

No se vuelve a buscar la cadena genérica “social roles”. Las expresiones son ideas acotadas para una recuperación futura; la pertinencia seguirá dependiendo de la estructura y mecanismo comprobados, no de la coincidencia de términos. Scopus permanece pausado, E-06 pendiente y E-05 inalterado.

## Reproducción

Desde la raíz:

~~~sh
python3 registro-investigacion/replicacion/fase-1-roles/verificar_restantes_E08.py > /tmp/e08-restantes-1.json
python3 registro-investigacion/replicacion/fase-1-roles/verificar_restantes_E08.py > /tmp/e08-restantes-2.json
cmp /tmp/e08-restantes-1.json registro-investigacion/replicacion/fase-1-roles/corrida-1-restantes-E08.json
cmp /tmp/e08-restantes-2.json registro-investigacion/replicacion/fase-1-roles/corrida-2-restantes-E08.json
cmp /tmp/e08-restantes-1.json /tmp/e08-restantes-2.json
sha256sum -c registro-investigacion/replicacion/fase-1-roles/SHA256SUMS
~~~

El verificador comprueba que las 267 filas son exactamente las exportaciones menos los 33 IDs S-0268, y cruza también las 33 filas S-0268. Preserva exportaciones/campos E-05, exige trazabilidad por ID/DOI o duplicado explícito, y falla si una coincidencia exacta queda en la categoría genérica `ambiguo_metadatos_solo`. Detecta 13 filas/10 obras exactas (12/9 residuales y 1/1 S-0268), 252 residuales sin cruce exacto, tres seguimientos previos y una colisión exacta de título sin ID/DOI que se mantiene ambigua. El cruce identifica por separado lectura completa, dirigida/parcial y ausencia de contenido leído. Dos ejecuciones offline producen la salida idéntica SHA-256 `f6b2b1891e5b4081e29f7eaeb1c02cad0cc101d6fb0d7e2adf80864bf9c39914`, igual a `corrida-1-restantes-E08.json` y `corrida-2-restantes-E08.json`; el CSV de 300 filas tiene SHA-256 `3010cf3d0ac1816137149952046cab98a6fed46aa603843db62487601b826040`. `SHA256SUMS` verifica el paquete junto con las exportaciones originales. No relee fuentes, no evalúa elegibilidad E-08 final ni estima exhaustividad.

