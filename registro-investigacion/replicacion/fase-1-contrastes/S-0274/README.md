# S-0274 · Nombramiento, aceptación y acto posterior en Sea Cliff

[Issue del cotejo](https://github.com/xiidigital/PartyRole-Spec/issues/151) · [Bloque analítico relacionado](https://github.com/xiidigital/PartyRole-Spec/issues/142) · [Coordinación](https://github.com/xiidigital/PartyRole-Spec/issues/76) · Control de mandato existente: [#29, PROV](https://github.com/xiidigital/PartyRole-Spec/blob/main/02-bibliografia/delegacion.md#control-de-contexto).

## Pregunta acotada

¿Puede una secuencia de registros primarios del mismo organismo distinguir evidencia de nombramiento de un cargo, aceptación explícita y acto posterior registrado en ese cargo, conservando sus tiempos y alcance?

Este caso se limita a los actos asentados por la Village of Sea Cliff, Nueva York. No prueba validez legal independiente, desempeño general, persistencia de sistemas ni conducta fuera de las actas.

## Procedencia y localizadores

Consulta dirigida del sitio oficial de Sea Cliff el 2026-12-16, 06:03 CDMX. Consultas usadas: `site:seacliff-ny.gov "Edward Lieberman" "Mayor" minutes` y búsqueda de las actas por fecha. Los tres documentos siguientes se abrieron en la herramienta web desde el dominio municipal y se leyeron in situ. No se descargaron, guardaron, adjuntaron ni redistribuyeron PDFs.

| Registro | Contexto y fecha del documento | Evidencia que declara | Versión y alcance |
| --- | --- | --- | --- |
| [Acta del 17-oct-2016, resolución 48, p. 3](https://www.seacliff-ny.gov/sites/g/files/vyhlif3786/f/minutes/web10-17-16-board-meeting.pdf#page=3) | Board of Trustees, Village of Sea Cliff; 17-oct-2016 | Programa la elección general para el 21-mar-2017; indica vencimiento del periodo de alcalde el 03-abr-2017. | PDF servido por el sitio oficial; no declara edición o etiqueta de borrador/final. Se usa solo para situar el límite temporal del mandato citado en la siguiente acta. |
| [Acta del 28-nov-2016, p. 1](https://www.seacliff-ny.gov/sites/g/files/vyhlif3786/f/minutes/web11-28-16-board-meeting.pdf#page=1) | Board of Trustees, reunión en Village Hall; 28-nov-2016 | Tras la renuncia efectiva del Mayor Bruce Kennedy, la junta nombró a Deputy Mayor Edward Lieberman como Mayor para completar el año oficial. El acta dice que Lieberman aceptó el nombramiento y firmó un juramento de cargo. | PDF servido por el sitio oficial; no declara edición o etiqueta de borrador/final. El texto acota el nombramiento al resto del año oficial; no se extiende aquí más allá del vencimiento reportado para el 03-abr-2017. |
| [Acta del 30-ene-2017, p. 1](https://www.seacliff-ny.gov/sites/g/files/vyhlif3786/f/minutes/web01-30-17-board-meeting.pdf#page=1) | Board of Trustees, reunión en Village Hall; 30-ene-2017 | Lista a Lieberman como Mayor y registra que nombró a Michael Mandarino Superintendent of Building Department, efectivo el 01-feb-2017, para el resto del año oficial. | PDF servido por el sitio oficial; no declara edición o etiqueta de borrador/final. El acta registra un acto atribuido a Lieberman en esa calidad; no verifica su ejecución posterior. |

No se encontró una licencia de redistribución indicada en estos PDFs. No se les asigna SRC ni se calculan huellas porque no se hizo copia local. El registro completo accesible desde el sitio oficial es el testimonio documental usado, no una afirmación de archivo durable.

## Matriz de evidencia

| Distinción | Observación documental | Decisión acotada |
| --- | --- | --- |
| Nombramiento/asignación de cargo | La junta declara que nombra a Lieberman como Mayor por el resto del año oficial. | Nombramiento documentado por el acta; no implica por sí solo aceptación o acto posterior. |
| Aceptación | El acta declara que Lieberman aceptó y firmó juramento de cargo. | Aceptación documentada separadamente; no demuestra ejercicio. |
| Acto posterior | La reunión del 30-ene-2017 lo identifica como Mayor y el acta le atribuye nombrar a un Superintendent, con vigencia a partir del 01-feb-2017. | Acción posterior registrada en el mismo periodo de cargo; no demuestra ejecución independiente después de la reunión ni desempeño habitual. |
| Delegación de autoridad | No se cotejó un instrumento externo de facultades o su vigencia, más allá de lo que las actas registran como actos de la junta y del Mayor. | No elevar la secuencia a prueba general de mandato legal. Reutilizar, sin repetir, los límites del control PROV de #29. |
| Evidencia faltante | No hay observación externa de si el nombramiento de Superintendent se ejecutó; tampoco se examina continuidad posterior al 03-abr-2017. | No inferir hechos fuera del alcance temporal o de los registros disponibles. |

## Reproducción manual

1. Abrir cada enlace municipal anterior en la página indicada.
2. Confirmar en el texto la fecha de reunión, la resolución/cargo, las expresiones de nombramiento y aceptación, y el acto del 30-ene-2017.
3. Comparar el fin de periodo informado en la resolución del 17-oct-2016 con el alcance “resto del año oficial” de la decisión del 28-nov-2016.
4. Completar la matriz por separado: nombramiento = documentado; aceptación = documentada; acto posterior = registrado en acta; ejecución externa del acto = no acreditada por estas fuentes.

La frase “no acreditado” —incluido “No / no” en el fixture de [#142](https://github.com/xiidigital/PartyRole-Spec/issues/142)— describe solo el alcance de evidencia observada; no niega que el hecho haya ocurrido ni prueba vacancia. Se conserva también el negativo temporal de #142: un instrumento de delegación vencido antes del acto no acredita facultad vigente para ese acto.

```mermaid
flowchart LR
  A[17 oct 2016: término previsto hasta 3 abr 2017] --> B[28 nov: nombramiento temporal]
  B --> C[Aceptación y juramento asentados]
  C --> D[30 ene: acto atribuido al Mayor]
  D --> E[01 feb: vigencia indicada]
  E -. no prueba ejecución externa .-> F[Hecho posterior no verificado]
```

## Resultado y límites

El expediente proporciona un ejemplo verificable de separación documental entre nombramiento formal, aceptación expresa y acto posterior registrado. El acto final se encuentra dentro del periodo descrito por el nombramiento temporal según las fechas que dan las actas. La inferencia se limita a esos registros y fechas: no demuestra facultad general, delegación legal independiente, ejecución efectiva ni conducta fuera del expediente.

No se reanudan E-05, Scopus ni la paginación; no se cambian STATUS, índice o alcance de #29.