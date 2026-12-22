# Adjudicación de la cola de selección de #131

**Corte:** 2026-12-20 (America/Mexico_City). **Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR borrador #240](https://github.com/xiidigital/PartyRole-Spec/pull/240). Este registro aplica el instrumento de dos etapas vigente de `protocolo-investigacion.md` a la cola de 15 IDs que #131 enumeró el 20 de diciembre. Conserva los recibos y las P históricas. No ratifica E-06 ni la propuesta E-08.

## Decisiones que ya pueden cerrarse

Nueve obras pasan como **I** en el instrumento [piloto.csv](../../../piloto.csv): cuatro P textuales evaluadas en la matriz de calidad, cuatro de las cinco candidatas R1/B1 y una lectura dirigida anterior reutilizada sin repetirla. En cada caso la inclusión es conceptual/comparativa, no evidencia de una asignación o acto real. Los localizadores y límites están en las fichas ya existentes, enlazadas abajo.

| ID OpenAlex | Obra | Decisión | Evidencia que la sostiene | Límite |
|---|---|---|---|---|
| W7138911676 | Hulstijn, *Roles and Relationships* (2026) | I | §8.6, defs. 8.1–8.2 y §§8.1, 8.3–8.4; [ficha conjunta](evaluacion-conjunta-etapa2-calidad-20261219.md#matriz-comparativa) | Distingue cualificación, entrada, ejercicio y cese; no identifica una asignación empresarial observada. |
| W4404868183 | Weigand et al., *The Dual Nature of Organizational Policies* (2024/2025) | I | §§3.3 y 4, figs. 3 y 5, proposiciones 1–3; [ficha conjunta](evaluacion-conjunta-etapa2-calidad-20261219.md#matriz-comparativa) | Separa nombramiento, asignación y acción; ejemplo conceptual, no traza real. |
| W7241990778 | Oruç y Aßmann, SocialRbSC (2026) | I | HTML editorial, §§5.1–5.3, §7 y §7.8; [ficha conjunta](evaluacion-conjunta-etapa2-calidad-20261219.md#matriz-comparativa) | Comparador técnico de agentes de software; no acredita rol organizacional o acto externo. |
| W7134900205 | Grote, tesis ASE (2026) | I | Lecturas dirigidas de §4.2.2, §4.4.2, §1.3, §5.1, §§5.3.1–5.3.2 y §5.4; [ficha conjunta](evaluacion-conjunta-etapa2-calidad-20261219.md#matriz-comparativa) | Modelo y evaluación organizacional; no es registro longitudinal de asignación y ejercicio. |
| W4206325157 | Toyoshima et al., marco disposicional (2021) | I | FOIS 2021, pp. 64–65 y 74–76; [cotejo R1/B1](evaluacion-r1-b1-candidatas-20261220/README.md) | Contraste formal de realizables, procesos y contexto; no demuestra práctica real. |
| W3161906559 | Guizzardi et al., tipos y taxonomías (2021) | I | Resumen editorial; §§3, 4.1–4.2, figs. 6–8; [cotejo R1/B1](evaluacion-r1-b1-candidatas-20261220/README.md) | Contraste de role/roleMixin y restricciones, no una asignación de una party. La prioridad B1 histórica sigue separada. |
| W2133727307 | Baldoni et al., *Interaction between Objects in powerJava* (2007) | I | JOT 6(2), §§2–4; [cotejo R1/B1](evaluacion-r1-b1-candidatas-20261220/README.md) | Contrasta rol, jugador, poder y llamada; poder de software no equivale a mandato jurídico. |
| W3204449497 | Toyoshima, *Roles and Their Siblings in BFO* (2019) | I | CEUR-WS 2931, D.1–D.9, §II, §III.C–D pp. 2–4 y §IV/C p. 6; [cotejo R1/B1](evaluacion-r1-b1-candidatas-20261220/README.md) | Distingue potencial y realización; DOI ausente y no inferido. |
| W1577370705 | Boella y van der Torre, *A Foundational Ontology of Organizations and Roles* (2006) | I | §4 editorial, defs. 1–2, C1–C2 y fig. 1, pp. 83–87. Los poderes se formalizan solo en las notas de taller. | Ontología formal de roles y organizaciones; no prueba asignaciones observadas. |

## Casos que siguen abiertos por evidencia insuficiente

| ID OpenAlex | Estado | Evidencia disponible | Dato preciso que falta |
|---|---|---|---|
| W2998269553 | Comparador contextual; no I directa | La lectura fijada formaliza acciones, contexto, intervalo y eventos. | El material no documenta un mecanismo de identidad de party o asignación de rol. Se conserva como contraste de participación/realización temporal, sin promoverlo al corpus directo. |
| W4213032647 (E-CARGO) | A por versión | Wiley confirma identidad bibliográfica ([registro editorial](https://onlinelibrary.wiley.com/doi/10.1002/9781119693123.ch4)); la ficha de #213 cita texto atribuido al autor, §§4.3.1–4.3.2 y defs. 4.30–4.38. El DOI resolvió a Wiley con HTTP 403 en el acceso actual. | Identificar la versión exacta del texto leído y resolver la discrepancia entre §§4.3.1–4.3.2. No usar la ecuación 4.36 mientras no se verifique visualmente en esa versión. |
| W2213201536 | Ambigua, etapa 2 pendiente | [Springer](https://link.springer.com/chapter/10.1007/978-3-642-33876-2_21) confirma publicación, páginas, título y resumen: roles derivados según eventos/procesos pasados o futuros, con un modelo temporal. El texto completo se ofrece bajo suscripción/compra. | Texto completo editorial o copia autorizada y localizadores comprobables. El resumen no basta para inclusión ni exclusión. |
| W2019546779 | A/ambigua, etapa 2 pendiente | El DOI `10.1109/edocw.2010.23` redirige a IEEE Xplore; el acceso actual devuelve HTTP 202. DBLP confirma metadatos, pero no se consultó el texto del enlace de autor. | Acceso legítimo a texto completo y verificación de versión/localizadores. |
| W2130485792 | Ambigua, etapa 2 pendiente | [Repositorio institucional de Twente](https://research.utwente.nl/en/publications/an-ontologically-well-founded-profile-for-uml-conceptual-models/) y [Springer](https://link.springer.com/chapter/10.1007/978-3-540-25975-6_10) confirman el trabajo y su resumen; propone un perfil UML y un patrón para un problema recurrente de modelado de roles. | Texto completo editorial o copia de autor identificable; el resumen solo mantiene la candidatura. |
| W2171475148 | Ambigua, etapa 2 pendiente | [Springer](https://link.springer.com/chapter/10.1007/11926078_58) confirma la edición 2006 y un resumen sobre una role-ontology que vincula tareas con conceptos de rol para navegación de servicios. El capítulo completo requiere suscripción/compra. | Texto completo editorial o copia autorizada y pasajes sobre tipo, contexto y asignación. |

Por tanto, la subcola de 15 IDs queda contabilizada como **9 I, 1 comparador contextual y 5 pendientes** (una cuestión de versión y cuatro de evidencia textual). “Pendiente” aquí no significa E1, y “contextual” no se convierte en inclusión directa. Las etiquetas de título y las filas R1/R2 no se reescriben.

## Revisión de citas y cobertura

La tanda R3 de citas entrantes para Hulstijn, Weigand, Oruç–Aßmann y Grote está cerrada: HTTP 200 en cuatro semillas, tres ceros reales y dos resultados para Weigand; el cribado y la lectura dirigida dejaron cero nuevas obras elegibles en ese lote. Véase [R3](citas-entrantes-r3-20261220/README.md).

La tanda R4 de los cinco candidatos R1/B1 también terminó su recuperación. Sus 154 apariciones se mantienen separadas de las obras; 20 son IDs ya registrados. De las restantes, quedan 111 apariciones P que corresponden a 110 IDs únicos, aún sin decisión de texto. La fase 1 no puede declararse completa hasta resolver esas 110 obras, las cinco pendientes de esta cola, la discrepancia Crossref-03 p2 y cualquier ronda de citas que produzca nueva obra elegible. Véase [R4 y sus verificadores](citas-entrantes-r4-20261220/README.md).

~~~mermaid
flowchart TD
  A[15 IDs de la cola de #131] --> I[9 I registradas]
  A --> C[1 comparador contextual]
  A --> P[5 pendientes por versión/texto]
  I --> R3[R3 cerrada: 0 nuevas elegibles]
  I --> R4[R4 capturada: 111 P titulares por resolver]
  P --> F[Fase 1 sigue abierta]
  C --> F
  R4 --> F
~~~

## Segunda adjudicación: cuatro textos cotejados

20-12-2026, Ciudad de México. Este corte actualiza cuatro estados por falta de texto sin reescribir el registro histórico. Apliqué etapa 2 a las copias identificadas, sin trasladar evidencias entre manifestaciones.

| ID | Texto y DOI | Dictamen de etapa 2 |
| --- | --- | --- |
| W2213201536 | [Kozaki et al., roles derivados](https://www.academia.edu/23747735/A_Model_of_Derived_Roles) · [10.1007/978-3-642-33876-2_21](https://doi.org/10.1007/978-3-642-33876-2_21) | **I de contraste.** Copia atribuida a Mizoguchi, §§2, 3.1 y 4.4/fig. 4. Jugador potencial, portador y dependencia de un evento pasado o futuro se distinguen. No acredita un evento real ni se supone igualdad binaria con Springer. |
| W2019546779 | [Meertens et al., metamodelo empresarial](https://ris.utwente.nl/ws/portalfiles/portal/5529644/towards.pdf) · [10.1109/EDOCW.2010.23](https://doi.org/10.1109/EDOCW.2010.23) | **I de contraste.** Copia institucional Twente, §I.B, §II, §III.C y figs. 2–3. Separa tipo de jugador permitido, jugador efectivo, rol y contexto. No acredita mandato; las restricciones de tiempo y lugar quedan fuera de alcance. |
| W2130485792 | [Guizzardi et al., perfil UML](https://www-docs.b-tu.de/fg-internet-technologie/public/publications/wagner/CAiSE2004-LNCS3084.pdf) · [10.1007/978-3-540-25975-6_10](https://doi.org/10.1007/978-3-540-25975-6_10) | **I de contraste.** Copia maquetada LNCS 3084 pp. 112–126, tabla 1 y §4 figs. 5–6. Customer abarca tipos de portador disjuntos sin aportarles identidad; se separa la dependencia contextual. Es distinto de OntoUML 2 de 2021. |
| W2171475148 | [Fukazawa et al., navegación de servicios](https://files.ifi.uzh.ch/ddis/iswc_archive/iswc/pps/web/2006/lsdis.cs.uga.edu/iswc06/items/Fukazawa2006qy.pdf) · [10.1007/11926078_58](https://doi.org/10.1007/11926078_58) | **I de contraste.** Copia del archivo de ISWC, §§2.5 y 3.4, tabla 1 y fig. 6. El rol de tarea orienta recomendaciones; se registra clic o selección, no prestación de servicio. Contraste técnico, no selección de categorías sociales ni prueba de eficacia. |

El [instrumento de esta rama](../../../piloto.csv) queda con **13 I, 1 comparador contextual (Gu et al.) y 1 A por versión (E-CARGO)** para la cola de 15. No se promueve a Gu et al. por tener un cero del índice. Los ocho recibos previos se reutilizan; en los paquetes R1–R4 no consta recibo entrante para Boella 2006 ni para estos cuatro IDs. La ausencia de recibo no equivale a una respuesta cero. Estas decisiones no están en main y no constituyen cierre E-05. No hubo nuevas consultas a los índices.

## Cruce documental de las cuatro altas y control de E-CARGO

20-12-2026, Ciudad de México. Busqué los IDs exactos en los campos de citante de [R1](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv) (167 pares) y [R2](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl) (467 pares). No repetí ninguna consulta. Expreso la dirección como **citante → obra citada**, incluso cuando el archivo del índice pone primero a la semilla. Una referencia visible no implica conocer el total de citas entrantes ni la razón de la cita.

| Citante | Referencia confirmada a obra del corpus | Comprobación en los archivos |
| --- | --- | --- |
| W2213201536, Kozaki et al. | Loebe 2007, [bibliografía editorial, ref. 4](https://link.springer.com/chapter/10.1007/978-3-642-33876-2_21#Sec10). Coinciden autor, título y año; la página final difiere de la ficha de Loebe. No confundir con ref. 2, el trabajo de *qua-individuals* de Masolo. | Loebe: [R1 fila 42](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv#L42). No es un recibo con Kozaki como semilla. |
| W2019546779, Meertens et al. | Loebe 2007, [copia Twente, ref. 4, §I.B y adaptación explícita en fig. 4](https://ris.utwente.nl/ws/portalfiles/portal/5529644/towards.pdf). | Loebe: [R1 fila 63](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv#L63). |
| W2130485792, Guizzardi et al. | Steimann 2000, [edición Springer, ref. 10](https://link.springer.com/chapter/10.1007/978-3-540-25975-6_10); §1 de la copia maquetada agrupa refs. 10–12 al plantear el problema. Mantener las tres obras de Steimann distintas. | Steimann: [R2 p1:12](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L12). |
| W2171475148, Fukazawa et al. | Masolo et al. 2004, [edición Springer, ref. 4](https://link.springer.com/chapter/10.1007/11926078_58); se conserva como relación documental, no como cita devuelta. | R2 sí devuelve un par con **Steimann** [p1:89](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L89). Es otro destino, no respaldo del par a Masolo. No modifica el cero de la consulta a Masolo. |

**W4213032647 queda A por versión.** El [índice del libro de Wiley](https://onlinelibrary.wiley.com/doi/book/10.1002/9781119693123) acredita capítulo 4, pp. 103–140, y el [registro del capítulo](https://onlinelibrary.wiley.com/doi/10.1002/9781119693123.ch4) confirma DOI y permite consultar su bibliografía. Ahí figura Steimann 2000 (distinto de la referencia Steimann 2008); coincide con [R2 p4:37](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L337). El enlace editorial no entregó el cuerpo del capítulo. Ese par y los metadatos no acreditan la cardinalidad entre roles y jugadores ni permiten leer la ecuación 4.36. El artículo de Zhu y Zhou 2006 que la propia bibliografía lista es una obra distinta, no una sustitución de página o ecuación. Mantengo la distinción cualificación/rol del [cotejo de la copia atribuida en #213](https://github.com/xiidigital/PartyRole-Spec/pull/213) como propuesta no editorial y no cambio su estado.

Resultado de esta pasada focal: **cinco relaciones documentales verificadas, cuatro coinciden con R1/R2 y una es solo documental**. No se agrega una obra ni se sustituyen recibos entrantes, y el recuento histórico no cambia. No es un cribado exhaustivo de todas las referencias.

## Cotejo directo de Hulstijn: cualificación, vigencia y salida

20-12-2026, Ciudad de México. Cotejé [*Roles and Relationships*, edición Springer, §8.6, defs. 8.1–8.2 y tabla 8.3](https://link.springer.com/chapter/10.1007/978-981-96-5290-7_8), DOI `10.1007/978-981-96-5290-7_8`, W7138911676. La cualificación es una precondición de entrada, no prueba de que se tomó el rol. El ejercicio del rol es una relación indexada por tiempo; la salida, en este modelo, exige que las responsabilidades de logro se hayan cumplido o cancelado. El capítulo distingue responsabilidades de logro y de mantenimiento. No generalizo la regla a todos los estándares ni infiero que persisten responsabilidades después de salir, que hubo un acto real o que existe un mandato jurídico. §8.4 muestra que un mismo tipo nominal puede tener facultades distintas según la relación.

- **Hulstijn → Steimann 2000**: citado en §8.6 como antecedente de la representación formal de roles. El DOI citado coincide con SRC-0001; cruce por ID del citante y semilla: [R2, p5:42, línea 442](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L442). Es compatible con el cero de R3, que mide las **entrantes a Hulstijn**, no las referencias de Hulstijn.
- **Control de homónimo bibliográfico**: Boella et al. 2006, invocado en §§8.4 y 8.6, es [el artículo IAT de cuatro autores](https://doi.org/10.1109/IAT.2006.119), no el trabajo DALT de dos autores W1577370705. No imputo ese enlace a DALT ni lo cuento como recibo entrante de esa obra.

Mantengo el dictamen I de contraste y los conteos históricos. Esta pasada se acota a verificar las definiciones y el par citado; no añade obras, no completa toda la bibliografía ni satisface la ronda de parada E-05.

## E-CARGO: páginas exactas para cotejar la edición

20-12-2026, Ciudad de México. Para W4213032647, el [índice detallado de Wiley-VCH](https://www.wiley-vch.de/en/areas-interest/engineering/e-cargo-and-role-based-collaboration-978-1-119-69306-2) sitúa §4.3.2 en p. 129 y §4.3.3 en p. 130. El cotejo de editorial que falta queda acotado a **pp. 129–130**, sin presuponer que la numeración de las definiciones del borrador se conservó. El índice editorial pasa de §4.3.4 a trabajo relacionado y resumen (§§4.4–4.5); en la [copia de autor](https://www.researchgate.net/profile/Haibin-Zhu-2/publication/356393059_The_E-CARGO_Model/links/640de9f492cfd54f84f262e0/The-E-CARGO-Model.pdf) §4.4 es otra sección y desplaza ambos apartados. No son la misma manifestación.

En la capa de texto de la copia de autor, p. 18 impresa, §4.3.2, def. 4.36, el enunciado transfiere desde el rol origen al destino. La actualización del conjunto de roles actuales del agente resta el destino y luego vuelve a agregarlo. Las actualizaciones de los dos registros de agentes sí distinguen origen y destino. Registro la discrepancia literal sin enmendar la expresión ni atribuírsela a Wiley. Tampoco generalizo la cardinalidad del modelo a partir de este borrador. Mantengo **A por versión**; no tengo verificación visual de esa ecuación en la edición publicada.

## Weigand: referencias de posición y facultad

En la [copia editorial en Twente](https://ris.utwente.nl/ws/files/479471611/978-3-031-77908-4_17.pdf), W4404868183, §3.1, p. 285 impresa, refs. [15] y [21] aparecen en el pasaje que separa el tipo de posición de la posición de un agente concreto. Confirma el cotejo ya consignado en #222: el par hacia Toyoshima (SRC-0003) está en [R2, línea 463](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L463), p1:4; el par hacia Masolo (SRC-0002) consta en el texto pero no sustituye el cero histórico del proveedor.

En §2.1, p. 281, cotejé también los dos Griffo que utiliza el capítulo. [10] trata facultades jurídicas (W4386508424, DOI `10.1016/j.datak.2023.102219`); [11] trata dinámica contractual (W4364381933, DOI `10.3389/frai.2023.1042319`). Son obras candidatas ya identificadas en [R1, línea 104](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv#L104) y [línea 138](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv#L138). Esas filas tienen como destino otra semilla, no son recibos de los pares Weigand → Griffo. No se agrega ninguna obra al corpus, no se duplica el cotejo de #222 y no se altera la ronda E-05.

## SocialRbSC: vinculación, permiso técnico y transición

20-12-2026, Ciudad de México. Cotejé [la edición HTML de MDPI](https://www.mdpi.com/2674-113X/5/4/55), DOI `10.3390/software5040055`, W7241990778. En §5.7, P1 corresponde a registrar una vinculación activa; P2 comprueba que una función restringida tenga un llamante con el rol activo que exige; P3 y P4 condicionan la transición por el estado de partida y las precondiciones. **Vincular no implica invocar; poder invocar no acredita que ocurrió una transición.** La proposición se refiere a construcciones generadas desde una especificación bien formada. No prueba mandato jurídico ni acto externo; este cotejo es textual, no una nueva ejecución de las pruebas del artículo.

En §3.4 y ref. [24], SocialRbSC cita a Steimann 2000 al distinguir tres representaciones técnicas del rol. Identidad y dirección verificadas por ID y DOI en [R2, p5:53, línea 453](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L453). Es un par saliente de SocialRbSC; no cambia su respuesta entrante cero de R3.

Cotejé tres referencias próximas para evitar un cruce falso en el corpus: [2] es **powerJava SAC 2006**, no el artículo de 2007 W2133727307 usado como semilla R4; [7] remite al libro de Zhu, no individualiza su capítulo 4 W4213032647; [9] corresponde al metamodelo de Kühn et al. ya localizado en #229 (W1895539387), sin resolver su acceso a texto. Ninguna de estas referencias autoriza cambiar recuentos o decisiones previas.

## OntoUML 2: identidad del portador y categoría contextual

20-12-2026, Ciudad de México. Cotejé [la edición publicada de Guizzardi et al. (2021) depositada en Twente](https://ris.utwente.nl/ws/portalfiles/portal/359289440/1-s2.0-S0169023X21000185-main.pdf), W3161906559, DOI `10.1016/j.datak.2021.101891`, §4.1, pp. 10–11, figs. 7–8. Un `roleMixin` reúne portadores que no tienen por qué compartir criterio de identidad. En la fig. 7, la clasificación *Party* se aplica a participantes de un acuerdo que asumen un compromiso. En la fig. 8, `restrictedTo` acota la naturaleza de los portadores de otra categoría, *Involved Part*; no identifica portadores ni prueba asignación, representación o ejercicio. No convierto el significado local de *Party* en definición universal ni trato un activo asegurado como parte con facultades.

**Traslado propuesto a la matriz, no ensayo ejecutado:** si una persona y una organización aparecen como *cliente* en acuerdos diferentes, normalizo el tipo «cliente» sin fusionar las identidades ni borrar el acuerdo de cada registro. Una fuente que solo marque «cliente» no basta para poblar identificador, vigencia ni autoridad. Este control conceptual conserva una diferencia observable al comparar modelos: compartir la categoría no implica compartir identidad ni compromiso.

| Referencia saliente de W3161906559 | Alcance y evidencia |
| --- | --- |
| Steimann 2000, ref. [7] | Misma identidad y dirección que [R2 p1:17, línea 17](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L17). |
| Guizzardi et al. 2004, ref. [11] | Autorías, volumen, páginas y DOI `10.1007/978-3-540-25975-6_10` coinciden con W2130485792, el perfil UML previo ya cotejado en esta cola. Es arista documental hacia 2004; no individualiza un recibo de entrantes para esa obra. El trabajo ER 2002 de la ref. [14] es distinto. |

Mantengo I de contraste en la rama. No sumo obras ni cambio las 86 entradas ya archivadas para la semilla 2021 de R4: esas son citas **hacia** la obra, no las referencias registradas aquí.

## Grote: un perfil describe responsabilidades, no acredita un acto

20-12-2026, Ciudad de México. Cotejé [la tesis del repositorio de Paderborn](https://digital.ub.uni-paderborn.de/hs/download/pdf/8239121), W7134900205, DOI `10.17619/unipb/1-2520`. §4.2.2 (pp. 92–94 y fig. 4-2) usa el rol para vincular actor y tarea organizacional. El texto admite que una persona asuma varios roles y que varias personas desempeñen un rol; no convierto las marcas locales de la figura en una cardinalidad universal. En §5.2.1 (p. 134), el taller de la empresa A distingue responsabilidad de ejecución operativa y registra que sus perfiles no separaban con claridad pericia, potestad de decidir y autorización de actuar. El hallazgo es del taller, no una traza que identifique al ejecutor de un acto concreto. El par saliente Grote → Steimann, ya registrado en #222, se verifica en p. 68, clave `Ste00`, y en [R2 p5:40, línea 440](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L440). No se vuelve a contar.

### Criterio propuesto para comparar evidencia de parties y roles

Combino los cotejos anteriores en un control conceptual, **no ejecutado**. Para una misma tarea, cada fuente llena solo lo que demuestra; los campos no acreditados quedan sin valor.

| Fuente disponible | Conservar | No inferir |
| --- | --- | --- |
| Perfil de responsabilidad, como en Grote | Tipo, tareas previstas y facultades definidas por el perfil | Quién ocupó el rol, quién actuó, o qué facultad estaba vigente en el momento del acto |
| Registro de vinculación con ámbito, como en SocialRbSC o la relación temporal de Hulstijn | Portador, rol, contexto y vigencia cuando estén expresos en el registro | Que se invocó un método, se llevó a cabo una tarea o existe un mandato fuera del sistema |
| Traza de transición enlazada a un registro | Evento observado, estado anterior/posterior y actor si la traza lo identifica | Facultad jurídica: necesita su propia fuente, alcance y vigencia |

~~~mermaid
flowchart LR
  P[Perfil del rol] --> T[Tipo y responsabilidad esperada]
  V[Registro de vinculación] --> A[Asignación y contexto acreditados]
  E[Traza de transición] --> X[Ejercicio observado]
  M[Instrumento de autoridad] --> F[Facultad acreditada]
  T -. no demuestra .-> X
  A -. no demuestra .-> X
  X -. no acredita por sí solo .-> F
~~~

El contraste no introduce una obligación de instrumentación ni un nuevo criterio de inclusión. Mantengo la I de contraste de Grote y las cero entrantes de su respuesta R3.

## Toyoshima: especificación, posición y potencial de realización

20-12-2026, Ciudad de México. Cotejé dos inclusiones de contraste que no deben atribuirse al mismo documento:

| Obra | Aporte transferible y límite | Referencias corroboradas |
| --- | --- | --- |
| W4206325157, [FOIS 2021, DOI 10.3233/FAIA210371](https://journals.sagepub.com/doi/full/10.3233/FAIA210371); [copia del congreso](https://fois2021.inf.unibz.it/wp-content/uploads/2021/08/paper_23.pdf) | En §4.2, el marco propone interpretar ciertos potenciales en función de relaciones y del contexto externo a su portador. Mantiene abierta la explicación completa del papel institucional; no convierte todo rol ni un cargo vacante en una disposición ni deriva un nombramiento, acto o facultad. La copia del congreso anuncia publicación posterior; no supongo identidad binaria con la versión editorial de enero de 2022. | Loebe, ref. [46] (§4.2), [R1 línea 29](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv#L29); Toyoshima, *Roles and their three facets*, ref. [20] (§4.2), [R2 línea 461](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L461). Boella et al. 2007, ref. [44], es el texto de tres autores de *Applied Ontology*, no DALT 2006. |
| W3204449497, [ICBO 2019, CEUR-WS 2931, D.1–D.9](https://ceur-ws.org/Vol-2931/ICBO_2019_paper_16.pdf), sin DOI comprobado | §§III.C–D y cierre: distingue la especificación repetible, el lugar o posición y el potencial dependiente de un portador. La continuidad de una posición no prueba continuidad de su ocupante. El análisis proporciona distinciones de representación, no una prueba de ejercicio. | Steimann, ref. [2], [R2 línea 381](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L381); Loebe, ref. [10], [R1 línea 72](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r1-20261218/pares-semilla-citante.csv#L72). La ref. [12] remite a la comunicación de 2018 sobre las facetas, no al artículo de 2021 SRC-0003. La ref. [8] a Masolo 2004 se consigna como documental; no sustituye el cero histórico de consulta a esa semilla. |

**Traslado conceptual, no ensayo:** si un registro dice que «la dirección quedó vacante», puedo retener la posición y, si existe, la especificación del rol. No debo arrastrar la identidad del último titular, su facultad ni un hecho de ejercicio al período vacío. El contraste se limita a esos mecanismos formales y deja fuera tratamientos que no aportan al problema de parties y roles. Mantengo 14 y 1 citas entrantes de R4 para las respectivas semillas; las referencias salientes aquí cotejadas no son consultas nuevas ni una ronda de parada.

## powerJava: recuperar una instancia no acredita que siga vigente

20-12-2026, Ciudad de México. Cotejé W2133727307 en [JOT 6(2), *Interaction between Objects in powerJava*](https://www.jot.fm/issues/issue_2007_02/article1.pdf), DOI `10.5381/jot.2007.6.2.a1`. §§3–4 distinguen requisito de tipo, instancia de rol en una institución concreta, recuperación de esa instancia y la invocación que modifica el estado. En §3, pp. 15–16 (PDF pp. 11–12), incluso una referencia retenida a una instancia que el jugador dejó no autoriza una nueva invocación. La solución es local al lenguaje; no acredita una política de revocación interoperable ni una facultad jurídica.

**Control propuesto, no ejecutado:** conservar tres entradas distintas: portador, contexto e instancia. Si se retira el rol en el contexto X pero se mantiene en Y, la referencia histórica en X no prueba autorización actual ni acto posterior. El vínculo distinto en Y no subsana esa ausencia. La prueba debe distinguir consulta del registro, verificación de vigencia e invocación documentada. No generalizo un mecanismo de implementación de Java como requisito universal.

En §5, Steimann 2000 [40] coincide por título, revista, volumen y año con [R2 p1:48, línea 48](https://github.com/xiidigital/PartyRole-Spec/blob/8c9785b2907fdf7841b778afcf1a26d377f60db0/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r2-20261218/citing_pairs.jsonl#L48); la paginación final del listado JOT difiere de la ficha, y [41] es otro texto de Steimann y Mayer. Masolo 2004 [29] es una cita documental, no una modificación del cero entrante histórico para Masolo. No sustituyo la referencia [28] a otra obra de Loebe por el Loebe 2007 de R1. El [artículo SAC 2006](https://icr.uni.lu/leonvandertorre/papers/sac06.pdf) de los mismos autores es otro registro; su cita [18] a Steimann no se transfiere al JOT como otra arista. Mantengo las 53 filas de la semilla JOT en R4 y el dictamen de contraste; no son nuevas consultas.

## Conciliación reproducible de entrantes para las 13 I del borrador

20-12-2026, Ciudad de México · [revisión de entrada `75aabd5`](https://github.com/xiidigital/PartyRole-Spec/commit/75aabd5da9f6c8b9eab9928c91e7d23b2a82e27f). Crucé las 13 filas I agregadas el 20-12 de `piloto.csv`, los 634 pares históricos R1/R2 (anclados en main `8c9785b2`) y los nueve recibos R3/R4 de esta rama. La unidad de trabajo es el ID de la obra exacta; la presencia como **citante** no reemplaza una consulta como **semilla**. Masolo tiene recibo cero de R2; por eso las siete semillas históricas generan pares para solo seis.

| Obra I en la rama | Recibo como semilla | Apariciones como citante en R1/R2 |
| --- | --- | ---: |
| W7138911676 | [R3: 0](../citas-entrantes-r3-20261220/datos/W7138911676-p1.json) | 1 |
| W4404868183 | [R3: 2](../citas-entrantes-r3-20261220/datos/W4404868183-p1.json) | 1 |
| W7241990778 | [R3: 0](../citas-entrantes-r3-20261220/datos/W7241990778-p1.json) | 1 |
| W7134900205 | [R3: 0](../citas-entrantes-r3-20261220/datos/W7134900205-p1.json) | 1 |
| W4206325157 | [R4: 14](../citas-entrantes-r4-20261220/datos/W4206325157-p1.json) | 2 |
| W3161906559 | [R4: 86](../citas-entrantes-r4-20261220/datos/W3161906559-p1.json) | 1 |
| W2133727307 | [R4: 53](../citas-entrantes-r4-20261220/datos/W2133727307-p1.json) | 2 |
| W3204449497 | [R4: 1](../citas-entrantes-r4-20261220/datos/W3204449497-p1.json) | 2 |
| W1577370705 | No consta en R1–R4 | 1 |
| W2213201536 | No consta en R1–R4 | 1 |
| W2019546779 | No consta en R1–R4 | 1 |
| W2130485792 | No consta en R1–R4 | 1 |
| W2171475148 | No consta en R1–R4 | 1 |

**Resultado.** Ocho I tienen recibo (tres ceros confirmados) y cinco no. Los ocho recibos reúnen 156 pares y 155 IDs de citantes; 44 pares (44 IDs) coinciden con citantes históricos de R1/R2. Son 112 pares y 111 IDs sin coincidencia histórica por ID, **no** 111 nuevas inclusiones. Ninguno de esos 156 pares tiene como citante otro de los 13 I de esta cohorte. La novena respuesta HTTP 200, de Gu et al., corresponde a un comparador contextual y no subsana un faltante. El corte histórico de citas y las decisiones se conservan. Falta completar selección general, cotejo saliente y la ronda E-05; las cinco consultas faltantes de esta cohorte no representan por sí solas todo el trabajo pendiente.

**Reproducción.** Ejecuté dos veces la función de abajo con los mismos archivos obtenidos del repositorio y obtuve el mismo JSON. Tres controles de una copia en memoria (omitir un recibo, marcar continuación en una página agotada, duplicar una fila) fueron rechazados. No ejecuté consultas ni escribí resultados sobre los recibos. Para reproducir en Node.js, desde la raíz de la revisión indicada, guarda el bloque como `/tmp/verificar-citas-cohorte.mjs` y ejecuta `node /tmp/verificar-citas-cohorte.mjs`. Si usas la rama posterior, los insumos no cambian al incorporar esta adenda.

```js
import {readFileSync} from "node:fs";
const root="registro-investigacion/replicacion/fase-1-roles/";
const read=path=>readFileSync(path,"utf8");
function verify(csv,r1,r2,receipts){
 const ids=csv.trimEnd().split("\n").filter(l=>/^2026-12-20,[^,]*,W\d+,P,(?:"(?:[^"]|"")*"|[^,]*),I,/.test(l)).map(l=>l.split(",")[2]);
 if(ids.length!==13||new Set(ids).size!==13)throw Error("cohorte");
 const historical=r1.trimEnd().split("\n").slice(1).map(l=>l.split(",").slice(0,2));
 historical.push(...r2.trimEnd().split("\n").map(l=>{let x=JSON.parse(l);return [x.seed_id,x.citing_work.openalex_id]}));
 if(historical.length!==634||new Set(historical.map(z=>z.join(":"))).size!==634||new Set(historical.map(z=>z[0])).size!==6||ids.some(id=>historical.some(z=>z[0]===id)))throw Error("R1/R2");
 const pairs=[],pools=new Set(historical.map(z=>z[1])),coverage=new Map();
 for(const x of receipts){
  if(coverage.has(x.seed_id)||x.http_status!==200||x.error!==null||x.page!==1||x.has_more!==false||x.filter!==`cites:${x.seed_id},to_publication_date:2026-12-12`||x.returned_rows!==x.results.length||x.declared_total!==x.results.length)throw Error("recibo "+x.seed_id);
  coverage.set(x.seed_id,x.results.length);
  if(ids.includes(x.seed_id))for(const v of x.results)pairs.push([x.seed_id,v.citing_openalex_id]);
 }
 if(coverage.size!==9||coverage.get("W2998269553")!==0||ids.includes("W2998269553")||pairs.some(z=>!/^W\d+$/.test(z[1]))||new Set(pairs.map(z=>z.join(":"))).size!==pairs.length)throw Error("pares");
 const missing=ids.filter(id=>!coverage.has(id)), hits=pairs.filter(z=>pools.has(z[1]));
 return {coverage:ids.map(id=>[id,coverage.get(id)??null,historical.filter(z=>z[1]===id).length]),missing,pairs:pairs.length,unique:new Set(pairs.map(z=>z[1])).size,overlapHistoricalPairs:hits.length,overlapHistoricalIDs:new Set(hits.map(z=>z[1])).size,inCohortPairs:pairs.filter(z=>ids.includes(z[1])).length};
}
const seeds=[["r3","W7138911676"],["r3","W4404868183"],["r3","W7241990778"],["r3","W7134900205"],["r4","W4206325157"],["r4","W3161906559"],["r4","W2133727307"],["r4","W3204449497"],["r4","W2998269553"]];
const files=[
  read("registro-investigacion/piloto.csv"),
  read(root+"citas-entrantes-r1-20261218/pares-semilla-citante.csv"),
  read(root+"citas-entrantes-r2-20261218/citing_pairs.jsonl"),
  seeds.map(([r,id])=>JSON.parse(read(root+"citas-entrantes-"+r+"-20261220/datos/"+id+"-p1.json")))
];
const result=JSON.stringify(verify(...files));
if(result!==JSON.stringify(verify(...files)))throw Error("réplica");
const defects=[r=>r.pop(),r=>r[0].has_more=true,r=>r[1].results.push(r[1].results[0])];
for(const defect of defects){
  const copy=JSON.parse(JSON.stringify(files[3]));
  defect(copy);
  let rejected=false;
  try{verify(...files.slice(0,3),copy)}catch{rejected=true}
  if(!rejected)throw Error("control negativo aceptado");
}
console.log(result);
```

## Registro aditivo de seis expedientes R4

20-12-2026, Ciudad de México. Apliqué las [razones de segunda etapa de #222](https://github.com/xiidigital/PartyRole-Spec/blob/13f64331ee7a175826d56d1c96aa3e0cd6133464/registro-investigacion/replicacion/fase-1-roles/conciliacion-dudosos-r4-20261220.md) al [instrumento de esta rama](https://github.com/xiidigital/PartyRole-Spec/commit/50e65b0d8f34062376859e2d8905cf8bf2c6b692). Los seis IDs y DOI coincidieron entre el cribado histórico R4 y la relectura aditiva; no constaban en `piloto.csv` de main, #222 o #240 antes de escribir. Cotejé los 634 pares R1/R2 y la lista de semillas R3/R4: no consta recibo entrante para estas seis obras. Todas sí constan como **citantes** de W3161906559 (Guizzardi et al. 2021) en R4. Ese vínculo se mantiene como arista indexada; no cuento una búsqueda para la obra citante ni infiero que su bibliografía fue revisada por haberse recuperado el par.

| ID | DOI normalizado | R4: posición en p1 de W3161906559 | Decisión de etapa 2 |
| --- | --- | ---: | --- |
| W4387492937 | `10.1016/j.is.2023.102293` | 10 | I de contraste en el borrador |
| W4400020954 | `10.1016/j.datak.2024.102325` | 2 | I de contraste en el borrador |
| W4385073874 | `10.1007/s10270-023-01115-3` | 5 | I de contraste en el borrador |
| W4311858218 | `10.3389/fcomp.2022.1020168` | 53 | I de contraste en el borrador |
| W4405376743 | `10.3233/faia241289` | 26 | I de contraste en el borrador |
| W4417469616 | `10.1007/978-3-032-28117-3_20` | 6 | A: cotejo del capítulo publicado pendiente |

Las cinco I tienen texto publicado y un pasaje que permite extraer un mecanismo técnico acotado. Para Hooshyar mantengo el contraste provisional basado en la prepublicación y no extiendo su pasaje al capítulo editorial sin cotejo; no sumo una segunda obra por el DOI de arXiv. Las ocho fuentes de control de esa tanda no se transforman en I por esta operación.

El subgrupo original de 15 y su verificador se refieren **solo** a la revisión fijada en la sección anterior: se deben reproducir allí, no usar su salida como recuento de toda la rama posterior. Considerando ambos subgrupos sin duplicarlos, ahora hay **18 I de contraste en #240; ocho con recibo guardado y diez sin recibo**, además de las dos reservas A (E-CARGO y Hooshyar) de estos subgrupos. No son cifras del corpus final ni de main. Conservo histórico R4, no consulté proveedores y la parada E-05 no se ha demostrado.

## Corroboración documental de las seis aristas hacia Guizzardi 2021

20-12-2026, Ciudad de México. Cotejé las seis posiciones archivadas en el [recibo W3161906559 p1](https://github.com/xiidigital/PartyRole-Spec/blob/cf0971f947874b100f8f1a30a998926218d27247/registro-investigacion/replicacion/fase-1-roles/citas-entrantes-r4-20261220/datos/W3161906559-p1.json). Destino común: W3161906559, *Types and taxonomic structures in conceptual modeling*, DOI `10.1016/j.datak.2021.101891`. Las referencias se cotejan por título, autores, año y número de artículo; cuando la fuente lo imprime, también por DOI. No cuento una cita hacia otro trabajo de la misma autoría como coincidencia.

| Citante y ordinal | Resultado en la manifestación comprobada |
| --- | --- |
| W4400020954 · 2 | **Arista indexada no corroborada en la edición consultada.** En la [versión publicada de *Explanation, semantics, and ontology*](https://ris.utwente.nl/ws/portalfiles/portal/466045729/1-s2.0-S0169023X24000491-main.pdf) no localicé el título ni el número 101891 en la bibliografía. Las refs. [11] (ER 2019, relaciones) y [27] (UFO 2022) son otras obras. Mantengo el par tal como lo entregó el índice sin imputarle una causa ni alterar la I, que se sostiene por sus propios pasajes. |
| W4385073874 · 5 | **Corroborada.** [Versión editorial en Twente](https://ris.utwente.nl/ws/portalfiles/portal/344600403/s10270-023-01115-3.pdf), ref. [31], citada en el cuerpo al enunciar la teoría de tipos. |
| W4417469616 · 6 | **Corroborada por dos vías, una sola arista.** [Springer: referencia 27](https://link.springer.com/chapter/10.1007/978-3-032-28117-3_20#references); [preprint v2, §5, referencia 29](https://arxiv.org/html/2512.14425v2#S5), en el pasaje que distingue clase con criterio de identidad de clasificación condicional. |
| W4387492937 · 10 | **Corroborada.** [Versión publicada de Derave et al.](https://ris.utwente.nl/ws/portalfiles/portal/361778411/1-s2.0-S0306437923001291-main.pdf#page=1), ref. [25], citada en el cuerpo al distinguir clases rígidas y antirrígidas. |
| W4405376743 · 26 | **Corroborada.** [Core-O, edición en Twente](https://ris.utwente.nl/ws/portalfiles/portal/480982690/FAIA-394-FAIA241289.pdf), ref. [28] de la bibliografía. |
| W4311858218 · 53 | **Corroborada.** [Edición Frontiers](https://www.frontiersin.org/articles/10.3389/fcomp.2022.1020168/full), *References*, Guizzardi et al. 2021, confirma el DOI literal. No confundir con el capítulo ER 2018. |

**Reserva de Hooshyar acotada.** La [nota 4 y ref. 33 de Springer](https://link.springer.com/chapter/10.1007/978-3-032-28117-3_20#notes) vinculan explícitamente el preprint al desarrollo extendido del ejemplo Northwind. Fijo [arXiv v2, 23-03-2026](https://arxiv.org/html/2512.14425v2), no el depósito rotulado v1 de Twente. En v2 §6.2, figs. 6–7, el evento de asignación y la relación de supervisión creada tienen identidades distintas; el vínculo admite contexto e intervalo propios. Esto no da por demostrado un acto de supervisión o autoridad. Están acreditados el vínculo editorial y la referencia; no he verificado en las pp. 348–365 del capítulo cerrado la literalidad del pasaje ni de las figuras. Por eso la A de texto exacto sigue, ya no por duda sobre si las dos manifestaciones están relacionadas.

Resultado: cinco pares corroborados y uno indexado sin corroboración en la versión consultada. Todos se conservan en su posición original; no se añaden pares ni se alteran los recibos de las 18 I en borrador.

## Estado vigente de selección y cobertura al corte de #240

Al corte `ad44347`, la cola inicial de 15 queda en **13 I de contraste, un comparador contextual fuera de inclusión directa (W2998269553) y E-CARGO (W4213032647) en A por versión**. Las secciones anteriores preservan los cortes previos de 9 I y luego 13 I; los cuatro casos de texto que entonces estaban pendientes ya se cotejaron en las secciones posteriores. Hooshyar (W4417469616) conserva su reserva A separada.

En el piloto completo hay **30 IDs I únicos: los siete I de `main` sin cambios y 23 nuevas I**. De las 23, trece pertenecen a la cola inicial de 15 y diez son comparadores añadidos en las adjudicaciones R4 posteriores. Cada I tiene un motivo de etapa 2 con localizador; la reserva A de Hooshyar y el estado A de E-CARGO no se cuentan como I. El verificador actualizado comprueba ambas capas sin usar las 23 altas para alterar el corte histórico de la cohorte inicial.

La [adjudicación de cobertura E-05](https://github.com/xiidigital/PartyRole-Spec/commit/a751aed194b8df0ca2160b0c538bfe45f63cd27f) conserva Crossref-03 p2 en **7/100 P históricos** y **11/100 solo como sensibilidad**. Las 300 filas excedentes de p3–p5 siguen fuera de las 2.241 apariciones operativas; no queda por decidir qué filas pertenecen al corte de cobertura. Para terminar fase 1 todavía faltan la selección de las obras pendientes, los cotejos salientes y una ronda entrante de citas completa. Este corte no cierra la fase.
