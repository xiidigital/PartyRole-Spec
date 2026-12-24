# Cotejo del original Miranda et al. (2016)

[Seguimiento #3/F-0001](https://github.com/xiidigital/PartyRole-Spec/issues/3) · [PR-03: corte de salientes #207](https://github.com/xiidigital/PartyRole-Spec/pull/207) · [Reclamo de este bloque #76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7861942123) · [Inventario fijo](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/02-bibliografia/rastreo-semillas.md#referencias).

Cotejo del original: 19 de diciembre de 2026. Esta adenda registra una lectura nueva del original citado; no modifica #207, el inventario maestro, las etiquetas históricas ni la selección.

## Identidad y versión

La referencia de SRC-0003 §3.3 p. 167 es Miranda et al. (2016), *An Ontological Analysis of Capability Modeling in Defense Enterprise Architecture Frameworks*. El registro identifica la obra por su título; no asigno DOI porque no quedó establecido en las fuentes consultadas.

La copia cotejada es el artículo de las actas **CEUR Workshop Proceedings, Vol. 1862, paper-01**, doce páginas, con Gabriel M. Miranda, João Paulo A. Almeida, Carlos L. B. Azevedo y Giancarlo Guizzardi como autores. El [PDF servido desde CEUR](https://ceur-ws.org/Vol-1862/paper-01.pdf) abrió y su primera página coincide en título y autoría con la obra del inventario. El registro de volumen visible en el índice de CEUR distribuido por un espejo público declara CC BY 4.0 para el volumen y los artículos individuales; la página HTML directa de ese registro no fue accesible en esta sesión, por lo que no traté esa nota como verificación independiente de derechos del archivo. En el corte original no se conservó ni republicó el PDF. En la conciliación del 24 de diciembre se verificó la [política primaria de CEUR-WS](https://www.ceur-ws.org/HOWTOSUBMIT.html), que permite uso privado y académico de los volúmenes antiguos; la licencia CC BY 4.0 adoptada para volúmenes nuevos desde 2019 no se atribuye retroactivamente a este artículo. La copia exacta se conservó privadamente para investigación; no se publica ni se afirma permiso para republicación.

La ficha de SRC-0003 registra la llamada y la entrada bibliográfica en el texto citante. Este cotejo **no vuelve a inspeccionar visualmente esa llamada**. Tampoco transfiere evidencia a la cita conjunta de Merrell et al. (2019), que es otra obra.

## Evidencia primaria y localizadores

- **§2, pp. impresas 12–13 (PDF físico 2–3)**: el artículo trata disposiciones como momentos que pueden manifestarse en eventos; el ejemplo del imán distingue tener la disposición de que ocurra su manifestación, que depende de una situación. La fuente presenta este pasaje como fundamento ontológico, no como observación de una organización.
- **§3.1, pp. impresas 14–15 (PDF físico 4–5; pasaje central en p. 15)**: en el metamodelo de DoDAF, capacidad es un tipo de segundo orden y `capabilityOfPerformer` representa una especialización entre tipos. El artículo señala una posible desalineación entre la definición de capacidad y cómo los modelos nombran esos elementos. Esa relación de tipos no es una asignación de una persona a un rol.
- **§4.3, pp. impresas 18–19 (PDF físico 8–9; ejemplo y medición en p. 19)**: en el análisis con UFO, una capacidad puede conceptualizarse como disposición individual que inhiere en el sustancial capaz; el ejemplo es la capacidad de volar de un avión. El texto vincula reificar la capacidad con poder medirla y seguir su mejora o los cambios de recursos. Sigue siendo estructura conceptual: no documenta un avión real ni un acto organizacional.

La prosa anterior de §2 también distingue eventos de entidades persistentes (§2, pp. impresas 12–13; PDF físico 2–3): una disposición puede mantenerse sin manifestación; bajo condiciones, su manifestación es un evento. Esta distinción solo sustenta separar capacidad potencial de evento; no identifica por sí misma quién realizó un acto.

## Aporte y límite frente a las preguntas oficiales

- **RQ-03:** ofrece una distinción pertinente entre capacidad como tipo/disposición y su instancia individual; no define parties, roles ni asignaciones.
- **RQ-04:** explicita compromisos distintos en IDEAS y UFO: la primera trata propiedades como tipos bajo una lectura perdurantista; UFO permite reificar momentos/disposiciones que inhieren en sustanciales.
- **RQ-05:** muestra una consecuencia de expresividad: representar la disposición misma permite describir y medir propiedades de una capacidad individual; la lectura no evalúa una implementación organizacional.
- **RQ-06:** compara esas conceptualizaciones y señala problemas de alineación entre los metamodelos de DoDAF, MODAF y NAF y su interpretación ontológica. No establece equivalencia entre ellas.

Para parties y roles, el uso es acotado: sirve como contraste conceptual contra inferir ejercicio a partir de capacidad. No respalda una identidad de party, la asignación contextual o vigente de un rol, una facultad, un mandato, ni un evento real ejecutado por una persona u organización. La manifestación por evento en el modelo no acredita ejercicio de rol en el mundo.

```mermaid
flowchart LR
  S["SRC-0003 §3.3 p. 167<br/>cita a Miranda et al."] --> C["Capacidad conceptualizada<br/>como disposición"]
  C --> I["Disposición individual<br/>inhiere en un portador"]
  I -->|puede manifestarse bajo condiciones| E["Evento de manifestación"]
  C -. "no implica" .-> A["Asignación de un rol a una party"]
  E -. "no acredita por sí solo" .-> X["Acto organizacional observado"]
  A -. "no implica" .-> M["Mandato o autoridad"]
```

## Estado del rastreo

En el head fijo de [#207](https://github.com/xiidigital/PartyRole-Spec/pull/207), Miranda (O08) figura entre las seis obras cuyo original no estaba cotejado en ese corte. Esta lectura posterior añade un cotejo del original para esa obra y no añade una mención ni una obra al denominador 15/14. Los ocho cotejos y seis pendientes de #207 permanecen como registro del estado de ese head; esta adenda no reescribe su tabla ni pretende ser un nuevo recuento global. O08 no se convierte aquí en inclusión formal de fase 1.


## Resguardo privado y revalidación · 2026-12-24

Recuperé la URL oficial exacta `https://ceur-ws.org/Vol-1862/paper-01.pdf` (HTTP 200, 659088 bytes, 12:22:10 CDMX); SHA-256 `3f0fcb048332bf10ddce408dcac7f36395759d67236bc7a7dcafd0807fe2cc57`, idéntico a la comprobación de recuperación anterior. Nombre lógico de la copia privada `miranda-2016-ceur-vol1862-paper01.pdf`, acceso privado duradero autorizado para investigación, sin archivo público. La lectura local posterior confirmó 12 páginas, título y los cuatro autores; recalculó la misma huella y verificó los tres pasajes. Se rectificaron las páginas impresas de §§3.1 y 4.3 y se indicaron páginas físicas para reproducir el cotejo. La política histórica CEUR acredita uso privado/académico, no atribuye CC BY 4.0 a esta manifestación ni permite afirmar redistribución. El usuario puede comprobar copia y huella en la custodia privada; el checkout público solo conserva esta traza. No se reabrió el HTML del volumen ni se incorporó binario. No se cambia selección, cita conjunta de SRC-0003, denominador ni #207.
