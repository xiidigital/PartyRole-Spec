# E-05: 24 exclusiones E1 de etapa 1 con resúmenes raw versionados

Este lote formaliza 24 identidades MATRIZ que el piloto base de `main` mantenía en P. La evidencia usada es exclusivamente el resumen completo conservado en la captura OpenAlex que ya está versionada, no una lectura de texto completo. Dos revisiones independientes ratificaron las decisiones: 21 claves W en [#131, comentario 8077959048](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077959048) y tres claves históricas SRC-S en [#131, comentario 8077972035](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8077972035).

La tabla `decisiones.csv` conserva identidad del saldo, ID OpenAlex, DOI, archivo raw, índice base cero y una razón individual basada en el objeto descrito por el resumen. `construir.py` comprueba la identidad/DOI y reconstruye el resumen desde `abstract_inverted_index`, coteja el saldo MATRIZ/P y el estado pendiente, confirma que ninguna clave ya tenga fila definitiva ni figure en las revisiones de exclusiones/inclusiones de #247, y anexa 24 filas E1 al piloto sin reescribir el prefijo histórico. Para las tres identidades `SRC-S-*`, la clave del piloto sigue siendo la clave histórica SRC-S; el W solo identifica la ficha raw relacionada.

Se preservan como P las cinco propuestas que la revisión independiente consideró potencialmente pertinentes o ambiguas: W4387007153, W4387776124, W7239510002, W2303689427 y W2939138998. No se agregan fuentes a `02-bibliografia/fuentes.csv`, no se promueve ninguna fila a E2/I y no se hacen afirmaciones sobre el cuerpo de los artículos. Las decisiones E1 se limitan a la etapa 1 del protocolo E-05.

## Reproducción y controles

Desde la raíz del repositorio, con Python 3:

```bash
python3 registro-investigacion/replicacion/fase-1-roles/e05-e1-raw-24-20261225/construir.py
python3 registro-investigacion/replicacion/fase-1-roles/e05-e1-raw-24-20261225/verificar.py
sha256sum -c registro-investigacion/replicacion/fase-1-roles/e05-e1-raw-24-20261225/SHA256SUMS
git diff --check
```

El verificador exige el corte base fijado `2344b27ecc1fef6fa880806d3d183e95458b6aa2`, 676 filas originales idénticas por bytes y 24 altas exactas (700 filas candidatas). También controla 171 I preservadas, no duplicación por clave/DOI, las referencias raw e índices exactos, y 11 negativos: omisión, duplicación, alta ajena, tres sustituciones SRC-S→W, cambio de categoría, promoción a I sin texto, DOI sustituido e índice raw desplazado. El manifiesto y `SHA256SUMS` fijan el piloto candidato y cada raw usado. Los negativos de sustitución SRC-S→W y de cambio de etapa preservan literalmente las 676 filas históricas antes de mutar solo el sufijo nuevo; cada control comprueba además el motivo específico de rechazo, por lo que no puede pasar por un prefijo roto ni por una excepción ajena al cambio probado.

## Conteo

La propuesta pasa de 623 a 647 decisiones definitivas de una cohorte fija de 2.346; quedan 1.699 pendientes. El piloto proyectado contiene 700 filas y 452 E1 de etapa 1; las 171 I de etapa 2 se mantienen. Estas cifras describen el candidato hasta que el PR obtenga revisión exacta limpia y se integre. La Fase 1 continúa abierta; no se afirma saturación.
