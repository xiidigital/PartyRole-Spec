# 56 gestiones de acceso del saldo — corte 2026-12-26

Este expediente registra 56 gestiones administrativas de ruta que ya fueron cotejadas en 24 comentarios públicos de #131. La ruta documentada no entregó un texto completo verificable, o su resultado fue una restricción o falla concreta. Cada fila conserva su identidad histórica, ubicación física en los dos inventarios fuente, W y DOI disponibles, tipo y motivo del límite, y el comentario que documenta el cotejo.

## Alcance y resultado

- La lista de entrada tenía 57 identidades. Se excluyó SRC-S-0801 porque su registro histórico corresponde a una obra de 1978 y la ruta citada es una edición electrónica de 2012; no hay equivalencia de manifestación acreditada.
- El delta contiene 22 filas NO_ASIGNABLE y 34 OTRAS. Las 56 conservan estado científico P y decision_definitiva_main=NO.
- Las tres claves SRC-S con puente DOI→W —SRC-S-0712, SRC-S-0062 y SRC-S-0861— conservan SRC como identidad. El W se anota como correspondencia PRIMARY_EXACT del response-ledger, no como identidad W directa.
- W2019818855, W4285818266 y SRC-S-0861 se registran como “sin respuesta primaria legible”; no se les atribuye un error HTTP ni una ruta universalmente agotada.
- Para SRC-S-1004 el registro dice “intento único de custodia del postprint” (HTTP 403); no afirma que sea el único postprint existente.
- Para SRC-S-1005 se concluye únicamente el manejo de esa ruta en este corte. El contraste científico, la selección y cualquier posible E1 siguen abiertos.
- Ninguna fila demuestra que una obra no se pueda obtener por otra vía. Una gestión puede reabrirse si aparece evidencia nueva, exacta y legítima; no se repite una ruta ya documentada sin esa evidencia.

Las 56 filas no son exclusiones científicas ni resultados de cribado. No hay nuevas decisiones E1, E2, I o D. cierres-administrativos-322.csv se conserva sin cambios; el nuevo ledger es aditivo. Otras ocho propuestas más débiles quedan fuera de este delta: SRC-S-0158, SRC-S-0950, SRC-S-0706, SRC-S-0771, SRC-S-0794, SRC-S-0767, SRC-S-0793 y SRC-S-0988. No se cierran asuntos científicos ni se infiere inexistencia de material.

## Balance separado

Sobre la base integrada c981448348e3d256c01a824023b4f692d6b456c8, el saldo de selección permanece en 675/2.346 decisiones definitivas y 1.671 pendientes; el piloto permanece en 727 filas, con 295 fuentes. El corte de recibos permanece en 178/197. Este expediente no altera esos conteos.

El saldo administrativo de trabajo pasa de 322 a 378 gestiones documentadas. El desglose de categorías pendientes, contando las 56 gestiones como administrativas sin cambiar sus estados científicos, queda:

| Categoría | Antes | Después |
| --- | ---: | ---: |
| ADMIN | 322 | 378 |
| NO_ASIGNABLE | 307 | 285 |
| OTRAS | 152 | 118 |
| MATRIZ | 828 | 828 |
| ASIGNABLE_SIN_MATRIZ | 50 | 50 |
| A | 12 | 12 |
| **Total pendiente de selección** | **1.671** | **1.671** |

El balance posterior es una conciliación administrativa del saldo, no una decisión sobre pertinencia. Las 56 filas mantienen P.

## Archivos

- candidatos.csv: entradas exactas de 56 identidades y sus comentarios fuente.
- gestiones.csv: salida reconstruida con posición física en saldo/inventario, metadatos, correspondencias y estado.
- comentarios.csv: 24 comentarios, fechas, longitud de cuerpo reportada por GitHub como unidades UTF-16 y listas de identidad cotejadas. Sus cuerpos no se copian.
- resumen.json y fuentes-locales.sha256.json: cifras y huellas de las entradas locales fijadas.
- verificar.py: constructor y verificador offline.
- SHA256SUMS: huellas de los artefactos del expediente.

## Reproducción

Desde la raíz del repositorio, ejecutar:

    PYTHONDONTWRITEBYTECODE=1 python3 -B registro-investigacion/replicacion/fase-1-roles/cierres-gestiones-acceso-56-20261226/verificar.py --write
    PYTHONDONTWRITEBYTECODE=1 python3 -B registro-investigacion/replicacion/fase-1-roles/cierres-gestiones-acceso-56-20261226/verificar.py

El constructor usa solo los CSV ya versionados; no consulta la red, no descarga documentos y no toca piloto.csv, fuentes.csv ni el ledger histórico de 322. Comprueba sus huellas, las 57 identidades fuente menos la exclusión de edición, las categorías, estados P, filas físicas donde empieza cada registro, puentes DOI→W, colisiones con decisiones/fuentes/cierres anteriores y los 24 comentarios. Las posiciones físicas conservan los saltos de línea dentro de registros CSV; por ejemplo, SRC-S-0673 apunta a la línea 1606 después del registro multilínea SRC-S-0671.

El verificador ejecuta negativos offline para pérdida, duplicación, sustitución SRC→W, categoría equivocada y reinserción de la edición no equivalente. Para proteger el corte, las huellas del piloto y de las seis entradas fuente se fijan en el script y se comparan antes de emitir la salida.

Seguimiento de la evidencia: [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131); los 24 localizadores individuales están en comentarios.csv. La fase 1 permanece abierta.
