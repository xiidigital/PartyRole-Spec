# Dependencias verificables para la salida de fase 1

## Estado vigente: cobertura lista para integrar y recibos por semilla

Corte 20-12-2026, Ciudad de México. En [#240](https://github.com/xiidigital/PartyRole-Spec/pull/240), la cobertura ya se concilió: **22 celdas, 2.241 apariciones operativas y 300 filas excedentes fuera del total**. La decisión [preserva 7/100 como corte registrado y 11/100 como sensibilidad](https://github.com/xiidigital/PartyRole-Spec/commit/a751aed194b8df0ca2160b0c538bfe45f63cd27f), sin nuevas consultas ni páginas. Aún está en borrador, no en main. Este estado actualiza las dependencias históricas que se conservan abajo.

**Citas entrantes:** el [instrumento fijado](https://github.com/xiidigital/PartyRole-Spec/blob/713212b611fc384c513651df70b2ad5a292cd392/registro-investigacion/piloto.csv) tiene **30 I distintas** (siete históricas y 23 del borrador). **15 tienen recibo válido como semilla en R1–R4 y 15 no**. Los recibos no constituyen por sí mismos una ronda completa con cero obras elegibles nuevas; no cubren el requisito de referencias salientes.

| Recibo | Semillas incluidas con cobertura vigente |
| --- | --- |
| [R1: consultas por semilla](https://github.com/xiidigital/PartyRole-Spec/blob/713212b611fc384c513651df70b2ad5a292cd392/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/consultas-cites-ronda1.json) | `W2121939662`, `W2099405401`, `W2760571717`, `W2804814898` |
| [R2: manifiesto de semillas](https://github.com/xiidigital/PartyRole-Spec/blob/713212b611fc384c513651df70b2ad5a292cd392/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json) | `W2038429440`, `W7250647378`, `W3135634956` |
| [R3: cuatro recibos](https://github.com/xiidigital/PartyRole-Spec/blob/713212b611fc384c513651df70b2ad5a292cd392/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r3-20261220/datos) | `W7138911676`, `W4404868183`, `W7241990778`, `W7134900205` |
| [R4: recibos](https://github.com/xiidigital/PartyRole-Spec/blob/713212b611fc384c513651df70b2ad5a292cd392/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/datos) | `W4206325157`, `W3161906559`, `W2133727307`, `W3204449497`; W2998269553 tiene recibo, pero no I. |

**Sin recibo:** `W1577370705`, `W2213201536`, `W2019546779`, `W2130485792`, `W2171475148`, `W4387492937`, `W4400020954`, `W4385073874`, `W4311858218`, `W4405376743`, `W7140189198`, `W4319881075`, `W3199651620`, `W2145906432`, `W2160536524`. No se incluyen expedientes A, controles ni propuestas sin fila I. No tomar este corte como autorización para consultar.

**Cómo se replicó:** parsear `piloto.csv` respetando comillas; filtrar `etapa2=I` y traducir SRC-0001/2/3 por `identity_record.openalex_id` del manifiesto R2. Para R1 usar `seed_id`, HTTP 200 y total igual a filas recibidas. Para R2 exigir identidad verificada, páginas consecutivas, HTTP 200, total constante y suma de filas igual a lo declarado. Para R3/R4 tomar `seed_id` del recibo, no una fila citante; exigir HTTP 200, filas iguales al total y `has_more=false`. Intersectar con las I únicas y restar la intersección. Control negativo ejecutado: al retirar el cero válido de Masolo (W7250647378), el cruce baja de 15 a 14; el cero del caso contextual W2998269553 no lo repone. No se ejecutaron llamadas al índice ni se modificó la captura.


**Corte de repositorio:** `main` `525fe2c770ea42ffb46386883edc3d9c81fa900b`. **Protocolo vigente:** E-05; [protocolo fijado](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/01-protocolo-investigacion/protocolo-investigacion.md#L71-L126), blob `152454ac78484f237d5093e6f7428b61649fdbc6`. **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131), [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) y [#29](https://github.com/xiidigital/PartyRole-Spec/issues/29). Este mapa ordena trabajo ya registrado; no ejecuta consultas, decide inclusión formal, ratifica enmiendas ni cierra fase.




## Cruce de procedencias con las 2.241 filas de cobertura · 20-12-2026, CDMX

Cotejé las 17 obras del bloque (16 ya dictaminadas, más Caetano y Tribolet) contra [las 2.241 filas archivadas de #240](https://github.com/xiidigital/PartyRole-Spec/blob/b51f53f632c2f6e9fe9b85da5e4c4256d57e97dd/registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv), usando igualdad exacta de `id_proveedor` o DOI normalizado de la columna `doi`. Interpreté el CSV respetando comillas y saltos de línea internos: 2.241 filas de datos, todas con los 16 campos esperados. No usé similitud de título o autor para declarar identidad. Resultaron **dos obras con tres apariciones**:

| Obra | Procedencias de búsqueda | Cómo se registra |
|---|---|---|
| Boella y van der Torre 2006, `W1577370705`, `10.1007/11961536_6` | Crossref-07, p1 ordinal 15 [línea 736](https://github.com/xiidigital/PartyRole-Spec/blob/b51f53f632c2f6e9fe9b85da5e4c4256d57e97dd/registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv#L736); Crossref de la cadena histórica, p1 ordinal 40 [línea 1985](https://github.com/xiidigital/PartyRole-Spec/blob/b51f53f632c2f6e9fe9b85da5e4c4256d57e97dd/registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv#L1985). Como citante de SRC-0001 aparece también en [R2 p1 posición 87](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L87). | Una sola propuesta de selección con tres procedencias. No confundir con el artículo de 2007, que ya tiene I histórica. |
| Loebe 2007, `W2121939662`, `10.3233/apo-2007-031` | OpenAlex de la cadena histórica, p1 ordinal 10 [línea 2055](https://github.com/xiidigital/PartyRole-Spec/blob/b51f53f632c2f6e9fe9b85da5e4c4256d57e97dd/registro-investigacion/replicacion/fase-1-roles/e05-relaciones-pendientes-20261219/cruce-filas-validas-22.csv#L2055). | Vincular a la I histórica; no crear otra inclusión por hallazgo en la matriz de cobertura. |

Las restantes 15 obras no dieron coincidencia exacta en esas dos columnas. En particular, el trabajo SoLEE de Toyoshima (`W3003391406`) no sustituye a ICBO (`W3204449497`). Esta comprobación no cambia las etiquetas originales, no genera candidatos ni vuelve entrantes las referencias de bibliografía. Tampoco acredita una ronda E-05.

**Dependencia rescatable para la selección:** el PDF y la ficha de Hulstijn (`SRC-0182`, DOI `10.1007/978-981-96-5290-7_8`) ya están preservados en [el commit de origen](https://github.com/xiidigital/PartyRole-Spec/commit/9dc03c45dc6403172177b4c3faa70227e8faec3e), no en el main `8c9785b` contrastado. Los tres PR individuales [#210](https://github.com/xiidigital/PartyRole-Spec/pull/210), [#211](https://github.com/xiidigital/PartyRole-Spec/pull/211) y [#216](https://github.com/xiidigital/PartyRole-Spec/pull/216) aportan una ficha cada uno. Para no arrastrar todo el bloque de #200, aislar la ficha, el PDF publicado CC BY y las entradas de registro de **ese** SRC, contrastar colisiones de ID/DOI antes de integrar y hacer una sola actualización de navegación para las fichas que queden en main. No tomar el README ajeno a SRC-0182 de aquel commit como dependencia. Esto no resuelve la conservación de #212 ni se apoya en ella.

## Control de duplicados entre tandas R1–R4 · 20-12-2026, CDMX

Recalculé por ID exacto la pertenencia a rondas anteriores, sin repetir consultas ni modificar capturas. Entradas: [167 pares R1](https://github.com/xiidigital/PartyRole-Spec/blob/a92646814cec5771f54a914a29419a5ce852bff9/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv), [467 pares R2](https://github.com/xiidigital/PartyRole-Spec/blob/a92646814cec5771f54a914a29419a5ce852bff9/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl), [2 pares R3](https://github.com/xiidigital/PartyRole-Spec/blob/a92646814cec5771f54a914a29419a5ce852bff9/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r3-20261220/cribado-r3.csv), las siete semillas históricas (`W2121939662, W2099405401, W2760571717, W2804814898, W2038429440, W7250647378, W3135634956`) y [154 pares R4](https://github.com/xiidigital/PartyRole-Spec/blob/a92646814cec5771f54a914a29419a5ce852bff9/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/cribado-r4.csv).

Primero parseé los CSV según delimitador y comillas y el JSONL por registro. Formé un conjunto con `citing_openalex_id` de R1 y R3, `citing_work.openalex_id` de R2 y los siete IDs de semilla. Lo usé contra `citing_openalex_id` de R4; para contar obras por estado tomé IDs distintos, no apariciones. La unidad de procedencia sigue siendo `(seed_id, page, ordinal, citing_openalex_id)`.

- R4 conserva **154 apariciones / 153 IDs distintos**. Las **20** marcas históricas D sí apuntan a IDs previos, pero aparecen **24 coincidencias adicionales que habían quedado P**, para un total de **44** apariciones con ID previo en el conjunto cotejado.
- Los **109** IDs distintos sin coincidencia previa se dividen en **86** IDs P (**87** apariciones) y **23** E1 titulares. No son 109 obras nuevas verificadas por DOI, 86 inclusiones ni un motivo para abrir nuevas consultas.
- El control negativo cambió una D realmente previa por una P sin ID previo sin cambiar el total de marcas. El conteo simple no detecta ese intercambio y el cruce por pertenencia sí lo rechaza.
- Los 24 casos no desaparecen del expediente: su arista desde la semilla R4 se conserva y la eventual decisión pendiente se retoma en el registro existente. No se reemplazan retrospectivamente la P ni el motivo histórico. Las etiquetas de pertenencia y de pertinencia no son la misma decisión.

| Ordinal R4, página 1 de `W2133727307` | ID de obra | Localizador previo, R2 `SRC-0001` |
|---:|---|---|
| 1 | `W1495712467` | p1:50 |
| 12 | `W2059501804` | p2:12 |
| 13 | `W1555191384` | p2:22 |
| 14 | `W2076402187` | p2:27 |
| 15 | `W2790823473` | p2:42 |
| 16 | `W2272042402` | p2:49 |
| 19 | `W4250862576` | p2:69 |
| 21 | `W86882898` | p3:1 |
| 23 | `W2100180274` | p3:9 |
| 30 | `W2167427590` | p3:62 |
| 31 | `W1529717444` | p3:70 |
| 33 | `W1702147533` | p3:72 |
| 34 | `W2162152221` | p3:77 |
| 35 | `W2103912058` | p3:92 |
| 36 | `W2399729479` | p3:96 |
| 37 | `W1982283142` | p4:11 |
| 38 | `W1769989737` | p4:16 |
| 39 | `W2189000686` | p4:18 |
| 41 | `W2057509737` | p4:48 |
| 44 | `W2259473106` | p4:62 |
| 45 | `W10714571` | p4:85 |
| 47 | `W1584612305` | p4:90 |
| 48 | `W15871500` | p4:91 |
| 53 | `W2740307432` | p5:14 |

La verificación de pertenencia no requiere reconsultar ni volver a cribar estos 24 como obras distintas. Tampoco adjudica su elegibilidad: R4 sigue siendo un lote de candidatas y el cruce **no** cierra una ronda de E-05.

## Control de integración por cabezas exactas · 20-12-2026, CDMX

Seguí [main `8c9785b`](https://github.com/xiidigital/PartyRole-Spec/commit/8c9785b2907fdf7841b778afcf1a26d377f60db0) al verificar las dos ramas. No cambié sus estados y no confundí la posibilidad técnica de fusionar con aprobación metodológica.

| Bloque | Comparación con main y estado de revisión | Qué sigue |
|---|---|---|
| Cobertura #240, [`d8892f3`](https://github.com/xiidigital/PartyRole-Spec/commit/d8892f3202bddd4b4f7a54ad37e315a8a89e68be) | 14 commits por delante, 0 por detrás, 83 rutas. Integra cambios de seguimiento en STATUS, índice y bitácora; conserva paquetes, verificador y salidas. GitHub lo reportó fusionable y en borrador, sin revisiones, hilos ni ejecuciones de Actions en ese head; eso no invalida ni reemplaza las pruebas offline guardadas. | Verificar y adoptar un tratamiento explícito de Crossref-03 p2 antes de presentar las 22 paradas como adjudicadas. La cobertura documental se puede distinguir de esa decisión. |
| Selección y citas #222, [`02c7833` previo a esta adenda](https://github.com/xiidigital/PartyRole-Spec/commit/02c7833b2f92a9005e29e4614bc8be20d3c9d49a) | 22 commits por delante, 44 por detrás, una sola ruta aditiva que no se cruza con las 83 de #240. GitHub lo reportó fusionable y en borrador, sin revisiones, hilos ni ejecuciones de Actions en ese head. | Integrar evidencia versionada antes de aplicar las decisiones al instrumento. Ninguna propuesta se vuelve selección final al publicar el mapa, ni se debe sustituir `piloto.csv` con este archivo. |

**Texto para la conciliación de #240:** «Las 22 combinaciones están documentadas. Las 26 páginas y 2.241 apariciones corresponden al corte operativo histórico. Crossref-03 p2 conserva 7/100 P en la traza original; la segunda lectura dio 11/100 y no sustituye el dictamen sin adjudicación. Con 11/100 y solo como análisis condicional, las páginas ya archivadas llevarían al tope de 500, no a un agotamiento del proveedor. No se añaden esas páginas al corte histórico.» Haría explícita esa reserva en el cierre de [STATUS y el índice de #240](https://github.com/xiidigital/PartyRole-Spec/compare/8c9785b2907fdf7841b778afcf1a26d377f60db0...d8892f3202bddd4b4f7a54ad37e315a8a89e68be), que hoy usan «cierre» o «parada E-05» para describir el bloque. Así pueden revisarse los resultados sin repetir búsquedas y sin dar por aprobada una de las dos lecturas.

**La dependencia de citas permanece:** primero fijar la cohorte elegible en el instrumento; después comprobar para cada alta su bibliografía y el recibo entrante al corte E-05. Los recibos ya guardados cubren las siete inclusiones históricas; las 14 propuestas del corte acotado no tienen recibo propio, aunque algunas figuren como citantes. No se deriva de ello que falten 14 consultas definitivas: el conjunto de altas depende de la selección y una ronda completa requiere su propio registro de elegibilidad y novedades.

## Adenda · conciliación del instrumento de selección: cinco filas de #217 (20-12-2026, CDMX)

Corte reproducible: [instrumento `piloto.csv` en main](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/piloto.csv), blob `02e7ce2c8656abcb547229e0f92316c120ddc128`; [matriz de calidad #217 en main](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md), blob `b50e3f03491859c9ff50008566a7eb6afda21218`. Usé los identificadores y los enlaces de origen de esa matriz para no reconstruir el cribado a partir del título de un PR. Las cinco filas constan como P en R2, etapa 1. Ninguno de esos cinco IDs aparece como fila del instrumento fijado; eso distingue un alta futura de una corrección del piloto, pero por sí solo no equivale a deduplicar por DOI. Esta adenda prepara el motivo de etapa 2; **no añade filas ni cambia el estado de ninguna obra**.

| ID R2 y DOI | Valor candidato de etapa 2 | Motivo de etapa 2 que se podría registrar | Condición que conserva el dictamen como propuesta |
|---|---|---|---|
| `W7138911676` · ordinal 374 · `10.1007/978-981-96-5290-7_8` | I | Incluido para comparación conceptual: distingue cualificación, entrada, permanencia y salida de rol (§§8.1, 8.3–8.4, 8.6; defs. 8.1–8.2). Ni la cualificación ni el cese prueban el ejercicio del rol. | Mantener el DOI de este capítulo, el respaldo SRC-0182 y el localizador versionado de #210. |
| `W4404868183` · ordinal 392 · `10.1007/978-3-031-77908-4_17` | I | Incluido para contraste conceptual: nombramiento, acto de asignar una clase y acto de impartirla son distintos (§3.3, fig. 3; §4, fig. 5). Un horario no acredita impartición. | Mantener la versión publicada consultada y el localizador de #211. No confundir con Weigand de ordinal 394 y DOI distinto. |
| `W7134900205` · ordinal 372 · `10.17619/UNIPB/1-2520` | I | Incluido como modelo organizacional: actor, rol y tarea se distinguen en §4.2.2, pp. 92–94; §5.2.1, p. 134, permite contrastar responsabilidad con ejecución personal. No usar la cardinalidad controvertida como regla universal. | Mantener DOI y localizador de #216. No incorporar como duplicado ni como resolución de #214, que trata otra publicación. |
| `W7241990778` · ordinal 383 · `10.3390/software5040055` | I propuesta, retener | C2/C3/C7 distinguen reglas de rol y referencias de software (§5.3). Pertinente para comportamiento de software, no para una asignación organizacional o autoridad jurídica. | La lectura vigente y la histórica no son byte a byte equivalentes demostradas. Conservar abierta la observación de #212; no promocionar la fila con el texto histórico como respaldo reproducible. |
| `W4213032647` · ordinal 278 · `10.1002/9781119693123.ch4` | A propuesta, no E1/E2 | La copia atribuida a Zhu distingue roles potenciales y actuales (§§4.3.1–4.3.2), pero no se ha comprobado su correspondencia de edición con el capítulo del DOI. | `pendiente`: cotejar edición y, si se usa para una afirmación, representación de la ecuación 4.36. No adjudicar la cardinalidad mientras subsista la discrepancia. |

**Balance del bloque:** 5 entradas nuevas por ID frente al instrumento fijado; 3 con motivo de inclusión listo para conciliación, 1 técnicamente pertinente con conservación pendiente y 1 pendiente de edición. Se conservan sin modificación las 13 filas previas (7 I, 4 A, 1 E1 y 1 D). Las cuatro A históricas no se resuelven con los textos de #217. La única D sigue apuntando directamente a SRC-0002. Antes de una eventual integración, conciliar DOI normalizados y alias contra el inventario vigente, conservar en `motivo` el cribado de etapa 1 y registrar fecha y responsable reales de la decisión, separados de la revisión de esta propuesta. No convertir los tres motivos listos en semillas E-05 antes de su incorporación al instrumento.

### Segunda tanda: conciliación de las 11 fichas de #235

Comparé las 11 filas de [#235 fijado](https://github.com/xiidigital/PartyRole-Spec/blob/c17a34dc84be5ee603740a1f5ba45c9e85263902/registro-investigacion/replicacion/fase-1-roles/evaluacion-calidad-e05-r1-b1-229-230-234-20261219.md) con los IDs del [instrumento histórico](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/piloto.csv) y los DOI publicados en [las fichas de semillas](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/02-bibliografia/semillas.md) y [los pases del piloto](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/02-bibliografia/pases-piloto.md). Hice el cruce por ID exacto y DOI sin prefijo, en minúsculas. Resultado: 11 IDs únicos, 10 DOI distintos declarados en #235 y una ficha sin DOI. Hay **una sola coincidencia** con el piloto tanto por ID como por DOI: Loebe. Las otras 10 no generan altas todavía. El cruce cubre los DOI documentados en esas fichas, no supuestos DOI de filas que no los consignan ni todo el registro bibliográfico.

| ID | DOI normalizado o identificador alternativo | Tratamiento antes de llevar al instrumento |
|---|---|---|
| `W2121939662` | `10.3233/apo-2007-031` | Conservar la I histórica de Loebe; enlazar nueva procedencia, no abrir otra fila de obra. |
| `W1577370705` | `10.1007/11961536_6` | Reusar el cotejo de #134. Distinto de Boella y van der Torre 2007 `10.1007/s10506-007-9030-8`; ni duplicado del piloto ni lectura independiente nueva. |
| `W2213201536` | `10.1007/978-3-642-33876-2_21` | Citar la copia atribuida y sus secciones, no adjudicar versión Springer cotejada. |
| `W2019546779` | `10.1109/edocw.2010.23` | Mantener copia atribuida y DOI bibliográfico por separado; no trasladar al modelo temporalidad que no contempla. |
| `W4206325157` | `10.3233/faia210371` | Un trabajo FOIS con varias procedencias; no confundir con su propio trabajo ICBO ni con la semilla de 2021. Separar licencia editorial y conservación de la copia efectivamente leída. |
| `W2130485792` | `10.1007/978-3-540-25975-6_10` | Mantener como formulación de 2004 y localizar la copia leída, sin afirmar igualdad binaria con el capítulo editorial. |
| `W3161906559` | `10.1016/j.datak.2021.101891` | Distinto del trabajo de 2004. Versión publicada identificada; la vía Taverne no cambia las condiciones de conservación. |
| `W2171475148` | `10.1007/11926078_58` | Contraste técnico de rol de tarea y recomendación; no registrar eficacia o ejecución como hallazgo comprobado. |
| `W2998269553` | `10.48550/arxiv.1912.11599` | Fijar `arXiv:1912.11599v1` y conservar la lectura corregida de los axiomas 21 y 23; una asociación existencial no es un acto observado. |
| `W2133727307` | `10.5381/jot.2007.6.2.a1` | Citar HTML editorial §§2–4; distinguir facultad en software de representación legal. |
| `W3204449497` | CEUR-WS 2931, ICBO 2019, pp. D.1–D.9 | Cotejo por título/autor/evento y páginas; no inventar DOI. No unirlo al trabajo de FOIS ni al de facetas (SRC-0003). |

Estos registros preservan las procedencias del cribado y **se suman al trabajo ya trazado, no al total de propuestas**: los diez ya estaban entre las catorce del corte original de #222. No promoví P a I, no modifiqué las trece filas históricas y no consulté índices. Queda verificar en main las fichas que respaldan cada motivo antes de incorporar la selección y separar las condiciones de lectura de las condiciones de republicación.

### Lectura de sensibilidad sin SocialRbSC (#212)

El HTML editorial vigente permite leer las reglas, pero la descarga directa del HTML canónico desde el entorno de nube devolvió **HTTP 403 el 20-12-2026 (CDMX)**. No se obtuvo archivo ni huella. No se hicieron reintentos del XML/PDF ni se incorporó una captura distinta como si fuera la del 18 de diciembre. La observación de conservación sigue abierta; no equivale a una exclusión temática.

Separé el resultado que depende de #212 del que puede sostenerse sin ese texto:

| Afirmación para el modelo de parties y roles | Lectura sin #212 |
|---|---|
| El vínculo entre jugador y rol, la operación habilitada y la operación efectivamente invocada deben representarse por separado. | **Se conserva como distinción de diseño**, no como resultado empírico. En [Baldoni et al., *Interaction between Objects in powerJava*, §§2–4 y 6](https://www.jot.fm/issues/issue_2007_02/article1/index.html), la instancia de rol depende del jugador y de la institución, y los métodos habilitan operaciones: ni la instancia ni el método demuestran por sí solos una llamada. Este texto sigue siendo un candidato de #235; no se contabiliza como nueva inclusión. |
| Una condición de simultaneidad de roles, una comprobación de acceso y una transición de estado ya se verificaron para la misma implementación. | **No se generaliza ni se afirma como prueba replicada.** C2/C3/C7 son reglas del lenguaje de SocialRbSC y P1–P3 son verificaciones descritas por el artículo. Una condición estática del modelo no acredita una transición real en el sistema. |
| La invocación del software acredita representación o ejercicio real de una facultad fuera del sistema. | **No se sostiene en ninguna lectura.** Una llamada o transición interna no es evidencia de una actuación externa autorizada. |

Por tanto, la distinción central no queda supeditada al archivo de #212. Lo que se retiene son las afirmaciones concretas de esa implementación y su replicación, no el análisis de las demás obras. No cambia la selección ni satisface por sí mismo ningún criterio de cierre de E-05.

### Tres relaciones documentales desde dos candidatos de #217

Contrasté los textos de Weigand et al. y de Grote con los [pares R2 preservados en main](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl). El sentido de cada relación de la tabla es **obra que cita → obra citada**; el archivo R2 registra la misma relación a partir de la semilla, en el sentido inverso de descubrimiento.

| Relación documental | Localizador y uso | Cotejo R2 |
|---|---|---|
| Weigand et al. `W4404868183` → Masolo et al. `W7250647378` (SRC-0002) | [§3.1, p. impresa 285](https://ris.utwente.nl/ws/files/479471611/978-3-031-77908-4_17.pdf#page=7), referencia [15]. La cita se agrupa con [6] y [21] al presentar tratamientos previos de roles respecto de los cuales se distingue la posición organizacional. No atribuyo la definición propuesta de posición a Masolo por esa cita agrupada. | El recibo de SRC-0002 conserva 0/0. Es otra relación documental no devuelta por el índice, pero el citante aún es candidato y se lleva aparte de las cuatro relaciones históricas. |
| Weigand et al. `W4404868183` → Toyoshima `W3135634956` (SRC-0003) | Mismo pasaje, referencia [21], bibliografía del capítulo. Se trata del artículo de las tres facetas de 2021, no de los trabajos de FOIS o ICBO. | Confirmada: SRC-0003, página 1, posición 4. |
| Grote `W7134900205` → Steimann `W2038429440` (SRC-0001) | [§3.2.2.3, p. impresa 68](https://digital.ub.uni-paderborn.de/hs/content/titleinfo/8239121/full.pdf#page=88), sigla bibliográfica `Ste00` en dos pasajes sobre OOram y sobre la separación entre tipo, clase y rol. Dos menciones del mismo texto son **un** par. No se atribuye la distinción exclusivamente a Steimann: Grote lo cita junto con otros autores. | Confirmada: SRC-0001, página 5, posición 40. |

Resultado: **3 pares de documento; 2 ya registrados por R2 y 1 adicional solo por lectura directa**. Los tres destinos estaban incluidos previamente, los dos orígenes siguen siendo candidatos, no se agrega una obra ni se alteran los 634 pares de los índices. Este cotejo cubre solo estas referencias; no agota la bibliografía de ambos candidatos ni acredita una ronda completa E-05.

## Adenda · una referencia directa que el índice no devolvió (20-12-2026, CDMX)

La obra ya incluida de **Calafiore et al. 2017** (`W2760571717`, DOI 10.4230/LIPIcs.COSIT.2017.6) cita efectivamente a **Masolo et al. 2004**, [SRC-0002](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/02-bibliografia/semillas.md#src-0002, `W7250647378`). Verifiqué la [bibliografía editorial de Dagstuhl](https://drops.dagstuhl.de/entities/document/10.4230/LIPIcs.COSIT.2017.6), entrada **[13]**, y el [PDF oficial, pp. impresas 6:5 y 6:7](https://drops.dagstuhl.de/storage/00lipics/lipics-vol086-cosit2017/LIPIcs.COSIT.2017.6/LIPIcs.COSIT.2017.6.pdf#page=5): en la primera localización se usa para distinguir categorías rígidas de roles antirrígidos y fundados; en la segunda aparece junto a [12] al explicar primitivas utilizadas en la formalización. La referencia [13] está en p. impresa 6:12. Esto documenta una relación de uso conceptual, no identidad total de los modelos.

- **Referencia saliente, sentido documental:** `W2760571717 → W7250647378`.
- **Si se orienta como el cruce entrante, semilla → citante:** `W7250647378 → W2760571717`. Esta arista **no** viene del índice: el [recibo guardado de R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json) para SRC-0002 registra 0 resultados devueltos, que no se corrige retrospectivamente.

Es una limitación observada de cobertura del recibo, no prueba de por qué faltó la arista ni una obra nueva: **ambas ya estaban incluidas**. No aumenté los 634 pares del índice, no repetí su consulta y no usé esta observación para declarar una ronda sin nuevas elegibles. Esta revisión se limita a una salida de un texto incluido de R1 y no altera el corte #207 de referencias salientes de las tres semillas.



### Tres referencias documentales adicionales hacia SRC-0002

| Obra que cita | Evidencia directa | Alcance comprobado |
|---|---|---|
| Loebe 2007 · W2121939662 | [Copia universitaria, p. impresa 136](https://www.informatik.uni-leipzig.de/~loebe/papers/loebe-f-2007-127-a.pdf#page=10), y [§3.6, p. 146](https://www.informatik.uni-leipzig.de/~loebe/papers/loebe-f-2007-127-a.pdf#page=20). | Cita las descripciones de Masolo y distingue que un rol desempeñe otro de que se exija a la misma entidad ocupar ambos. Atribuye a Masolo la segunda interpretación, no la primera. |
| Boella y van der Torre 2007 · W2099405401 | [Manuscrito de autor de 2005, §3, p. 5](https://citeseerx.ist.psu.edu/document?doi=25753c915a7209a7b3b0468fe7a67f1ad0bbf9ef&repid=rep1&type=pdf#page=5), correspondiente a la obra [DOI 10.1007/s10506-007-9030-8](https://doi.org/10.1007/s10506-007-9030-8). | Reconoce en Masolo la dependencia definicional y después propone una condición más fuerte: la institución define el rol. No atribuyo ese refuerzo a Masolo ni confundo la paginación del manuscrito con la edición final. |
| Toyoshima · W3135634956 | [Bibliografía editorial, DOI 10.3233/AO-210244](https://journals.sagepub.com/doi/10.3233/AO-210244), entrada Masolo et al. 2004, actas KR pp. 267–277. | Identidad de la referencia confirmada; función de la cita en el cuerpo aún no cotejada. No la cuento como influencia o adopción del mecanismo. |

Cada fila expresa `obra citante → W7250647378`, no el sentido convencional invertido de los pares entrantes. Contrasté los 467 pares R2 por ID exacto: Loebe, Boella y Toyoshima aparecen como citantes **de SRC-0001 (Steimann, W2038429440)**, respectivamente en página 1 posición 29, página 1 posición 39 y página 3 posición 20. Ninguno aparece para Masolo, cuyo [recibo](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json) registra HTTP 200, 0 declaradas y 0 devueltas. Con Calafiore son **cuatro referencias documentales entre obras ya incluidas**, tres con pasaje en el cuerpo cotejado y una confirmada solo en bibliografía. No agrego obras, no modifico los 634 pares y no atribuyo la discrepancia a una causa no verificada. Este control no pertenece al denominador histórico de #207.



### Control negativo de trazabilidad: Asuquo y Usip (2018)

Revisé las **27 entradas** de la [bibliografía de la revista](https://www.astesj.com/v03/i02/p35/) y el [PDF oficial, p. 328](https://www.astesj.com/publications/ASTESJ_030235.pdf#page=10) de `W2804814898` / DOI 10.25046/aj030235: ninguna coincide con Masolo 2004 ni con las otras dos semillas históricas (Steimann 2000 y Toyoshima DOI 10.3233/AO-210244). Es una observación acotada a la bibliografía publicada, no evidencia de que no exista influencia indirecta o una exclusión de las 27 referencias por tema. Por tanto no se genera otra arista hacia SRC-0002 para esta obra.

**Identidad y decisión:** la revista y el PDF identifican a la coautora como **Patience Usoro Usip**; en [`pases-piloto.md` de main](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/02-bibliografia/pases-piloto.md#asuquo-y-usip-2018--w2804814898--incluido-como-caso-límite) figura otra expansión del nombre. DOI, título, sede y páginas coinciden, por lo que la diferencia nominal no crea una obra adicional. Para cita bibliográfica futura usar el nombre de la revista, conservando visible la discrepancia histórica. La sección 3.1 y las figuras del modelo sirven como contraste de roles/manejo de contexto en servicios móviles; no acreditan facultad jurídica, identidad persistente ni un desempeño organizacional observado. Se mantiene su inclusión histórica **como caso límite**, no como fuente definicional ni evidencia de una arista hacia Masolo. No abrí otra búsqueda ni modifiqué el catálogo maestro.


## Adenda · selección registrada y semillas con recibos (20-12-2026, CDMX)

Contrasté el [instrumento de selección en main](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/piloto.csv) con los [recibos R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/consultas-cites-ronda1.json) y el [manifiesto R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json). Son **13 filas históricas: 7 I, 4 A, 1 E1 de etapa 1 y 1 D vinculada a una semilla**. Es el recuento de ese instrumento, no del corpus recuperado. Al seleccionar `etapa2=I`, las siete filas corresponden una a una a las siete semillas históricas ya consultadas:

| ID del instrumento | ID OpenAlex pedido | Lote | Recibidos / declarados |
|---|---|---|---:|
| SRC-0001 | W2038429440 | R2 | 459 / 459 |
| SRC-0002 | W7250647378 | R2 | 0 / 0 |
| SRC-0003 | W3135634956 | R2 | 8 / 8 |
| W2121939662 | W2121939662 | R1 | 87 / 87 |
| W2099405401 | W2099405401 | R1 | 68 / 68 |
| W2760571717 | W2760571717 | R1 | 11 / 11 |
| W2804814898 | W2804814898 | R1 | 1 / 1 |

La fila D `W7250647378` apunta a `SRC-0002`; al expandir los ID locales, **no se agrega una octava semilla**. El 0/0 de dicha semilla es resultado con recibo, no falta de consulta. Las A históricas son W2013175759, W4405285128, W2198544034 y W4381888725: conservar el impedimento de cada una, sin convertirlo en exclusión ni promoverla a semilla por este cruce.

Los dictámenes nuevos de [#235](https://github.com/xiidigital/PartyRole-Spec/pull/235), [#218](https://github.com/xiidigital/PartyRole-Spec/pull/218) y este mapa no son filas I del instrumento. El siguiente grupo de semillas se obtiene al cruzar por ID y procedencia **solo las incorporaciones con decisión documentada** contra estos siete recibos. No repetir los siete ni declarar una ronda sin nuevas elegibles a partir de los 634 pares ya guardados. No se modifica el instrumento en esta adenda.


## Adenda · prioridad adicional de R2 y efecto sobre el cierre (20-12-2026, CDMX)

La [decisión textual de #218](https://github.com/xiidigital/PartyRole-Spec/pull/218#issuecomment-7884139312) recomienda incorporar a **Caetano y Tribolet, W123169093, ordinal R2 324, DOI 10.1007/978-3-642-27260-8_13** como contraste: la entrada al rol al comenzar el comportamiento no equivale a una asignación administrativa anterior; el modelo no acredita ni autoridad jurídica ni un acto real. La copia IFIP cotejada corresponde a la obra, no necesariamente a los mismos bytes que la edición Springer.

Comprobación de citas guardadas: filtré los [167 pares R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv) en `citing_openalex_id` y los [467 pares R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl) en `citing_work.openalex_id` por el ID exacto y corroboré el DOI. Resultado: **0 pares en R1; 1 en R2**: `W2038429440 → W123169093`, `SRC-0001`, página 4, posición 86. Los [recibos R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/consultas-cites-ronda1.json) y el [manifiesto R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json) no lo registran como semilla solicitada. Aparece como citante de otra obra; esto no permite afirmar que no recibió citas. No modifica el corte anterior de 16 IDs: son **14 recomendaciones de aquel corte más una de esta adenda**, no 15 inclusiones aceptadas ni una nueva ronda.

Por separado, la [relectura de los 100 títulos de Crossref-03 p. 2](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7884642484) da **11 P** frente a los **7 P históricos**, con razones por fila y prueba offline en [#240, commit 50e8fd3](https://github.com/xiidigital/PartyRole-Spec/commit/50e8fd3487ee2caf4d199351ca1fd676119d9d70). La discrepancia requiere adjudicación antes de corregir la parada: 11/100 no cumple el umbral inferior al 10 %. No convierte títulos en seleccionados y no se consultó otra página.

Conservo el orden de trabajo: verificar/integrar los dictámenes elegibles antes de congelar la lista de semillas, reutilizar recibos completos y distinguir las semillas con ejecución sin resultados de las que aún no tienen recibo. La fase 1 permanece abierta. No cambio el protocolo ni el inventario histórico.


## Ruta vigente · 19-12-2026, 22:32 CDMX

El plan anterior se conserva abajo como corte histórico. Esta es la secuencia operativa; no abre nuevas búsquedas ni cambia el protocolo.

| Entregable | Estado verificable | Qué falta |
|---|---|---|
| Recuperación de las 11 cadenas | **6/22 integradas**; las otras **16/22 documentadas** en el [borrador #240, `b6c6bff`](https://github.com/xiidigital/PartyRole-Spec/commit/b6c6bff3ac4ad7b26257c2ecfa57f822ccd1d218). Se comprobó la reconstrucción doble de 2.241 filas y 1.915 claves de cotejo, no obras únicas. La segunda lectura cubre 1.131 apariciones y dos celdas sin casos aplicables. | Mantener la distinción entre evidencia del borrador e integración. Resolver el [desacuerdo de Crossref-03 p2](https://github.com/xiidigital/PartyRole-Spec/pull/240#issuecomment-7879964662): 7 P/100 históricas y 17 P/100 si se aceptaran diez propuestas; los cotejos documentales no se suman a un recuento titular. No pedir página 3 por esa sensibilidad. |
| Selección de la primera tanda | [#217 está integrado](https://github.com/xiidigital/PartyRole-Spec/pull/217). Quedaron registradas [dos decisiones por texto](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880522957) y [dos adicionales y un pendiente de edición](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880634946): **4 P de texto para contraste, 1 A por versión, 0 inclusiones definitivas**. | Incorporar la distinción entre vínculo, permiso e invocación de SocialRbSC y la distinción entre responsabilidad y ejecución de Grote a la extracción. Mantener explícitos los límites: no recuperé el HTML histórico original ni resolví la cardinalidad de la tesis. E-CARGO sigue A, no E1 ni E2. |
| Referencias y citas | [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184) y [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215) están integrados; hay 634 pares dirigidos, 587 IDs de OpenAlex y 425 DOI distintos no vacíos. Son tandas de semillas diferentes, no rondas sucesivas de la misma cohorte elegible. | Después de la selección, cruzar la lista elegible con los pares ya guardados. Separar sin archivo, fallo, cero citas y cero elegibles nuevos. No contar el inventario saliente de [#3/#207](https://github.com/xiidigital/PartyRole-Spec/pull/207) como cobertura entrante. Sin una ronda completa y trazable con cero elegibles nuevos no hay cierre de fase. |

Para la generalización, las decisiones de texto se sostienen en dos contrastes: **cualificación ≠ entrada/salida del rol** (Hulstijn, §§8.1, 8.3–8.4 y 8.6) y **nombramiento ≠ asignación de una tarea ≠ su ejecución** (Weigand et al., §§3.3–4, figs. 3 y 5). Son mecanismos para comparar, no prueba de autoridad legal ni de hechos ejecutados.

```mermaid
flowchart LR
  A["6 integradas + 16 documentadas en #240"] --> B["Adjudicar parada sin alterar historial"]
  C["#217: cuatro P de texto y una A"] --> D["Registrar selección por obra y pasaje"]
  D --> E["Cruzar con citas ya guardadas"]
  B --> F["Verificar requisitos de cierre E-05"]
  E --> F
```

### Contraste de cuatro mecanismos: qué hecho acredita cada evidencia

Estas son decisiones de **extracción para RQ-03/RQ-04**, no de inclusión definitiva. Uso las [fichas de texto de la primera tanda](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880522957) y su [cotejo complementario](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880634946). Las cuatro fuentes se retienen para este contraste porque no responden a la misma pregunta de evidencia.

| Fuente y decisión de extracción | Objeto y alcance que retengo | Contraejemplo a una equivalencia indebida |
|---|---|---|
| Hulstijn · `W7138911676` · §§8.1, 8.3–8.4, 8.6, defs. 8.1–8.2 | Condición de cualificación y entrada/salida de un vínculo de rol; relación conceptual y temporal. | Una parte puede reunir las condiciones sin haber adoptado el rol. Una salida documentada acota el vínculo; no prueba que se ejerció antes. |
| Weigand, Johannesson y Guizzardi · `W4404868183` · §3.3 fig. 3 y §4 fig. 5, pp. 288–292 | Nombramiento de la profesora, asignación de una clase e impartición como hechos distintos en el modelo. | Aunque el horario vincule a una profesora con una clase, el registro de programación no acredita que la clase se impartió. |
| Oruç y Aßmann · `W7241990778` · [§5.7, P1–P3](https://www.mdpi.com/2674-113X/5/4/55#sec5dot7-software-05-00055) | Vínculo registrado y evento de alta (P1), control de acceso de método (P2), transición tras una llamada exitosa (P3). Evidencia interna de software. | Un evento de alta no es una invocación. Un permiso no acredita una transición; y una transición interna no acredita un acto externo. Lectura del HTML editorial actual, no réplica de bytes ni ejecución del generador. |
| Grote · `W7134900205` · [§5.2.1, p. 134 impresa](https://digital.ub.uni-paderborn.de/hs/download/pdf/8239121#page=154) | Responsabilidad y realización personal distinguidas por participantes del taller; conocimiento técnico, competencia para decidir y facultad para actuar no se usan como sinónimos. | Una matriz que señala a una persona como responsable no identifica por sí sola quién hizo el trabajo ni con qué facultad. No resuelve la cardinalidad de la figura ni equivale a un mandato. |

**Inferencia de diseño, no afirmación de las fuentes.** Si un modelo general de parties y roles quiere responder *quién podía*, *quién quedó vinculado*, *quién tenía facultad* y *quién actuó*, no debe comprimir las cuatro preguntas en una sola etiqueta o un solo estado. Para el contraste conviene registrar por separado identidad de la parte, tipo de rol, contexto y vigencia del vínculo, facultad con su ámbito, y evidencia del acto. Una misma fuente puede respaldar más de un hecho solo si documenta cada uno. «No consta el acto» no significa «el acto no ocurrió». Tampoco impongo una cardinalidad general ni equiparo permiso técnico con representación jurídica.

```mermaid
flowchart LR
  Q["Cualificación documentada"] -. "no acredita por sí sola" .-> V["Vínculo contextual y vigente"]
  V -. "no acredita por sí solo" .-> F["Facultad con alcance identificado"]
  F -. "no acredita por sí sola" .-> E["Acto observado o registrado"]
```

**Tres controles de lectura.** Con un alta de software sin evento de invocación, se admite *vínculo* y se deja *invocación no acreditada*; con horario sin constancia de impartición, se admite *asignación* y se deja *ejercicio no acreditado*; con perfil de responsabilidad sin identificador del ejecutor ni instrumento habilitante, se admite *responsabilidad prescrita* y se dejan *acto y mandato no acreditados*. Son contraejemplos documentales reproducibles leyendo los pasajes, no ensayos de código ni observaciones nuevas.

### Síntesis transversal de 14 textos · 20-12-2026, CDMX

Consolido los [cuatro dictámenes de la primera tanda](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880634946), [cinco dictámenes de pasajes fijados](https://github.com/xiidigital/PartyRole-Spec/pull/235#issuecomment-7881392827) y [cinco de copias identificadas](https://github.com/xiidigital/PartyRole-Spec/pull/235#issuecomment-7881758647). Esta síntesis deduplica **aportes** por mecanismo, no fusiona obras ni suma votos a favor de una definición. Cada ID se asigna a su aporte principal para que ninguna fuente aumente dos veces el conteo. Loebe es antecedente P/I y E-CARGO sigue A por edición; ambos quedan fuera de estos **14**. La columna «transferencia» es inferencia de diseño, no afirmación de las fuentes.

| Mecanismo | Textos y diferencias de alcance | Transferencia al modelo común |
|---|---|---|
| **1. Identidad del portador frente a clasificación del rol** | Guizzardi et al. 2004 `W2130485792`, §3.4 y §4: restricciones GOL/UML sobre role y roleMixin; Guizzardi et al. 2021 `W3161906559`, §§3 y 4: taxonomía OntoUML 2. Son desarrollos del mismo eje, no dos mecanismos independientes ni una equivalencia de todas sus reglas. | La identidad de una party no se obtiene del tipo de rol. Si cambia el rol, no se infiere que cambió la identidad de la parte. |
| **2. Cualificación y dependencia contextual o temporal** | Hulstijn `W7138911676`, §§8.1, 8.3–8.4 y 8.6: condiciones para entrar o salir; Kozaki et al. `W2213201536`, §§2–3.1 y 4.4: jugador potencial y roles derivados del contexto, incluidos eventos. Cualificación y derivación contextual son complementarias, no una designación efectiva. | Separar regla de elegibilidad, vínculo y su intervalo. Que desaparezca una condición no demuestra por sí solo cómo una institución termina un vínculo. |
| **3. Potencial y realización** | Toyoshima et al. `W4206325157`, pp. 64–65 y 74–76: realizables, circunstancias y procesos; Toyoshima `W3204449497`, §§II–IV: distingue especificación, posición, potencial y realización. Los pasajes convergen en no identificar lo realizable con lo realizado, sin igualar sus taxonomías. | No fabricar un evento a partir de una capacidad, expectativa o puesto previsto. |
| **4. Vínculo organizacional y alcance de una facultad** | Boella y van der Torre `W1577370705`, §4 de Springer: la organización define el rol; la formalización de poderes corresponde solo a las notas del taller (§4.4); Meertens et al. `W2019546779`, §§II y III.C: jugador, contexto, servicios, derechos y responsabilidades de negocio, sin restricciones temporales explícitas. | Vincular tipo y contexto, dejando aparte la facultad y su ámbito. Un perfil que describe derechos o responsabilidades no sustituye el instrumento habilitante. |
| **5. Programación, responsabilidad y ejecución efectiva** | Weigand et al. `W4404868183`, §§3.3–4: ejemplo formal que distingue nombramiento, asignación de una clase e impartición. Grote `W7134900205`, §5.2.1: participantes de un taller distinguen responsabilidad y ejecución personal. Un ejemplo y un testimonio no son registros del mismo nivel. | Registrar quién debe hacerlo y quién lo hizo como datos distintos. Si falta evidencia del actor efectivo, conservarlo como desconocido. |
| **6. Estado y control en software** | Oruç y Aßmann `W7241990778`, §5.7: alta, acceso y transición tienen comprobaciones diferentes; Baldoni et al. `W2133727307`, §§2–4: jugador, instancia institucional y métodos habilitados por el rol. Las dos propuestas operacionalizan permisos de programa, no mandatos externos. | Conservar por separado evidencia del vínculo, permiso e invocación o transición. La prueba solo se extiende al sistema e instancia observados. |
| **7. Asociación formal a un evento** | Gu et al. `W2998269553`, arXiv v1, axiomas 21 y 23: condición del modelo que relaciona desempeño, contexto, intervalo y evento; no es un evento observado. | Distinguir «el modelo obliga a representar algún evento» de «esta fuente acredita este acto de esta parte». |
| **8. Interacción registrada frente a servicio ejecutado** | Fukazawa et al. `W2171475148`, §3.4, fig. 6 y tabla 1: roles de software vinculan tareas y servicios, y los clics sirven para ordenar recomendaciones. No acredita que el servicio se ejecutó. | Guardar qué tipo de acción se observó y no convertir la selección de una opción en ejecución, autorización o nueva asignación. |

```mermaid
flowchart TD
  P["Identidad de la party"] --> V["Vínculo: tipo de rol, contexto y vigencia"]
  C["Cualificación o potencial"] -. "no crea vínculo" .-> V
  V -. "no acredita facultad por sí solo" .-> A["Facultad: alcance y fundamento"]
  A -. "no acredita ejercicio" .-> E["Acto: actor, fecha y evidencia"]
  S["Registro de software"] -. "solo acredita su alcance observado" .-> E
```

**Resultado de síntesis.** Retengo como mínimo seis elementos distinguibles: **party**, **tipo de rol**, **cualificación**, **vínculo contextual/temporal**, **facultad** y **acto con procedencia**. Las ocho familias son distinciones de lectura, no ocho clases obligatorias ni ocho hallazgos empíricos. La vigencia, ausencia de datos y procedencia se deben poder declarar sin rellenarlas por inferencia. Esta comparación no determina cardinalidad universal, representación legal ni cuántas obras serán incluidas. Los vínculos entre fuentes se preservan para no contar una extensión de un modelo como corroboración independiente.

### Cruce de citas ya guardadas sobre los 16 IDs · 20-12-2026, CDMX

Amplié el [cruce de las cinco fichas](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7880688295) a la unidad exacta de esta síntesis: catorce P de texto, un A y una semilla P/I histórica. Método reproducible: filtrar los [167 pares R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv) por `citing_openalex_id` y los [467 pares R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl) por `citing_work.openalex_id`; después comprobar cada uno de los 16 IDs como semilla solicitada en los [recibos R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/consultas-cites-ronda1.json) y el [manifiesto R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json). No se deduplica por parecido de nombre, y se mantienen los pares de semillas diferentes. Página y posición se anotan como `p:posición` donde el archivo R2 las conserva.

| Obra | Estado de texto | Cita a estas semillas en R1 | Cita a estas semillas en R2 | Consulta entrante de la propia obra |
|---|---|---|---|---|
| `W2130485792` | P de texto | — | `W2038429440` (1:12) | No consta |
| `W3161906559` | P de texto | — | `W2038429440` (1:17) | No consta |
| `W7138911676` | P de texto | — | `W2038429440` (5:42) | No consta |
| `W2213201536` | P de texto | `W2121939662` | — | No consta |
| `W4206325157` | P de texto | `W2121939662` | `W3135634956` (1:2) | No consta |
| `W3204449497` | P de texto | `W2121939662` | `W2038429440` (4:81) | No consta |
| `W1577370705` | P de texto | — | `W2038429440` (1:87) | No consta |
| `W2019546779` | P de texto | `W2121939662` | — | No consta |
| `W4404868183` | P de texto | — | `W3135634956` (1:4) | No consta |
| `W7134900205` | P de texto | — | `W2038429440` (5:40) | No consta |
| `W7241990778` | P de texto | — | `W2038429440` (5:53) | No consta |
| `W2133727307` | P de texto | `W2099405401` | `W2038429440` (1:48) | No consta |
| `W2998269553` | P de texto | `W2121939662`, `W2099405401` | `W2038429440` (5:18) | No consta |
| `W2171475148` | P de texto | — | `W2038429440` (1:89) | No consta |
| `W4213032647` | A por edición | — | `W2038429440` (4:37) | No consta |
| `W2121939662` | P/I previo | — | `W2038429440` (1:29) | R1, una página |

Los **14 P** aparecen como citantes en al menos un lote y conservan **19 pares** (7 en R1, 12 en R2), pero **0/14** tienen recibo como semilla consultada en estos dos lotes. El único ID de esta tabla con recibo propio es Loebe en R1, una página, lo que no demuestra una ronda completa. No sumo E-CARGO al grupo de textos elegibles. Una obra que cita una semilla histórica no es evidencia de que se recuperaron, a su vez, las obras que la citan. «No consta» tampoco significa cero citas ni una consulta que falló. Por tanto, antes de plantear cualquier ejecución nueva hay que fijar el grupo elegible y localizar otras trazas existentes para esas obras exactas. No se abrieron consultas, no se cambiaron inclusiones y no se declara satisfecha la parada E-05.

### Dictamen de inclusión para el corte acotado · 20-12-2026, CDMX

Formulo la recomendación de inclusión por obra para que la selección no quede como una lista de P. Apliqué los [criterios vigentes de elegibilidad](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/01-protocolo-investigacion/protocolo-investigacion.md#L31-L43) a los pasajes ya citados en la síntesis. **I propuesta** significa que el mecanismo satisface pertinencia y estructura inspeccionable para el uso delimitado. Es un dictamen trazable en este borrador, no una actualización de los CSV históricos, un alta en main ni una lista final del corpus. «Conceptual», «implementación» y «testimonio» indican qué tipo de afirmación puede sostener la obra; no son un filtro nuevo.

| ID | Dictamen | Uso que justifica seleccionar y límite que hay que conservar |
|---|---|---|
| `W2130485792` | I propuesta · conceptual | Restricciones de tipos de rol frente a clases que aportan identidad (§3.4 y §4). Usar como formulación histórica; no trasladar mecánicamente la nomenclatura de 2021. |
| `W3161906559` | I propuesta · conceptual | Restricciones de identidad en role/roleMixin (§§3–4). Complementa la formulación de 2004; no cuenta como corroboración empírica independiente. |
| `W7138911676` | I propuesta · conceptual | Condiciones de entrada, salida y cualificación (§§8.1, 8.3–8.4, 8.6). No atribuir acto ni titularidad jurídica. |
| `W2213201536` | I propuesta · conceptual, copia atribuida | Dependencia contextual y temporal del rol derivado (§§2–3.1, 4.4). Citar la copia leída y su localizador; no igualarla en bytes con la versión de Springer. |
| `W4206325157` | I propuesta · fundacional | Relación entre realizables, circunstancias y procesos (pp. 64–65 y 74–76). No convertir disposición en acto; conservar las dos procedencias de cita de la misma obra. |
| `W3204449497` | I propuesta · fundacional | Especificación, posición, potencial y realización (§§II–IV). Distinta del otro texto de Toyoshima; no inferir DOI ni uso biomédico probado. |
| `W1577370705` | I propuesta · organizacional | Edición Springer, §4, defs. 1–2, C1–C2 y fig. 1: dependencia institucional, clasificación de jugador, afiliación y representación. Las notas del taller agregan poderes; ver la rectificación de edición al final. No duplicar la obra ni confundirla con Boella 2007. |
| `W2019546779` | I propuesta · modelo empresarial, copia identificada | Jugador potencial/actual, relación y contexto (§§II y III.C). No atribuir al modelo un intervalo que declara fuera de alcance ni presentar la copia como final. |
| `W4404868183` | I propuesta · conceptual | Distingue nombramiento, asignación de clase e impartición (§3.3 fig. 3, §4 fig. 5). Es un ejemplo modelado, no un registro de una clase real. |
| `W7134900205` | I propuesta · caso organizacional y testimonio | Responsabilidad, ejecución personal y facultad distinguidas en taller (§5.2.1 p. 134). No decide cardinalidad universal ni atribuye una autorización observada. |
| `W7241990778` | I propuesta · implementación | Alta, control de acceso y transición de estado (§5.7 P1–P3). Conservar el alcance limitado al HTML actual; no se ejecutó el código ni se comprobaron actos externos. |
| `W2133727307` | I propuesta · implementación | Institución de software, requisitos, jugador y métodos (§§2–4). El poder de programa no es representación legal. |
| `W2998269553` | I propuesta · formal, preprint v1 | Vincula jugador, contexto, intervalo y evento (axiomas 21 y 23). Condición existencial del modelo, no acto observado ni verificación de identidad entre sistemas. |
| `W2171475148` | I propuesta · implementación, transferencia acotada | Rol, tareas y servicios (§3.4, fig. 6, tabla 1). Útil como contraste de interacciones registradas; excluir del argumento de eficacia o de servicio realmente ejecutado. |
| `W4213032647` | A · queda pendiente | Falta cotejar la edición exacta de E-CARGO. No uso su ecuación 4.36 ni la convierto en E1/E2. |
| `W2121939662` | P/I histórico · sin nueva alta | Loebe sigue como semilla del piloto. Reusar sus procedencias sin contarlo como incorporación de este corte. |

**Conciliación:** 16 IDs únicos = **14 I propuestas** + **1 A** + **1 P/I histórico**. No hay exclusiones temáticas nuevas en este subconjunto, que ya estaba preseleccionado. Antes de incorporar estas decisiones al registro principal, comprobar sus referencias integradas sin duplicar ninguna ficha. Para la ronda de citas, conservar la cohorte propuesta como lista de comprobación, no como consulta autorizada. Si se integra más evidencia, dejar trazable cualquier cambio de decisión, sin sobreescribir su motivo anterior.

### Qué respaldo está en main y qué falta integrar · 20-12-2026, CDMX

Verifiqué las rutas exactas de las fichas contra [main fijado en `8c9785b`](https://github.com/xiidigital/PartyRole-Spec/commit/8c9785b2907fdf7841b778afcf1a26d377f60db0) y cotejé los destinos de fusión y los hilos de revisión. «No está en la ruta comprobada» no significa que una obra no aparezca mencionada en otro lugar.

| Grupo | Evidencia en main | Referencias aún en otras ramas y acción |
|---|---|---|
| Primera tanda: cuatro I propuestas y E-CARGO A | La [matriz conjunta de #217](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md) sí está publicada en main (blob `b50e3f03491859c9ff50008566a7eb6afda21218`). Resume localizadores y límites para los cinco IDs; no integra las fichas completas ni cambia el estado final. | Las cinco rutas individuales de #210, #211, #212, #213 y #216 no están en ese main. #210 y #211 divergen de main pero GitHub ya los reporta integrables técnicamente al último cotejo. STATUS, bitácora e índice enlazan la matriz #217 que localiza las dos fichas; eso acredita navegación indirecta, no que se hayan resuelto los hilos o integrado las fichas. #211 y #212 tienen observaciones de seguimiento; #212 también sobre conservación de la versión HTML histórica. #213 sigue A: no se usa el texto inacreditado para apoyar una inclusión. |
| Diez I propuestas de la segunda tanda | No encontré en ese main las rutas exactas de las notas detalladas de #229, #230, #234 y de la matriz #235. | #229, #230 y #234 siguen sin fusionarse, con observaciones activas de seguimiento; #229 también de conservación y licencia de la copia exacta. #235 es el borrador que los reúne y no sustituye sus localizadores. No resolver esos puntos copiando PDFs sin permiso confirmado. |
| Reuso de Boella 2006 dentro de esas diez | La ruta `02-bibliografia/roles-contexto-fase-1.md` no está en el main fijado. | [#134](https://github.com/xiidigital/PartyRole-Spec/pull/134) figura fusionado **a `pr-12-recuperacion-roles`**, no a main. Mantengo el enlace fijo al cotejo como respaldo y no lo cuento como segunda obra ni como ficha ya integrada. |

**Orden de integración que evita pisar archivos:** (1) conservar enlaces a los heads exactos y resolver en su rama los bloqueos materiales (conflicto, versión, licencia); (2) usar una sola adenda acordada de seguimiento para STATUS y bitácora, con enlaces a fichas integradas y marcas para las que aún no lo estén; (3) verificar en main las rutas resultantes antes de promover estas propuestas al registro aceptado. No crear una entrada distinta en STATUS por cada rama ni considerar una discusión resuelta solo porque el texto es legible. Este inventario no fusiona PR, no cierra hilos de revisión y no autoriza ampliar búsquedas.

### Qué cubrieron realmente los siete recibos históricos de citas

Contrasté los [recibos R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/consultas-cites-ronda1.json) y el [manifiesto R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/seed_cites_manifest.json) para no volver a pedir resultados por el solo hecho de que se guardó una página. Ambos usaron como corte superior el 12-12-2026.

| Lote | Resultados recuperados frente al total declarado, por semilla | Conclusión que sí permite |
|---|---|---|
| R1 | Loebe `W2121939662`: 87/87; Boella et al. `W2099405401`: 68/68; Calafiore `W2760571717`: 11/11; Asuquo `W2804814898`: 1/1. | Los cuatro recibos HTTP 200 alcanzaron el total declarado en una página por semilla. No hay indicio de truncamiento por el límite de 100 en esas cuatro solicitudes. |
| R2 | SRC-0001 `W2038429440`: 459/459; SRC-0002 `W7250647378`: 0/0; SRC-0003 `W3135634956`: 8/8. | El manifiesto marca completitud por semilla y distingue el cero real de SRC-0002 de una consulta fallida o ausente. |

La suma `87 + 68 + 11 + 1 + 459 + 0 + 8 = 634` concilia los pares recuperados. **Alcanzar el total declarado para estas siete semillas no es la parada de E-05:** hay que decidir elegibilidad y comprobar una ronda completa sin nuevas obras elegibles. Para los 14 textos propuestos, este cruce sigue sin mostrar un recibo como semilla. En una futura lista de faltantes, no pedir por segunda vez lo ya recuperado de las siete semillas, ni registrar «solo se guardó una página» como falla cuando los números cuadran. No consulté el índice para esta comprobación.

## Corte de ejecución anterior · 19-12-2026, Ciudad de México

Este plan sustituye las indicaciones de trabajo de los cortes históricos de abajo, que se conservan como antecedentes. En `main` [`8c9785b`](https://github.com/xiidigital/PartyRole-Spec/commit/8c9785b2907fdf7841b778afcf1a26d377f60db0) ya están integrados #182 (matriz), #184 y #215 (R2 y conciliación reproducida desde `main`) y #217 (cinco fichas). La cola de PR no define el cierre metodológico.

| Orden | Acción y entregable | Criterio para dejar de trabajar ese bloque |
|---|---|---|
| 1 · Selección, en ejecución | Trabajar primero las fuentes cuyo texto ya está disponible. Dejar por DOI/ID una decisión de etapa 2 o un impedimento concreto, con edición, pasaje, motivo, RQ y responsable. Consolidar esta primera tanda antes de agregar otra. | Ninguna de las cinco filas queda sin decisión registrada o sin un faltante accionable. Título o resumen no bastan para una inclusión definitiva; no imputar E1 si falta acceso. |
| 2 · Cobertura, en paralelo sin consultas | Cotejar los reportes y archivos existentes contra las [16 celdas reauditoradas](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7862647501). Solo cambiar una celda si existe un comprobante asociable a consulta, proveedor, fecha, página, recuento y parada, o un fallo documentado. | Una pasada por los registros existentes identificados y un listado finito de faltantes. Si no aparecen, la entrega documenta 6/22 con evidencia y 16 sin respaldo verificable; el bloque documental se agota, pero no se declara cobertura completa ni se relanza una búsqueda. |
| 3 · Citas, después de adjudicar elegibilidad | Fijar la lista de obras elegibles y cotejar cuáles tienen una ejecución entrante válida ya guardada. Separar «sin archivo», «falló», «cero citas» y «citas sin nuevas obras elegibles». Registrar el delta de nuevas elegibles después de deduplicación y selección. | Solo una ronda completa por todas las obras de esa ronda, con cero elegibles nuevas y evidencia por entrada, satisface E-05. Si no se puede reconstruir con archivos, registrar el faltante exacto y separar cualquier futura consulta en un bloque acotado; no abrirla a escondidas ni declarar saturación. |

### Primera tanda ejecutada: cinco obras cotejadas

Corte y responsable: 19-12-2026 (CDMX), César Benjamín. Fuente de decisiones, pasajes, versiones y enlaces por fila: [matriz integrada #217](https://github.com/xiidigital/PartyRole-Spec/blob/948c99f0322d90a15722f126b5804c2deb669faf/registro-investigacion/replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md). Se conserva la P histórica de etapa 1 en las cinco filas de R2. Confirmación o propuesta de **etapa 2** no equivale a inclusión definitiva del corpus.

| Obra / ordinal / ID | Decisión o impedimento registrado | Evidencia decisiva y acción siguiente |
|---|---|---|
| Hulstijn / 374 / `W7138911676` | **P textual confirmada para contraste RQ-03/04**, no inclusión final. | Capítulo editorial identificado y preservado; §§8.1, 8.3–8.4, 8.6, defs. 8.1–8.2. Aporta cualificación, adopción y cese; extraer esas distinciones, no atribuirle un acto observado. |
| Weigand, Johannesson y Guizzardi / 392 / `W4404868183` | **P textual confirmada para contraste RQ-03/04**, no inclusión final. | Capítulo publicado, §3.3 fig. 3 y §4 fig. 5, pp. 288–292. Extraer nombramiento, asignación y actuación como tres sucesos, conservando el límite de ejemplo y no redistribución. |
| Oruç y Aßmann / 383 / `W7241990778` | **P textual propuesta**, alcance de software; conservación histórica no comprobada. | §§5.1–5.3: C2/C3/C7; §7.8 y tablas 13–14 limitan el alcance. Cotejar la versión editorial accesible contra los localizadores antes de consolidar; no afirmar que sus bytes son los del HTML leído ni que prueba autoridad externa. |
| Grote / 372 / `W7134900205` | **P textual propuesta**, alcance de modelos organizacionales; no usar la cardinalidad en disputa como resultado. | Tesis institucional, §§4.2.2, 4.4.2 y 5.1–5.4. Extraer separación actor/rol/tarea y el método de evaluación; llevar a una nota separada la discrepancia figura/prosa y no redistribuir el PDF mientras no se aclare la licencia. |
| Zhu / 278 / `W4213032647` | **Pendiente por versión**: P provisional, sin E1 ni inclusión. | §§4.3.1–4.3.2 de copia atribuida al autor. Identificar manifestación; no usar la ecuación 4.36 ni la cardinalidad hasta cotejarlas en una copia verificable. Si la copia no aparece en el siguiente cotejo, mantener el pendiente explícito, sin repetir búsqueda general. |

**Balance de la tanda:** 2 P textuales confirmadas, 2 propuestas para consolidación tras los cotejos señalados y 1 pendiente por versión; 0 inclusiones definitivas. La siguiente tanda empieza por convertir las cuatro candidatas en fichas de extracción comparables (cualificación, asignación, facultad, ejercicio y límites), no por aumentar el universo.

### Extracción comparativa inicial: cuatro fuentes sobre cinco ejes

Síntesis a partir de [las fichas fijadas en #217](https://github.com/xiidigital/PartyRole-Spec/blob/948c99f0322d90a15722f126b5804c2deb669faf/registro-investigacion/replicacion/fase-1-roles/evaluacion-conjunta-etapa2-calidad-20261219.md#matriz-comparativa). «No acreditado» se refiere al pasaje cotejado, no a la ausencia del concepto en toda la fuente. No se vuelve a leer un original ni se heredan evidencias entre fuentes.

| Cotejo | Cualificación | Asignación y contexto | Facultad | Ejercicio | Vigencia |
|---|---|---|---|---|---|
| Hulstijn, 374, §8.6 defs. 8.1–8.2; §§8.1, 8.3–8.4 | La condición de cualificación no realiza la entrada. | La entrada abre una relación de rol contextual, no un nombramiento institucional observado. | Poder del rol como mecanismo conceptual; no mandato jurídico comprobado. | La relación de ejercicio no es una traza de un acto concreto. | Entrada y salida acotan la relación; que no se vea la salida no prueba vigencia indefinida. |
| Weigand et al., 392, §3.3 fig. 3 y §4 fig. 5/props. 1–3 | En el ejemplo, nombramiento no equivale a un criterio de elegibilidad ya verificado. | La posición de profesora y la asignación de la clase aparecen como sucesos distintos. | El ejemplo atribuye al decano el acto de asignar; no traslada esa autorización a quien imparte ni prueba un mandato real. | Asignar la clase e impartirla son eventos diferentes; el horario prueba programación en el ejemplo, no ejecución. | La secuencia conceptual no fija un intervalo jurídico verificable. |
| SocialRbSC, 383, §§5.1–5.3 C2/C3/C7, §7.8 y tablas 13–14 | `@PlayableRoles` registra tipos permitidos. | C2/C3 validan declaraciones y referencia contextual; no acreditan una asignación externa. | La validación de referencias es una regla de software, no una autorización organizacional. | C7 limita jugadores simultáneos; no acredita un acto fuera del sistema. | Simultaneidad no equivale a fechas de alta/baja ni a vigencia de un mandato. |
| Grote, 372, §4.2.2 fig. 4-2 pp. 92–94 y §4.4.2 fig. 4-8 pp. 107–108 | Capacidad y repertorio de roles se distinguen del perfil. | Metamodelo actor–rol–tarea; no instancia fechada. Figura y prosa no se usan para imponer cardinalidad. | Derechos y deberes del perfil son descripción de responsabilidad, no evidencia de delegación válida. | Tarea prescrita no es tarea ejecutada. | Repertorio en distintos momentos no documenta un intervalo concreto. |

**Resultado para RQ-03/RQ-04:** los cuatro alcances justifican tratar la posibilidad, el vínculo, la facultad y el acto como datos distintos. Como comprobación conceptual, un agente habilitado y un profesor programado son contraejemplos a «rol posible o asignado implica hecho ejecutado»; un perfil con facultades descritas no prueba que una persona recibió autorización. La primera distinción se sustenta en los mecanismos comparados; las reglas de prueba de un caso institucional siguen siendo una inferencia de diseño, no una conclusión empírica de las fuentes. E-CARGO queda fuera de esta extracción por versión, no por irrelevancia. Ninguna fila cambia la inclusión definitiva.

## 1. Recuperación E-05: integrado frente a no verificable

El protocolo vigente tiene **11 cadenas literales**, cada una por separado en OpenAlex y Crossref: 22 combinaciones planeadas. Para OpenAlex prescribe título/resumen, corte 2026-12-12, páginas de 100 y cursor; para Crossref, título, mismo corte y 100 filas. La parada ocurre al bajar de 10 % pertinente en una página completa o alcanzar 500 registros por combinación. Se registra la página y su precisión; el total declarado no equivale a agotamiento. Se conservan parámetros, hora CDMX, filas y procedencia. Se deduplica por DOI normalizado y, si falta, por título/autor inicial/año. Ante duda, se pasa a texto completo; A (acceso pendiente) y L (traducción pendiente) permanecen abiertos. Estos son requisitos del protocolo, no resultados de búsqueda.

En los artefactos integrados se puede respaldar **3/11 cadenas y 6/22 combinaciones**: la cadena inicial de roles (#180) y las dos variantes de modelado conceptual de #183, cada una en ambos proveedores. [#131, balance](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-7850886285) registra el cotejo de esas 6 combinaciones y 900 **filas de proveedor** (300 de #180 y 600 de #183); no son 900 obras ni decisiones de inclusión. #183 terminó integrado en el main fijado e informa 37 apariciones pertinentes por título, no un número de obras únicas verificado.

La [matriz que hoy está en main](https://github.com/xiidigital/PartyRole-Spec/blob/525fe2c770ea42ffb46386883edc3d9c81fa900b/registro-investigacion/replicacion/fase-1-roles/cobertura-plan-20261218.md), procedente de #180, aún conserva el corte antiguo 1/11 y 2/22. El [PR #182](https://github.com/xiidigital/PartyRole-Spec/pull/182), head `ec3fa19b2319b03e8eefdda56442f7b10cc95871`, agrega la primera tanda entrante de #181 pero también mantiene esas cifras antiguas. Su base es `12155fd4f7fa385188fa05d01e09eb8a8ab04c5c`; contra el main actual está 2 commits adelante y 1 atrás y modifica esa misma matriz. Antes de integrarlo hay que reconciliarlo con #183 y con el estado entrante real.

Las otras **16 combinaciones** carecen de artefactos reproducibles en main según la revisión documentada en #131. «Sin evidencia reproducible en main» no significa «nunca ejecutadas» ni autoriza a inferir su parada. El primer paso es comprobar si los manifiestos, exportaciones y trazas de esas ejecuciones se pueden recuperar legítimamente de registros existentes; si no se recuperan, se deja la brecha explícita. Este corte no autoriza repetir consultas ni cambiar E-05. No se deben repetir lotes a partir de un total declarado ni contar reportes históricos como una corrida reproducible.

## 2. Selección, calidad y textos: PRs pendientes no son corpus aprobado

El protocolo separa recuperación, cribado, revisión de texto y decisión. P no es inclusión; E1 requiere motivo; E2 exige revisar si falta estructura conceptual inspeccionable; ante duda se pasa a texto; A/L quedan abiertos hasta resolver el impedimento. La segunda etapa registra motivo, pasaje, versión y pendiente por obra. La selección debe quedar conciliada con duplicados, registros únicos, excluidos, pendientes e incluidos.

- **R1 de citas entrantes:** [#181](https://github.com/xiidigital/PartyRole-Spec/pull/181) está integrado: 167 pares dirigidos/163 obras; D=4, E1=12, P=147. Es una primera tanda por semillas; no contiene decisiones de texto para las 147 P ni prueba una ronda completa.
- **R2 por semillas:** [#184](https://github.com/xiidigital/PartyRole-Spec/pull/184), head `64526b7f9e7c8184b2e62b863c2275e33c023704`, sigue abierto en borrador. El pin de datos de origen `465404299015010c2c24b6c63ab327fb311614a5` es distinto del head. Registra 467 pares/467 IDs de obra en la segunda tanda, 43 obras cruzadas con R1, más las prioridades B1 y el cribado B2–B8. Los estados P/A/E1/D y las lecturas anotadas siguen siendo los estados del paquete; no son selección consolidada.
- **Conciliación R1/R2:** [#215](https://github.com/xiidigital/PartyRole-Spec/pull/215), head `9203c0d9b81c715caf2f22ef21e676f11b60737f`, salió de borrador y reporta 634 pares dirigidos, 587 IDs OpenAlex distintos de citantes y 425 DOI distintos no vacíos. Estos denominadores no son equivalentes entre sí. Depende del paquete R2 de #184: el orden verificable es revisar/integrar #184 antes de usar el agregado de #215 como base integrada. La conciliación de denominadores no sustituye selección ni nuevas rondas de citas.
- **Calidad y elegibilidad:** [#217](https://github.com/xiidigital/PartyRole-Spec/pull/217), head `43c1a22939957aab8c52c6e04419d750620182b8`, salió de borrador; propone cuatro fichas para comparación y conserva E-CARGO como provisional. [#218](https://github.com/xiidigital/PartyRole-Spec/pull/218), head `b1f15353b4b7244f946053e5315e99e327803d38`, propone decisiones de etapa 2 para ordinales 269, 324 y 394 y también sigue en borrador. Ninguno cambia por sí solo la selección formal.
- **Acceso de texto:** siguen abiertos [#214](https://github.com/xiidigital/PartyRole-Spec/issues/214) (Grote et al., ordinal 211), [#219](https://github.com/xiidigital/PartyRole-Spec/issues/219) (Wood, 269) y [#220](https://github.com/xiidigital/PartyRole-Spec/issues/220) (Weigand et al., 394). Sus resúmenes o metadatos no reemplazan los pasajes. Si el acceso no se resuelve, se conserva A con el faltante concreto; no se convierte en E1.

Parte de las evaluaciones de texto ya puede avanzar con pasajes y versiones existentes, una vez revisados sus PR; eso no requiere más literatura. Las obras aún ambiguas o con texto inaccesible requieren lectura primaria legítima o una decisión explícita de mantenerlas pendientes, nunca una inferencia de exclusión.

## 3. Citas entrantes y referencias salientes son carriles distintos

El mismo apartado de cierre del protocolo manda revisar citas entrantes mediante OpenAlex `cites`, registrar pares dirigidos y repetir sobre incorporaciones hasta **una ronda completa sin nuevas obras elegibles**. #181 acredita solo una primera tanda de citas por semillas; #184 es otra tanda por semillas y está sin integrar. #215 solo concilia sus denominadores. Antes de declarar saturación hay que resolver elegibilidad de texto, ejecutar citas para las obras elegibles, conservar dirección y procedencia y repetir rondas sobre las incorporaciones. Esas consultas posteriores aportan evidencia nueva; no se pueden cerrar con el conteo 634/587 ni con aprobar PR de selección.

El inventario saliente de [#3](https://github.com/xiidigital/PartyRole-Spec/issues/3) tiene otro denominador: **15 menciones / 14 obras** desde las semillas. El [PR #207](https://github.com/xiidigital/PartyRole-Spec/pull/207), abierto y no integrado en el corte, concilia 8 cotejos directos y 6 obras sin cotejo directo; Toyoshima sigue siendo una obra con dos llamadas, con localizadores finos pendientes. Esto no equivale a una ejecución `cites`, a cobertura de las 11 cadenas ni a selección formal. #3/F-0001 permanece abierto y provisional.

## 4. PR-10 / #29 es análisis comparativo paralelo

[#29](https://github.com/xiidigital/PartyRole-Spec/issues/29) conserva la evaluación de referentes y límites de inferencia para estándares/modelos empresariales. Sus fuentes y casos pueden sustentar el componente de análisis de fuentes de la fase 1, pero su estado no sustituye recuperar cada cadena E-05, formalizar selección ni documentar la ronda entrante. El [#221](https://github.com/xiidigital/PartyRole-Spec/pull/221) es un control sintético y no agrega evidencia empírica ni cierra esos requisitos. Las decisiones de #29 deben seguir su criterio propio; no se usan para rellenar registros de búsqueda o la tabla saliente de #3.

## 5. Orden de trabajo que sigue del protocolo

1. Reconciliar #182 contra main/#183 y corregir la matriz existente desde los artefactos integrados de #180, #183 y #181; no repetir una consulta para “arreglar” una cifra.
2. Revisar #184 como fuente de la tanda R2; después integrar o corregir #215 para que el cruce R1/R2 refiera al mismo paquete aceptado y no se describa como corpus.
3. Revisar propuestas #217/#218 y tomar por obra decisiones documentadas con evidencia disponible. Mantener pendientes #214/#219/#220 mientras falte el texto exacto; no cambiar estados históricos ni imponer inclusión.
4. Desde la lista de textos elegibles, ejecutar y registrar las citas entrantes requeridas por el protocolo y continuar las rondas hasta una ronda completa sin nuevas obras elegibles. Esta es la evidencia nueva más clara que no aporta un recuento acumulado de pares.
5. Cerrar por separado la conciliación saliente de #3: conservar 15/14, los 8 cotejos y 6 pendientes, resolver los localizadores no finos de las dos llamadas repetidas cuando el texto citante lo permita y mantener F-0001 provisional mientras corresponda.
6. Conciliar las 11 líneas y sus 22 combinaciones, motivos de parada y deduplicación. Para las 16 sin evidencia reproducible en main, primero recuperar trazas existentes; si no se recuperan, no afirmar cobertura. Cualquier ejecución futura bajo E-05 queda fuera de este bloque. Cerrar el mapa solo cuando cada línea, su cribado, selección, extracción y rastreo de citas tengan estado y denominador explícitos.

```mermaid
flowchart TD
  E["E-05: 11 cadenas × 2 índices"] --> R["Registros por página, parada y procedencia"]
  R --> D["Deduplicación y cribado por etapa"]
  D --> T["Texto, calidad y decisión por obra"]
  T --> C["Lista de obras elegibles"]
  C --> I["Citas entrantes OpenAlex cites"]
  I --> S["Rondas hasta una completa sin nuevas elegibles"]
  R --> G["Cobertura integrada: 6/22; 16 sin evidencia reproducible en main"]
  G --> H["Reconciliar #182 con #183"]
  D --> J["R1 #181 integrado; R2 #184 borrador"]
  J --> K["#215 depende de #184 para el agregado R1/R2"]
  T --> L["#217 en revisión y #218 borrador; #214/#219/#220 acceso/texto"]
  O["Referencias salientes de #3: 15 menciones / 14 obras"] -. "carril distinto" .-> C
  X["Análisis de estándares #29"] -. "no sustituye E-05 ni cites" .-> C
```

## Corte de integración · 2026-12-19, 11:09 CDMX

El listado de GitHub devolvió 52 PR abiertos (13 borradores) y 22 issues abiertos. De los PR abiertos, 25 se crearon el 19 de diciembre UTC; la búsqueda de fusiones para ese mismo corte devolvió cero. Es una foto de cola, no un conteo de bloqueos de investigación.

1. **Cola principal:** revisar primero el contenido y la navegación de #184, manteniendo explícito el conflicto preexistente de #175 en bitácora y sin presentar el borrador como integrado. Verificar después que #215 use los mismos insumos aceptados de R2. No fusionar por separado los PR dependientes para simular avance.
2. **Seguimiento compartido:** #206 permanece abierto y se trata por separado. Las adendas PR-03 y PR-12 esperan el estado efectivo de `main`; no multiplicar ediciones a STATUS, índice o bitácora en cada rama.
3. **Cierre metodológico:** cobertura, decisiones por obra y ronda de citas son tres entregables distintos. No iniciar más búsquedas ni abrir PR adicionales para este corte. Las lecturas, los ensayos sintéticos y la limpieza de cola no sustituyen esos entregables.

## Límites del mapa

Este documento no afirma agotamiento, saturación, corpus final ni selección ratificada. Los conteos citados mantienen sus unidades originales. Un PR abierto o una observación en comentarios cuenta como borrador o evidencia reportada, no como integración a main. No se reabren búsquedas, no se cambian E-05/E-06/E-08 y no se infiere que las combinaciones sin registro nunca se ejecutaron.

## Cruce de selección con recibos entrantes guardados · 20-12-2026

Comparé el [instrumento integrado](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/piloto.csv), el [instrumento del borrador #240](https://github.com/xiidigital/PartyRole-Spec/blob/72213fb0c0caa43dce04eb1720283ce02670b0f1/registro-investigacion/piloto.csv) y las tablas de recuperación [R3](https://github.com/xiidigital/PartyRole-Spec/blob/72213fb0c0caa43dce04eb1720283ce02670b0f1/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r3-20261220/README.md) y [R4](https://github.com/xiidigital/PartyRole-Spec/blob/72213fb0c0caa43dce04eb1720283ce02670b0f1/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/README.md), por ID exacto de semilla y respuesta 200 al corte E-05. Esta adenda actualiza el diagnóstico anterior limitado a R1/R2; no sobrescribe aquellas lecturas históricas ni promueve filas en el instrumento integrado.

| ID de la fila I adicional en #240 | Recibo exacto ya guardado | Filas de citantes | Tratamiento antes de una nueva ejecución |
| --- | --- | ---: | --- |
| W7138911676 | R3, HTTP 200 | 0 | Reusar el recibo y resolver la selección de su descendencia. |
| W4404868183 | R3, HTTP 200 | 2 | Reusar el recibo y resolver la selección de su descendencia. |
| W7241990778 | R3, HTTP 200 | 0 | Reusar el recibo y resolver la selección de su descendencia. |
| W7134900205 | R3, HTTP 200 | 0 | Reusar el recibo y resolver la selección de su descendencia. |
| W4206325157 | R4, HTTP 200 | 14 | Reusar el recibo y resolver la selección de su descendencia. |
| W3161906559 | R4, HTTP 200 | 86 | Reusar el recibo y resolver la selección de su descendencia. |
| W2133727307 | R4, HTTP 200 | 53 | Reusar el recibo y resolver la selección de su descendencia. |
| W3204449497 | R4, HTTP 200 | 1 | Reusar el recibo y resolver la selección de su descendencia. |
| W1577370705 | No localizado en estos paquetes | — | Confirmar que no existe en otro paquete; tratar como brecha, no como cero. |

**Resultado:** las siete inclusiones de main conservan su cobertura R1/R2. De las nueve altas anotadas como I solo en el borrador, **ocho ya tienen recibo exacto** en R3/R4 (156 apariciones en ese subconjunto). La única sin recibo localizado en estos paquetes es **Boella y van der Torre 2006, W1577370705, DOI 10.1007/11961536_6**. El artículo de 2007 no cubre esa brecha. R4 también tiene un cero válido para **W2998269553**, sin fila I en el borrador: se podrá reutilizar si su preprint se incorpora, pero no cuenta como una décima inclusión.

Para cerrar esta parte: fijar el conjunto elegible en el instrumento, conservar los recibos ya obtenidos, revisar sus referencias salientes y registrar por separado los citantes elegibles nuevos tras deduplicar. Los cuatro A de la [conciliación de dudosos](conciliacion-dudosos-r4-20261220.md) no equivalen a E1/E2. El alcance de SocialRbSC sigue limitado a la edición editorial cotejada, no a la ejecución histórica. No se hicieron consultas nuevas, no se actualizó el instrumento y **no se declara una ronda completa sin altas**.

### Adjudicación acotada: Boella y van der Torre, DALT 2006

20-12-2026, Ciudad de México. Identidad confirmada: W1577370705, DOI 10.1007/11961536_6, [edición Springer pp. 78–88](https://link.springer.com/chapter/10.1007/11961536_6). Para la lectura de mecanismos usé la [copia pública de DALT alojada por un editor del volumen](https://staff.fnwi.uva.nl/u.endriss/DALT-2006/papers/boella.pdf), 16 páginas PDF. No identifico ambas versiones por bytes. En particular, no traslado a Springer la numeración de referencias de la copia DALT.

**Contraste del taller (no fundamento de la I editorial):** la copia DALT, §§4.2–4.4, páginas PDF 9–12, distingue la dependencia de la definición del rol respecto a la institución, las relaciones internas de componentes y el alcance de comportamientos que afectan el estado institucional. Regla de traslado a la comparación: un perfil que define ese poder no documenta que se ejecutó un acto, y el acceso de un comportamiento en el modelo no es, por sí solo, un mandato jurídico. **Control propuesto, no ejecutado:** dos instituciones usan el mismo nombre de rol; la primera contiene la definición que habilita un comportamiento y la segunda no. La equivalencia del nombre no propaga la facultad a la segunda ni produce un evento en ninguna.

| Dirección documental (citante → citada) | Evidencia exacta | Conciliación |
| --- | --- | --- |
| Boella y van der Torre 2006 → Steimann 2000 (SRC-0001) | Copia DALT §3, página PDF 7, referencia 21; Springer lista la misma obra como referencia 20. | Coincide con [R2, p1:87](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L87). Es una cita **saliente** de Boella; no cubre su consulta entrante. |
| Boella y van der Torre 2006 → Masolo et al. 2004 (SRC-0002) | Copia DALT §§1 y 3, referencia 7, punto de partida declarado; Springer referencia 15. | Relación documental a una inclusión existente; no confundir con la distinta obra de Masolo sobre *qua-individuals*. No cambia el cero de la respuesta histórica de OpenAlex para SRC-0002. |
| Toyoshima 2021 (SRC-0003) → Boella y van der Torre 2006 | [Bibliografía editorial de SRC-0003](https://journals.sagepub.com/doi/10.3233/AO-210244), entrada Boella y van der Torre, LNCS 4327, pp. 78–88. | Una cita **entrante** hacia Boella confirmada en bibliografía, sin inferir influencia específica. El citante ya está incluido. No reemplaza el recibo de OpenAlex ni demuestra agotamiento. |

La revisión focal contrasta las dos obras citadas ya incluidas y un citante conocido; no se presenta como cribado exhaustivo de toda la bibliografía de DALT. No hubo consulta nueva al índice ni cambio en los 634 pares históricos.


### Rectificación de versión: fundamento de la selección y alcance de los poderes

20-12-2026, Ciudad de México. La [edición Springer de 11 páginas](https://link.springer.com/chapter/10.1007/11961536_6) y las [notas de taller de 16 páginas](https://staff.fnwi.uva.nl/u.endriss/DALT-2006/papers/boella.pdf) no son equivalentes por contenido. El [ejemplar maquetado cotejado](https://citeseerx.ist.psu.edu/document?doi=0e63039231e946328fa8456e19d36aab19f71602&repid=rep1&type=pdf) coincide con Springer en título, autores, paginación (78–88) y bibliografía de 22 entradas. Su §2 deja fuera los poderes internos y §5, p. 87, los señala como trabajo futuro. Por tanto, la formalización de acceso de §4.4, def. 3, y el control propuesto arriba quedan **solo para la versión del taller**. El [registro ORBilu](https://orbilu.uni.lu/handle/10993/25311) etiqueta su depósito como postprint, pero el archivo corresponde al volumen de notas del taller, no al capítulo final.

La [fila W1577370705 del borrador #240](https://github.com/xiidigital/PartyRole-Spec/blob/5bf5ad4e78f5d485adde3a0467110bbed7ed2420/registro-investigacion/piloto.csv) se sostiene por §4 de Springer (defs. 1–2, C1–C2 y fig. 1, pp. 83–87): distingue pertenencia institucional, clasificación del jugador, afiliación y representación. C2 no explicita un intervalo como el antecedente B1; no usarlo como modelo completo de vigencia. **Control propuesto:** si se conoce una afiliación por clasificación y pertenencia, pero no se acredita representación ni acto, no llenar esos dos campos por inferencia.

Para cotejar referencias de la semilla DOI, mantener **22 entradas editoriales** aparte de las **26 de las notas**. Masolo 2004 y Steimann conservan los anclajes dobles indicados arriba; las dos obras de Masolo no se fusionan. No duplicar la semilla por versión. Se preservaron decisiones y cifras históricas; sigue sin recibo la consulta entrante de esta semilla.

## Estado reconciliado tras integrar #240 en main · corte b5f3f04

Verifiqué el corte `main` `b5f3f048e0d9d897051d672a03a24b7db1b2d933`. La conciliación reproducible [`verificar_conciliacion_r4_main.py`](verificar_conciliacion_r4_main.py) lee la cola aditiva completa, las apariciones R4, el subconjunto cotejado de la rama y `piloto.csv`; su salida [`cola-r4-resuelta-main-20261221.csv`](cola-r4-resuelta-main-20261221.csv) conserva un renglón por ID y los localizadores originales, y el JSON registra hashes y balances. No cambia recibos ni E-05. La cola completa tiene **110 IDs y 111 apariciones**; el cribado aditivo queda en **40 P, 47 D y 23 E1**. El archivo `cola-r4-cotejada` de la rama es un subconjunto trazado de 86 IDs, no el denominador completo. P/D/E1 son estados de cribado por título/resumen, no inclusión.

Diez I ya registradas en `main` son reutilizables para este cruce porque cada fila del instrumento contiene manifestación y pasaje exacto. No añado decisiones: cinco proceden de P aditivo y cinco de D aditivo. W4417469616 conserva A por versión; la ficha editorial no sustituye la comprobación del pasaje en el capítulo. Quedan **35 P** sin decisión de texto en el instrumento (manifestación exacta, lectura y pasaje localizable), **41 D** sin resolver (lectura suficiente para decidir pertinencia o documentar por qué persiste la duda) y **23 E1** como exclusiones de etapa 1 basadas en título/resumen. E1 no son inclusiones; el motivo de etapa 1 permanece en el paquete R4. La A requiere cotejo del capítulo editorial pp. 348–365.

| ID OpenAlex | Pasaje reutilizable ya registrado en `main` |
|---|---|
| W4387492937 | `§5.1`, figs. 5–7 · [piloto.csv, fila 28](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L28) |
| W4400020954 | `§§3.3–3.4`, figs. 3–5 · [fila 29](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L29) |
| W4385073874 | figs. 8–9 · [fila 30](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L30) |
| W4311858218 | `§§3.1.1, 4.3.2`, MC1–MC2, listado 2 · [fila 31](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L31) |
| W4405376743 | `§§2, 4–5`, figs. 2–3, 5 · [fila 32](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L32) |
| W7140189198 | `§§4.2.3–4.3`, listados 11–13, 16 · [fila 34](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L34) |
| W4319881075 | `§§5.2–5.3`, figs. 5, 7–8 · [fila 35](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L35) |
| W3199651620 | `§§4.6–4.7`, ejemplo de alquiler; nota 6 editorial · [fila 36](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L36) |
| W2145906432 | `§§2.3–2.4, 2.6` · [fila 37](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L37) |
| W2160536524 | `§IV` · [fila 38](https://github.com/xiidigital/PartyRole-Spec/blob/b5f3f048e0d9d897051d672a03a24b7db1b2d933/registro-investigacion/piloto.csv#L38) |

```mermaid
flowchart LR
  Q[110 IDs / 111 aristas R4] --> S[40 P · 47 D · 23 E1 aditivos]
  S --> I[10 I ya verificadas en main; no se añaden]
  S --> P[35 P requieren lectura y pasaje]
  S --> D[41 D requieren resolver duda]
  S --> E[23 E1 conservan motivo de etapa 1]
  S --> A[1 A por versión: W4417469616]
```

El balance de citas tampoco acredita cierre: R4 conserva cinco semillas y 154 apariciones; R1/R2 tienen sus tandas previas registradas. Debo resolver elegibilidad de texto, ejecutar las citas de cada obra elegible y continuar hasta una ronda completa sin nuevas obras elegibles. Las referencias salientes de #3 son otro carril. No abrí consultas, no modifiqué #207 ni alteré la selección formal.

## Revisión de texto disponible entre los 35 P pendientes · 2026-12-21

Crucé los 35 P pendientes del inventario con las tres tandas de cotejo ya presentes y el material bibliográfico local. La [evaluación por obra](evaluacion-textual-r4-p-pendientes-20261221.csv) conserva DOI/ID, arista R4, nivel previo de evidencia, versión/pasaje cuando existe, mecanismo, dictamen y límite/faltante. El [generador/verificador](dictaminar_p_r4_disponibles.py) fija los hashes del inventario y de los recibos de cribado, y detecta omisión y duplicación.

Hay **11** con texto o artefacto de alcance identificable: **9 controles/comparaciones y 2 contextuales**. Sus mecanismos ayudan a separar rol, contexto, calificación, activación, delegación y ejercicio, pero las lecturas de control/contexto no justifican añadirlas al núcleo. No propongo una I adicional. Los **24** restantes no tienen texto completo ni pasaje verificable en los artefactos revisados; el CSV da para cada uno ID, DOI si consta, título, arista de origen y nivel de título/resumen. Permanecen P: la falta de texto no es E1. No se requiere una consulta nueva; falta conseguir/cotejar la manifestación exacta y registrar pasaje para decidir etapa 2.

## Conciliación de los 47 D aditivos de R4 · 2026-12-22

La cifra **41 D sin decisión** del primer cruce era el saldo contra el instrumento de `main`, no la cola que aún carecía de evidencia. La matriz reproducible [`evaluacion-disposiciones-r4-d-20261222.csv`](evaluacion-disposiciones-r4-d-20261222.csv), producida por [`reconciliar_d_r4.py`](reconciliar_d_r4.py), une los 47 IDs y sus localizadores con los dictámenes ya registrados en `conciliacion-dudosos-r4-20261220.md`. El recuento es: **5** I formales reutilizables de `main` (sin altas nuevas), **36** disposiciones aditivas sustentadas por el expediente existente y **6** pendientes reales. La etiqueta R4 `D` y `piloto.csv` no cambian; las 36 son propuestas de segunda lectura, no nuevas inclusiones oficiales.

Los seis pendientes son W4417469616 (cotejo de la edición Springer, pp. 348–365), W4401395332 (texto completo IADIS para preservar etiquetas heredadas en instancias), W7111630975 (texto portugués de autor único), W7125630934 (PDF de la pieza r3311), W7163814251 (capítulo, pp. 296–311) y W15871500 (cuerpo de la edición exacta; el resumen no basta). Para los cinco primeros falta el texto o la manifestación indicada; W15871500 tiene solo resumen/bibliografía y no admite dictamen del cuerpo.

```mermaid
flowchart LR
  D[47 filas D aditivas] --> I[5 I ya formalizadas en main]
  D --> R[36 disposiciones preexistentes con evidencia ya registrada]
  D --> P[6 pendientes reales]
  R -. sin cambio .-> H[etiquetas históricas y selección formal]
```

El verificador concilia los 47 IDs contra la cola fijada, comprueba disjunción exacta con las 35 P, valida las cinco I de `main`, y ejecuta controles negativos de omisión y duplicación en memoria. No lee ni altera fuentes externas; las referencias por ID apuntan a las entradas individualizadas del expediente. Resultado: 47/47, 47 IDs únicos, 36/5/6 por grupo, 0 cambios históricos y 0 inclusiones añadidas. La cifra 41 se conserva como el saldo histórico del cruce previo, no como pendientes actuales.
