# Auditoría de los lotes recuperados fuera de S-0268 · E-08

**Alcance.** Cotejo offline de los 300 registros que ya constan en las exportaciones E-05: OpenAlex páginas 1 y 2, y Crossref página 1. No se hicieron consultas nuevas. Esta adenda amplía el inventario de las 33 filas S-0268; no reemplaza las exportaciones ni cambia E-05.

## Cobertura y clasificación

| Procedencia | Filas originales | Etiqueta histórica por título | Situación E-08 de las filas fuera de S-0268 |
|---|---:|---|---|
| OpenAlex p. 1 | 100 | 22 pertinentes; 33 dudosas; 45 ajenas | Se separan 33 dudosas S-0268 ya auditadas. Las 67 restantes (22/45) quedan sin decisión de contenido. |
| OpenAlex p. 2 | 100 | 0 pertinentes; 10 dudosas; 90 ajenas | Las 100 quedan sin decisión de contenido. |
| Crossref p. 1 | 100 | 7 pertinentes; 67 dudosas; 26 ajenas | Las 100 quedan sin decisión de contenido, conservando coincidencias por DOI y procedencia. |
| **Total** | **300 filas de proveedor** | **29/110/161 etiquetas históricas** | **267 filas fuera del overlay S-0268: 236 con DOI y 31 sin DOI.** |

Las etiquetas “pertinente”, “dudoso” y “ajeno” son el resultado histórico del cribado de **títulos**; aquí no se elevan a inclusión o exclusión temática. Entre las 300 filas hay 267 registros con DOI que forman 263 DOI distintos y cuatro pares con coincidencia exacta entre índices. En las 267 filas restantes tras separar los 33 IDs S-0268 hay 236 filas con DOI, 233 DOI distintos y tres repeticiones entre índices; otras 31 no tienen DOI y no se deduplican por semejanza de título. Se conservan las filas de cada índice para no perder procedencia.

La exportación contiene metadatos bibliográficos y título, no resúmenes ni texto completo. Por eso las 267 filas reciben `ambiguo_metadatos_solo`, salvo anotaciones de seguimiento ya existentes. Ninguna se añade a la bibliografía activa ni se excluye por su título. Las etiquetas históricas y los hashes E-05 permanecen intactos. La [matriz fila por fila](disposiciones-resto-E08.csv) conserva ID del proveedor, DOI, título y etiqueta E-05 al lado de la disposición nueva.

El registro de fuentes y BibTeX de `main` se cotejó por DOI: el único cruce con estas filas es SRC-0178/W4405883415, ya contenido entre los 33 registros tratados por S-0268. No se detectó otro DOI de las filas restantes como fuente activa. Esto no afirma exhaustividad fuera de esos registros.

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
cmp /tmp/e08-restantes-1.json /tmp/e08-restantes-2.json
sha256sum -c registro-investigacion/replicacion/fase-1-roles/SHA256SUMS
~~~

El verificador comprueba que las 267 filas son exactamente las exportaciones menos los 33 IDs S-0268, copia sus etiquetas históricas, valida el cruce DOI y comprueba que ninguna fila residual se promueve o excluye por título. Es una validación de inventario/procedencia, no lee abstracts ni fuentes, no estima exhaustividad y no resuelve elegibilidad final.

