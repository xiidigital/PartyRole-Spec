# Adjudicación conservadora de segunda lectura E-05 · 2026-12-22

**Seguimiento:** [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131) · [#245](https://github.com/xiidigital/PartyRole-Spec/pull/245). Este control aditivo usa solo los títulos, etiquetas, notas/localizadores y decisiones ya versionados. No amplía las 22 combinaciones E-05, no consulta índices ni textos y no modifica `piloto.csv`, #244, el protocolo ni las matrices históricas.

## Resultado de la adjudicación

El CSV histórico conserva 1.131 apariciones, no 1.131 obras: 1.012 filas marcadas D más 223 ordinales décimos, con 104 filas compartidas. La matriz original, las 20 celdas con datos y sus claves permanecen intactas; dos celdas sin casos no se inventan. El resultado derivado conserva una fila por `clave_fila` y añade disposición y fundamento.

| Disposición derivada | Filas | Tratamiento |
|---|---:|---|
| `E1_FINAL_TITULO` | 36 | Exclusión temática inequívoca por título, con motivo individual. Son 18 claves OpenAlex únicas reproducidas en las dos variantes históricas `modeling`/`modelling`; se preservan sus 36 apariciones. |
| `D_SIGUE_PENDIENTE` | 560 | La propuesta sigue dudosa; para convertirla en decisión hace falta el nivel textual previsto por E-05 o evidencia ya admitida que despeje cada caso. |
| `AJENO_NO_RATIFICADO` | 501 | La etiqueta `AJENO_TITULO` no se ratifica automáticamente. Queda como saldo de cotejo de títulos/razones; no se declara que las 501 requieran texto completo. |
| `P_SIGUE_PENDIENTE` | 34 | Se conservan como P. Ninguna pasa a I. |

Las 36 E1 son títulos de mecanismos microbiológicos, biomédicos, fisiológicos, ecológicos, climáticos, hidrológicos, geomorfológicos o mecánicos cuyo «papel» recae expresamente en procesos/variables naturales. En cada fila se comprueba el título completo y se explica por qué el objeto no representa actor, party, identidad, asignación, facultad o participación. No se usa la disciplina por sí sola ni se excluyen mecanismos de software transferibles: los títulos de agentes, ontologías, algoritmos y sistemas técnicos no entran en esta lista. Tampoco se excluyen títulos por género o por falta de acceso.

Las restantes propuestas AJENO quedan sin ratificar cuando el título nombra partidos, relaciones, identidad, organización, sociedad, comunidades, profesión, política, ontología o mecanismos potencialmente transferibles; incluyen homónimos partidistas y usos sociales que no pueden resolverse por una palabra aislada. El corte no convierte DUDOSO en E1 ni P en I. Las filas y notas originales se pueden seguir en cada `referencia_comentario` conservada en `adjudicacion-segunda-lectura.csv`.

## Cruces e identidades

La prueba compara cada aparición contra `piloto.csv` del commit base, las 35 disposiciones R4-P de #244 y las 83 E1 de #245, con ID normalizado, DOI normalizado y título+autor inicial+año exactos. Hay tres filas con ID de piloto: W2121939662 ya es I, W4381888725 y W4405285128 conservan P/acceso pendiente. No coinciden con las 36 E1 finales. No hay coincidencia exacta con las 35 R4-P ni con las 83 E1 de #245. No se transforma ninguna colisión en decisión por semejanza.

Las apariciones internas se vinculan en componentes de identidad exacta (ID, DOI o título+autor+año completo) solo para señalar duplicación de procedencia: 141 componentes abarcan 285 filas (144 apariciones excedentes). Se conservan las 1.131 filas; no se presenta ese cálculo como obras únicas ni se suman las distintas claves como denominadores independientes. La duplicación conocida de ambas variantes históricas explica 18 de esos componentes; las otras repeticiones siguen con su proveedor/localizador original.

## Bibliografías archivadas de las 30 I

Sin repetir los cotejos ni hacer consultas nuevas, reutilicé el corte de salientes archivado: #207 mantiene 15 menciones/14 destinos en secciones delimitadas; #241 mantiene 38 pares/12 destinos y una traza para los 16 orígenes que antes no tenían arista. Ningún dato declara bibliografías completas. El paquete de salientes de 30 I conserva además 13 pares dirigidos adicionales, las discrepancias identificadas y las adendas de fichas #210/#211. No hay un match exacto por ID o DOI entre sus destinos registrados y las 36 filas E1 adjudicadas aquí; por tanto, esas aristas no originan nuevas decisiones ni candidatos.

La conciliación archivada de #210/#211 ya había fijado 12 referencias delimitadas: una con registro recuperado, tres menciones solo anidadas en respuestas bibliográficas y ocho sin coincidencia literal en el corte entonces cotejado. Se respetan esos estados y los tres DOI que esa conciliación ya identificó como ausentes no se vuelven a consultar ni se recirculan. Las cinco bibliografías enumeradas como completas en las adendas conservan 84 entradas visibles en total; son entradas, no 84 obras elegibles, y la página parcialmente visible anunciada con 75 referencias no se declara completa. El siguiente cotejo independiente debe comenzar por referencias con ID/DOI exacto ya presente en esos archivos, guardar el localizador de edición/página y distinguir la referencia puntual de la cobertura integral de una lista. Para las entradas de #210/#211 sin coincidencia literal previa, el artefacto solo conserva claves de título, así que requieren edición/localizador exactos antes de un cotejo por identidad; no las presento como candidatas elegibles.

## Reproducción

```sh
python3 -B registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/generar_y_verificar.py
sha256sum registro-investigacion/replicacion/fase-1-roles/e05-segunda-lectura-adjudicada-20261222/{decisiones-e1-titulo.csv,adjudicacion-segunda-lectura.csv,recuento-por-celda.csv,resultado.json}
```

El verificador reconstruye insumos desde blobs fijados: segunda lectura y piloto en `972e4dc55ff833672e90890c32ce9b83bddc5788`, R4-P en `a08523be8bcb391db372c4a42a1079d923d974b9` y E1 R4/R5 en `026decc497e68957a71c7f2d77ff2ea326647be0`. Controla cardinalidad y claves, título/ID/razón exactos de cada E1, etiquetas no promocionadas, conservación del cruce D/décimos, saldos por celda y no coincidencia exacta de las E1 nuevas. Los negativos alteran ID, título y razón, omiten fila e intentan promocionar P; la ejecución falla ante inconsistencia. Es una prueba offline; no acredita saturación, una ronda completa ni cierre de fase 1.
