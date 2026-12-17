# Bitácora de recuperación por procedencia

## 2026-12-17 · PR-10 · issue #165

El punto de partida es el caso C1 sintético ya integrado en PR #160. Se cotejó el objeto de entrada vigente en main (`registro-investigacion/replicacion/29-partyrole-traduccion-direccional/entrada.json`, blob `cec232cced70c8a5982df9f522522e09e8b24524`): mantiene exactamente `PR-A`, `PR-B`, la emisión `2026-06-15` y el fragmento `AccountingSupplierParty`. El ensayo no modifica esa fuente de datos ni su proyección.

Se añadió una tabla externa sintética y versionada para contrastar tres consultas: clave exacta compuesta por documento, ruta y huella del fragmento; solo el mensaje; y una clave ambigua de parte + etiqueta. El resultado positivo recupera solo el conjunto que la tabla declara asociado (`PR-A`, `PR-B`). No identifica cuál asignación participó, ni prueba vigencia efectiva, ejercicio, autoridad o mandato. La ausencia de correspondencia en los casos negativos tampoco demuestra inexistencia de asignaciones.

**Reproducción:** `python3 verificar.py entrada.json` se ejecutó dos veces en este bloque. Las salidas coincidieron entre sí y con `traza-1.json`/`traza-2.json`; las huellas listadas en `SHA256SUMS` pasaron. El verificador usa Python estándar y no consulta red ni servicios externos.

**Diferencia documental:** #95 comprobó pérdida de capacidad de distinguir ciertas consultas cuando se omite procedencia; #160 demuestra la proyección muchos-a-uno; este paquete prueba el conjunto recuperable solo bajo una correspondencia exacta, y la ambigüedad cuando la clave no es única. No se amplían los hallazgos de #158 ni se atribuye esta tabla a UBL, TMF669, ORG o ARTS.

Issue: https://github.com/xiidigital/PartyRole-Spec/issues/165 · Coordinación: https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-7798396456.

## Adenda de revisión · 2026-12-17

La revisión automática de PR #166 señaló que el issue y paquete carecían de referencias en STATUS e índice. Se añadieron enlaces aditivos únicamente a la fila PR-10 de `STATUS.md` y `incidencias/indice.md`; no se reescribió la bitácora general ni otras filas. La coordinación inicial en #76 pospuso esta integración mientras se revisaban PRs concurrentes. La comparación posterior de sus deltas comprobó que no dependen del contenido del paquete: #139/#140 cambian PR-12/13/14, #148 agrega S-0273, #152 agrega S-0274 y #155 agrega S-0269. La fila PR-10 queda protegida al reconciliar esos registros. Esta nota conserva la secuencia de decisiones sin afirmar que #166 ya se fusionó. El fixture conserva sus tres casos y el control M1 separado.

## Ajustes de revisión · 2026-12-17

Se corrigió la frase inicial del README: el paquete no cambia la matriz y añade referencias a STATUS e índice. Se fortaleció N1 inspeccionando el fragmento XML con `xml.etree.ElementTree`: se derivan el ID documental, la función `AccountingSupplierParty`, el ID de parte y los valores `cbc:ID`, y se confirma que los IDs fuente `PR-A`/`PR-B` no están en el XML parseado ni en sus valores/atributos. Esto solo inspecciona XML sintáctico, no valida XSD.

Se agregó M1 como control metamórfico separado: sustituye `P-17` por `P-18` en una copia parseable del fragmento, mantiene sin cambios la tabla y verifica que su clave SHA-256 exacta ya no encuentra la fila. SHA-256 se usa como huella de bytes; la prueba no afirma equivalencia XML. La entrada C1 original no se modifica.
