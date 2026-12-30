# E-05 · Lote de manifestaciones leídas y decisiones parciales

Estado: propuesta no integrada. Base exacta: 58914a5579c52c296058e235e3d99fda1e71f4d9. Issue rector: #131.

## Alcance

Este lote retoma las 13 propuestas I que #470 dejó en P después de separar las tres manifestaciones ya propuestas en #471 (W7150830168, W4380086090 y W4406802503). Propone 12 I parciales de etapa 2 y una E2 de etapa 2 para W2726351085. Mantiene P de etapa 1 en las 13 filas; no crea identidades ni reabre rutas.

La evidencia textual y los dos cotejos de las 12 propuestas I constan en los comentarios 8206666652 y 8207152245 de #131. Se reutilizan esas lecturas y localizadores; este cambio no vuelve a descargar ni a abrir originales. Para JADEL, la lectura inicial y delimitación de §II están en 8206016442. El encargo vigente informa que la segunda lectura ya se envió; no se reconstruye su contenido ni se extiende el alcance más allá del artículo.

## Decisiones

- I parcial de etapa 2 (12): W1816593978, W4309648030, W2271630994, W7235830506, W2810426850, W2928296830, W136459803, W2298390610, W2939138998, W4396628904, W27809497 y SRC-S-1083.
- E2 de etapa 2 (1): W2726351085. La disposición se limita al artículo JADEL de 2017: §II, p. 56, declara fuera de alcance la formalización de protocolos de interacción; los roles aparecen como trabajo relacionado. No se excluye JADEL como familia ni se afirma que otras obras carezcan de mecanismos.
- P conservada (1 de las 13 I previas): W7148305360. El DOI de índice 10.55917/2151-6014.1808 y el impreso 10.31979/2151-6014(2025).160208 no tienen cruce de manifestación/versiones acreditado.
- P fuera del grupo, revisadas sin reabrir acceso: W41333509 y W7143260395. En los registros disponibles solo constan pasajes indexados, sin cotejo del texto exacto y segunda lectura trazables. No se reintentan sus rutas.

propuestas.csv registra la versión escogida, localizadores y límites. pendientes.csv conserva los tres casos P con su motivo.

## Acceso y derechos

El lote no incorpora PDF, fragmentos ni imágenes. Cita URLs, metadatos, versiones y localizadores documentados antes. Hay manuscritos de autor, tesis e informes con derechos reservados o redistribución no establecida. La falta de licencia abierta no invalida una lectura previa; tampoco se infiere licencia, copia local o custodia privada. SRC-S-1083 se identifica como versión de autor CJE PPV; el manuscrito aceptado de Semantic Scholar es otra manifestación y no se presume equivalente. En W2928296830, CC0 de la cubierta no se extiende al texto.

## Verificación

Desde la raíz:

    python3 registro-investigacion/replicacion/fase-1-roles/e05-i-parciales-manifestaciones-20261230/verificar.py --repo . --pruebas
    cd registro-investigacion/replicacion/fase-1-roles/e05-i-parciales-manifestaciones-20261230 && sha256sum -c SHA256SUMS

El verificador coteja base y objetos Git, saldo fijo, trece registros, P conservada en etapa 1, destinos de etapa 2, IDs nuevos y metadatos RAW archivados. No verifica por sí solo el contenido original, la independencia de lectores, la licencia ni equivalencia entre versiones; esos fundamentos se documentan con localizadores y comentarios.

## Proyección y orden

Si se integrara solo sobre esta base: 828/2.346 (295 I, 492 E1, 31 E2 y 10 D), 1.518 P/A (1.507 P y 11 A), 326 I globales, 911 filas de piloto y 443 fuentes. Es proyección de esta propuesta, no suma de #468–#471. Main permanece en el corte 815/2.346 hasta una integración legítima.

El lote comparte archivos de maestros con PR abiertos #460–#471. Debe conciliarse con el main real después de las revisiones y en el orden que corresponda. No se declara aprobación, integración, saturación ni cierre de Fase 1.
