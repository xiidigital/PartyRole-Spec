# E-05 · Lote de manifestaciones leídas y decisiones parciales

Estado: propuesta no integrada. El árbol histórico de referencia 31e42d31137659ed69ba8b4b0c417bbde2837cb6 pertenece al commit 2f55727eaaf86369e6e2196639d0d734f588a032; se conserva solo como antecedente y no es el predecesor de este candidato. El predecesor acumulado local #471 reencadenado es d29ae03386133557f54fc5025a021b63a61334d7 (árbol 467531505f442c3332283e3fbc2e63704ec1dcae). El head público vigente de #471 es d74937254d54f1b7a97bd60eef6599cb9d9fff20, ancestro del head público de #472 881e4ff544b999d239bc3355c406f63380ae20fd; el candidato local #471 d29ae… todavía no es ancestro de ese head público. El merge local #472 001f6726244e73204772cb11a9ca48808517f84b tiene como primer padre el candidato local #471 y como segundo padre el head publicado #472. El merge anterior 2353be195328be5fddd949039eb90e43dc1e10f5 se conserva como historia del head publicado, no se usa como candidato vigente. Issue rector: #131.

## Alcance

Este lote retoma las 13 propuestas I que #470 dejó en P después de separar las tres manifestaciones ya propuestas en #471 (W7150830168, W4380086090 y W4406802503). Propone 13 I parciales de etapa 2 y una E2 de etapa 2 para W2726351085. Mantiene P de etapa 1 en las 14 filas; no crea identidades ni reabre rutas.

La evidencia textual y los dos cotejos de las 13 propuestas I constan en los comentarios 8206666652 y 8207152245 de #131. Para W7148305360, el encargo del 30-12-2026 aporta el cruce bibliográfico SJSU/CPWP descrito en manifest.json: el título, autor, revista, volumen/número, año y páginas coinciden con la copia FBK ya cotejada; el DOI recomendado y el impreso quedan separados. No se afirma equivalencia binaria, no se resuelve el DOI impreso y no se atribuye licencia. Para JADEL, la primera lectura está en [131#issuecomment-8206016442](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8206016442) y el segundo cotejo independiente del ejemplar exacto se publicó en [131#issuecomment-8210844595](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8210844595). El paquete conserva sus anclas (§II p. 56, figs. 7–8 p. 59, reglas 10–16 y §V), sin generalizar el resultado a JADEL como familia.

## Decisiones

- I parcial de etapa 2 (13): W1816593978, W4309648030, W2271630994, W7235830506, W2810426850, W2928296830, W136459803, W2298390610, W2939138998, W4396628904, W27809497, SRC-S-1083 y W7148305360.
- E2 de etapa 2 (1): W2726351085. La disposición se limita al artículo JADEL de 2017: §II, p. 56, declara fuera de alcance la formalización de protocolos de interacción; figs. 7–8, reglas 10–16, modelan recepción, filtrado y conducta que activan un objeto Behaviour, y §V mapea JADEL a Java/JADE; los roles aparecen como trabajo relacionado. No se excluye JADEL como familia ni se afirma que otras obras carezcan de mecanismos.
- P fuera del grupo, revisadas sin reabrir acceso: W41333509 y W7143260395. En los registros disponibles solo constan pasajes indexados, sin cotejo del texto exacto y segunda lectura trazables. No se reintentan sus rutas.

propuestas.csv registra la versión escogida, localizadores y límites. pendientes.csv conserva dos casos P externos al grupo, con sus motivos.

## Acceso y derechos

El lote no incorpora PDF, fragmentos ni imágenes. Cita URLs, metadatos, versiones y localizadores documentados antes. Hay manuscritos de autor, tesis e informes con derechos reservados o redistribución no establecida. La falta de licencia abierta no invalida una lectura previa; tampoco se infiere licencia, copia local o custodia privada. SRC-S-1083 se identifica como versión de autor CJE PPV; el manuscrito aceptado de Semantic Scholar es otra manifestación y no se presume equivalente. En W2928296830, CC0 de la cubierta no se extiende al texto. W2810426850 usa una copia autorial de 25 páginas, no la VOR ni el communiqué v12; el registro editorial se cita solo para identificar la obra.

## Verificación

Desde la raíz:

    python3 registro-investigacion/replicacion/fase-1-roles/e05-i-parciales-manifestaciones-20261230/verificar.py --repo . --pruebas
    cd registro-investigacion/replicacion/fase-1-roles/e05-i-parciales-manifestaciones-20261230 && sha256sum -c SHA256SUMS

El verificador fija por separado los heads publicados, el predecesor local real y el merge local candidato. Comprueba el orden exacto de sus dos padres, el árbol de cada commit y que los tres masters actuales coincidan byte a byte con el árbol candidato. Compara piloto y catálogo contra el predecesor real: permite exactamente las catorce identidades y las catorce fuentes de manifest.json, y rechaza filas borradas o modificadas. Conserva además el cotejo histórico del commit base y sus objetos Git, saldo fijo, catorce registros, P de etapa 1, destinos de etapa 2, metadatos RAW y estructura BibTeX SRC0457–SRC0470. Comprueba el SHA-256 de `02-bibliografia/referencias.bib`; SRC0457 debe cerrar, las trece cabeceras SRC0458–SRC0470 deben abrir correctamente y SRC0462 debe declarar Applied Ontology 13(3), 181–200. No verifica por sí solo el contenido original, la independencia de lectores, la licencia ni equivalencia entre versiones; esos fundamentos se documentan con localizadores y comentarios. Once controles negativos rechazan mutaciones de etapa, mapeo, DOI, revista, cabecera y cierre BibTeX.

## Proyección y orden

Proyección acumulada condicionada tras #472: 860/2.346 (301 I, 501 E1, 43 E2 y 15 D), 1.486 P/A (1.475 P y 11 A), 332 I globales, 944 filas de piloto y 452 fuentes. Main permanece en 815/2.346 hasta integraciones legítimas; estas cifras no son el estado integrado.

El head público vigente de #472 881e4ff544b999d239bc3355c406f63380ae20fd desciende del merge histórico 2353be195328be5fddd949039eb90e43dc1e10f5. El candidato local 001f6726244e73204772cb11a9ca48808517f84b conserva como padres exactos el #471 reencadenado d29ae03386133557f54fc5025a021b63a61334d7 y el head público #472 881e4ff544b999d239bc3355c406f63380ae20fd, en ese orden. El head público #471 d74937254d54f1b7a97bd60eef6599cb9d9fff20 ya es ancestro del head público #472; el nuevo candidato local #471 no lo es, y se incorpora por el primer padre del merge local. No se declara aprobación, integración, saturación ni cierre de Fase 1.


## Recibo de revisión

`resultado-historico-antes-de-5117332177.json` conserva el recibo anterior, con 8 controles y hashes que ya no corresponden al verificador vigente. `resultado.json` se regenera desde la corrida actual del verificador; el hash activo y el conteo vigente se registran en `manifest.json`.
