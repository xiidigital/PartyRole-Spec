# E-05 · Lote de manifestaciones leídas y decisiones parciales

Estado: propuesta no integrada. El árbol histórico de referencia `31e42d31137659ed69ba8b4b0c417bbde2837cb6` pertenece al commit `2f55727eaaf86369e6e2196639d0d734f588a032`, segundo padre del head publicado de #472 `c31f06f7b59e9d8eb5f302e6aca4cc3d85dce4d3`; se conserva para reproducir el expediente, pero no es el predecesor local real de la cadena. El predecesor local real es el merge #471 `d74937254d54f1b7a97bd60eef6599cb9d9fff20` (árbol `3488eeedc9678117e57684b467f5a44bd78007c8`). El merge #472 `2353be195328be5fddd949039eb90e43dc1e10f5` (árbol `be844c09651955753696a03885cf14f9f246fd5a`) tiene como padres ese #471 local y el head publicado de #472, en ese orden. El head publicado original de #472 no tiene el head publicado de #471 como ancestro. La ascendencia doble es exclusiva del candidato local y no se atribuye a la historia publicada de #472. Issue rector: #131.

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

El head remoto de este PR tiene como padres `a62217389274f26bce6d695f5beef7e2bd0f0421` y `2f55727eaaf86369e6e2196639d0d734f588a032`. El merge local documentado tiene como primer padre el candidato acumulado corregido #471 y como segundo padre el head publicado de #472; ambos heads remotos siguen intactos y son ancestros verificables. No se declara aprobación, integración, saturación ni cierre de Fase 1.
