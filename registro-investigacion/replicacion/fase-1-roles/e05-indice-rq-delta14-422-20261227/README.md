# E-05 · Delta de cobertura del índice RQ: 14 I posteriores a #400

Corte anterior: #400, `16e15ebe32d29ffc73962b633c9396a8af6d8035`, cuyo índice preserva cuatro conjuntos históricos (218 I distintas) y una adenda de 60, con unión exacta de 278. Corte actual: #422, `2811d84545f05453845c55cdc190e69bc28be9e5`. Los dos conjuntos de I se cotejaron contra los maestros y se añadieron exclusivamente las 14 claves de diferencia. El intervalo #401–#422 no contiene otra adenda global del índice RQ; los contrastes parciales F-0001 no se duplican.

## Cobertura

14 I nuevas respecto a #400: cinco identidades de cohorte fija y nueve externas, todas P etapa 1 / I parcial etapa 2, ya integradas en #402, #406, #411, #412, #418 y #419. Cada fila del catálogo y del piloto coincide con su adenda de origen. Las cinco fuentes complementarias SRC-0398–0401 y SRC-0412 no son I de E-05 y quedan fuera de este índice. El universo fijo mantiene 797/2.346 definitivas y 1.549 pendientes en #422; esta adenda es exclusivamente documental (delta científico 0).

| RQ | Asignaciones explícitas en las 14 nuevas I |
|---|---:|
| RQ-01 | 1 |
| RQ-02 | 0 |
| RQ-03 | 14 |
| RQ-04 | 11 |
| RQ-05 | 7 |
| RQ-06 | 12 |
| RQ-07 | 0 |
| RQ-08 | 0 |
| RQ-09 | 0 |

Las cifras son incidencias de RQ declaradas en evidencia exacta y catálogo, no categorías disjuntas ni un reparto de las 292 I. No se imputan asignaciones individuales a las 218 históricas; la adenda de 60 conserva sus propias condiciones (incluidos enlaces preexistentes). La suma de cobertura por conjuntos es 218+60+14=292. Cero en una RQ significa ausencia de asignación explícita en este delta, no ausencia de conocimiento, pertinencia o respuesta. RQ-01 denota mapeo de propuestas, no identidad persistente. Se mantienen límites de linaje, versiones, alcance y comparadores; no inferir independencia conceptual, mandato/autoridad jurídica, ejercicio ni saturación.

## Evidencia y reproducción

`delta-14.csv` vincula cada W a su SRC, PR y merge, ordinales de maestro (cabecera=1), RQ explícitas y no imputadas, ancla del ledger o evidencia JSON, adendas de origen, localizador adjudicado, huella original declarada y límite de linaje. No se releen los textos privados ni se trasladan dictámenes a otra edición.

`manifest.json` congela 26 insumos de Git en sus respectivos commits. Ejecutar offline `python3 verificar.py` desde un checkout que contenga los commits citados, o `python3 verificar.py --materialized RUTA` con subárboles por commit. Verifica hashes, conjuntos, filas exactas, cinco complementarias fuera E05, RQ declaradas y conteos; `--generate` reconstruye sólo la tabla nueva, no modifica los maestros. No contiene PDFs o copias de los insumos.
