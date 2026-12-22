# Adjudicación conservadora de segunda lectura E-05 · 2026-12-22

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [PR #245](https://github.com/xiidigital/PartyRole-Spec/pull/245). Esta revisión finita procesa las 1.131 apariciones del registro fijado de #240, sin consultar índices ni textos nuevos y sin modificar protocolo, selección, `piloto.csv` o #244. La matriz original y sus localizadores permanecen intactos. Una aparición no equivale a una obra: las identidades exactas solo agrupan procedencias para deduplicar la cola, que sigue reteniendo cada fila.

## Resultado completo

| Estado derivado | Apariciones | Lectura operativa |
|---|---:|---|
| `E1_FINAL_TITULO` | 48 | 36 decisiones anteriores preservadas byte por byte y 12 nuevas exclusiones inequívocas por el objeto explícito del título. |
| `P_REEVALUADO_TITULO` | 931 | 405 AJENO y 526 D pasan al cotejo textual/segundo nivel; no son inclusiones. |
| `P_DUPLICADO_PILOTO_EXISTENTE` | 2 | W4405285128 y W4381888725 ya constan P/A. Se conserva ese estado y ambas procedencias. |
| `P_SIGUE_PENDIENTE` | 34 | Propuestas P históricas conservadas. |
| `D_PENDIENTE_TEXTO` | 116 | 83 AJENO con duda de título y 33 D que el título no resuelve. |

Las 501 filas `AJENO_TITULO` se revisaron todas: 12 E1, 405 P, 83 D y una coincidencia exacta P/A. Las 560 D se revisaron todas: 526 P, 33 D y una coincidencia exacta P/A. Las propuestas P reflejan que el título señala un objeto, relación, identidad, rol, participación, ontología o mecanismo transferible que necesita comprobación; no prueban que una obra cumpla el criterio formal ni que haya que obtener un documento por fila. Los 116 D no se excluyen por vaguedad o falta de acceso.

Las 12 nuevas E1 se sostienen por el objeto completo expresado en el título: tres modelos de artefactos físicos/urbanos (reactores, normativa urbana y vasijas); dos usos de “Party Game” en replicación biológica; una demografía del sector minorista; dos apariciones del mismo modelo conceptual de histéresis; dos apariciones del modelo de congruencia de roles de género y sesgo de recursos; y dos del modelo de carga de roles sociales de mujeres como riesgo cardíaco. En los dos últimos casos, la exclusión se basa en el fenómeno social/sanitario explícito sin mecanismo técnico de parties, facultad, asignación o participación; no en la palabra género. Las apariciones repetidas conservan proveedor, celda, página, ordinal e ID.

## Cruces, identidades y saldo documental

Los 501 AJENO contienen 67 grupos de identidad exacta (135 apariciones agrupadas, 68 excedentes) y 433 unidades de identidad. Hay un cruce exacto, W4405285128, con el piloto base P/A; ninguno con las 35 decisiones R4-P de #244 ni las 83 E1 R4/R5 de #245. Las 560 D contienen 50 grupos exactos (100 filas, 50 excedentes), equivalentes a 510 unidades: un cruce con W4381888725 P/A y cero con R4-P, E1 previas, E1 del lote AJENO o E1 R4/R5. No se equiparan títulos similares ni DOIs distintos. Para agrupación se usa ID exacto, DOI normalizado, o título+autor inicial+año completos si los DOI no entran en conflicto.

En toda la fuente hay 138 componentes con duplicación, 277 apariciones en esos componentes y 139 apariciones excedentes. Es una medida de identidad exacta, no un número de documentos a descargar ni una reducción de las 1.131 filas. La matriz original sigue marcando 1.012 registros D y 223 ordinales décimos, con 104 compartidos; se conserva cada clave y localizador. Los estados nuevos no cambian las propuestas originales. No se declara completa la fase 1: aún falta resolver los 116 D con evidencia de nivel suficiente, cotejar los P en la siguiente etapa y demostrar una ronda completa sin nuevas obras elegibles.

## Conciliación bibliográfica previamente archivada

Se conserva el cotejo anterior sin volver a consultar referencias: #207 contiene 15 menciones/14 destinos en un corte delimitado; #241 contiene 38 pares/12 destinos y una arista para cada uno de los 16 orígenes antes sin traza. Ninguno representa bibliografías completas. El paquete saliente previo conserva además 13 pares dirigidos adicionales, discrepancias y adendas de #210/#211. Ese corte había fijado 12 referencias delimitadas: un registro recuperado, tres menciones anidadas en respuestas bibliográficas y ocho sin coincidencia literal en el corte consultado. Las cinco listas declaradas completas conservan 84 entradas visibles; las entradas no se interpretan como 84 obras elegibles. La página anunciada con 75 referencias está parcialmente visible y no se trata como lista completa. Los tres DOI que ese cotejo identificó como ausentes no se repiten. Este bloque de segunda lectura no añade destinos ni cambia esas clasificaciones.

## Recuento completo por celda

El CSV `recuento-por-celda.csv` tiene el detalle exacto de las 20 celdas con registros; cada fila conserva su procedencia en `adjudicacion-segunda-lectura.csv`. Las dos celdas vacías de la cobertura E-05 no reciben filas inventadas. `resultado-501.json` y `resultado-d.json` desglosan los lotes finitos AJENO y D.

## Reproducción y controles

Desde la raíz del repositorio:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/revaluar_ajeno.py
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/revaluar_d.py
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/verificar_lote_completo.py
(cd registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222 && sha256sum -c SHA256SUMS)
```

Las entradas se reconstruyen desde blobs Git fijados: el registro y `piloto.csv` en `972e4dc55ff833672e90890c32ce9b83bddc5788`, R4-P en `a08523be8bcb391db372c4a42a1079d923d974b9`, las 83 E1 y las 36 decisiones anteriores en `d1a169a27a49b57583e4c54ac70acd9ff99e1fdf`. El control integrado compara el conjunto exacto de claves, valida 501/560 filas, conserva las 36 E1 anteriores idénticas, verifica las 1.012/223/104 apariciones históricas, limita los estados al vocabulario registrado y rechaza omisiones, filas duplicadas, E1 sin motivo o promoción a I. Los dos verificadores de lote comprueban los cruces exactos e identidades. `SHA256SUMS` cubre la matriz, los resúmenes, verificadores y este README. Es una adjudicación de título/metadatos, no una ronda de textos ni prueba de saturación.
