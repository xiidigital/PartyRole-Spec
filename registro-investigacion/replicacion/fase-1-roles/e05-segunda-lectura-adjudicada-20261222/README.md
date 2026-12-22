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

## Cola única con evidencia local exacta

La conciliación `cola-identidades-exactas.csv` agrupa las 1.083 apariciones supervivientes en 965 identidades exactas y retiene en cada fila las claves, proveedor, celda, página y ordinal de todas sus apariciones. `evidencias-identidad-exacta.csv` conserva 3.573 filas localizadas en CSV ya versionados de `registro-investigacion/` y `02-bibliografia/`, con archivo, fila, método (ID, DOI normalizado o título+autor+año sin DOI conflictivo), estado y campos de localizador cuando existen. Los enlaces por alias se siguen solo mediante registros que comparten una clave exacta; así, una aparición Crossref identificada por DOI se concilia con ID OpenAlex y piloto cuando un metadato versionado preserva ambos. Las 965 identidades tienen al menos una correspondencia local; eso prueba que se cruzaron sus registros, no que cada fila de evidencia sea un resumen/texto ni que los documentos tengan pertinencia.

El saldo reconciliado por identidad es 872 grupos P para cotejo del mecanismo (961 apariciones), 87 grupos D por insuficiencia que conservan 116 apariciones, dos I ya existentes en el piloto, dos P/A ya existentes y dos E1 nuevas por evidencia textual exacta. W2121939662 y W1577370705 tienen I formal de segunda etapa; W4381888725 y W4405285128 conservan A. El estado E-05 de origen se conserva aparte: su matriz de 1.131 filas sigue en 48 E1; la capa aditiva añade W4405824083 y W4405883415 con motivos y procedencias individuales. No se elevan a inclusiones nuevas ni se convierten los dos estados de acceso en pedidos de documento. Los dos P/A permanecen bloqueados por los mismos impedimentos documentales ya registrados. Los 872 P no se promueven por vocabulario genérico; deben mostrar estructura y mecanismo técnico transferible.

El cruce por DOI exacto de las propuestas R5 conservadas confirma que W2016310468 (10.4018/jismd.2010040101; `cribado-r5.csv`, fila 72; `evaluacion-titular-integral-r5.csv`, fila 48) y W2154107215 (10.3233/ao-2008-0049; filas 51 y 74, respectivamente) quedan en D: sus decisiones editoriales conservadas son `AMBIGUA_A_RESUMEN_TEXTO` y los inventarios no registran resumen ni texto utilizable. No son dos solicitudes de documentos. W2121939662 cruza por ID exacto y mantiene su inclusión existente; no se crea otra alta. La conciliación no cambia el resultado E-05 original ni el registro de selección.

El cruce exacto con los 18 registros de resúmenes R5 no encuentra ninguna identidad de esta cola; por tanto, los cuatro resúmenes utilizables de ese paquete no se atribuyen a estos casos y los catorce no disponibles no generan tareas duplicadas. Las decisiones E1 reutilizan evidencia exacta: W4405883415 queda fuera por las concepciones/expectativas de rol de la UE y la falta de asignación técnica (SRC-0178, pp. 6–10 y 16–20; los autores dejan el ejercicio como trabajo futuro en p. 20); W4405824083 queda fuera porque el resumen versionado del examen de texto completo describe diseño, identidades/expectativas socioculturales y ausencia de relación formal Party–Role. Para este último no se conserva copia local del original, así que el motivo cita los campos de `fuentes-corte.csv` fila física 9 y `disposiciones-E08.json#/fuentes_s0268/10/e08/reason`; no ratifica E-08. Ninguno se excluye por la palabra «género» aislada. La conciliación bibliográfica guardada queda en `coincidencias-bibliograficas-exactas.csv`: en las 38 aristas de #241 hay cuatro pares que apuntan a W2121939662, ya I en el piloto; en las 37 filas del inventario de SRC-0012 hay tres referencias exactas (W1577370705, W2121939662 y W2768146385). Las cuatro aristas de #241 y dos de las tres referencias inventariadas convergen en W212; no son obras nuevas. W1577370705 ya es I, mientras W2768146385 sigue P: su referencia [43] (SRC-0012, p. 10) acredita una cita y conserva la nota de «roles temáticos», pero no resuelve el mecanismo del artículo ni autoriza E1/I. No hay coincidencias exactas en las 13 filas `referencias-dirigidas.csv` ni en los cuatro comparadores. Este corte documenta referencias aisladas; no completa bibliografías ni constituye una ronda de selección.

## Conciliación bibliográfica previamente archivada

Se conserva el cotejo anterior sin volver a consultar referencias: #207 contiene 15 menciones/14 destinos en un corte delimitado; #241 contiene 38 pares/12 destinos y una arista para cada uno de los 16 orígenes antes sin traza. Ninguno representa bibliografías completas. El paquete saliente previo conserva además 13 pares dirigidos adicionales, discrepancias y adendas de #210/#211. Ese corte había fijado 12 referencias delimitadas: un registro recuperado, tres menciones anidadas en respuestas bibliográficas y ocho sin coincidencia literal en el corte consultado. Las cinco listas declaradas completas conservan 84 entradas visibles; las entradas no se interpretan como 84 obras elegibles. La página anunciada con 75 referencias está parcialmente visible y no se trata como lista completa. Los tres DOI que ese cotejo identificó como ausentes no se repiten. Este bloque de segunda lectura no añade destinos ni cambia esas clasificaciones.

## Recuento completo por celda

El CSV `recuento-por-celda.csv` tiene el detalle exacto de las 20 celdas con registros; cada fila conserva su procedencia en `adjudicacion-segunda-lectura.csv`. Las dos celdas vacías de la cobertura E-05 no reciben filas inventadas. `resultado-501.json` y `resultado-d.json` desglosan los lotes finitos AJENO y D.

## Reproducción y controles

Desde la raíz del repositorio:

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/revaluar_ajeno.py
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/revaluar_d.py
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/conciliar_identidad_evidencia.py
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/verificar_lote_completo.py
(cd registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222 && sha256sum -c SHA256SUMS)
```

Las entradas de segunda lectura y `piloto.csv` se reconstruyen desde blobs en `972e4dc55ff833672e90890c32ce9b83bddc5788`; también se fija a ese commit el CSV de R4-P, que sí está disponible en el historial reproducible. Las 83 E1 y las 36 decisiones anteriores permanecen en sus revisiones declaradas. El control integrado compara claves y motivos exactos de las 12 nuevas E1, valida 501/560 filas, conserva las 36 anteriores idénticas, verifica las 1.012/223/104 apariciones históricas y rechaza omisiones, filas duplicadas, permutas E1/P o promoción a I. La conciliación de identidad comprueba las 1.083 apariciones, 965 grupos, dos exclusiones E1 por evidencia textual exacta, joins conservadores y negativos de DOI conflictivo. `SHA256SUMS` cubre la matriz, la cola, los localizadores, las coincidencias bibliográficas, los resúmenes, verificadores y este README. Es una adjudicación de título/metadatos y una cola de cotejo; no una ronda completa de textos ni prueba de saturación.
