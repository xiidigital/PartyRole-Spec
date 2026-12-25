# E-05 · Cuatro recibos propios de citas entrantes de nuevas inclusiones

Corte bibliográfico 12 de diciembre de 2026. Base integrada [#294](https://github.com/xiidigital/PartyRole-Spec/pull/294), `e2488f231684bb8bbc4ce7ab6462a7df6027b635`. [#131](https://github.com/xiidigital/PartyRole-Spec/issues/131#issuecomment-8055511420) y [#76](https://github.com/xiidigital/PartyRole-Spec/issues/76#issuecomment-8055512242).

Solicité exclusivamente cuatro consultas de metadatos por W y cuatro consultas propias `cites:W,to_publication_date:2026-12-12`, sin credenciales, con `select=id,doi,title,publication_year,authorships` y hasta 100 resultados por página. Las ocho solicitudes retornaron HTTP 200. Cada recibo sanitizado registra URL exacta, corte, fecha, total declarado, filas y ausencia de cursor siguiente. No se recuperaron resúmenes ni textos; las respuestas de índice no son pruebas de elegibilidad ni sustituyen la edición de una fuente.

| Fuente | W | Citas globales del metadato | Pares entrantes al corte | Referencias salientes de índice |
|---|---|---:|---:|---:|
| SRC-0231 | W4410141626 | 23 | 23 | 99 |
| SRC-0232 | W2338556835 | 37 | 32 | 9 |
| SRC-0233 | W4231674420 | 0 | 0 | 0 |
| SRC-0234 | W4380486257 | 0 | 0 | 188 |
| **Total** | 4 | No sumar para cobertura | **55** | **296** |

Cada una de las cuatro series es terminal al corte: los dos ceros son respuestas explícitas, no ausencia de consulta. Se obtuvieron 55 pares dirigidos únicos y 55 W citantes distintas; las 296 referencias salientes de índice son pares distintos, no referencias impresas cotejadas ni nuevas obras elegibles. Los valores globales del metadato no sustituyen el filtro temporal propio. El corte anterior de 121 W propios entre 122 inclusiones pasa a 125 W entre 126; permanece la limitación previa de la identidad no terminal. Las cuatro nuevas W y DOI propios se identificaron explícitamente. Esto no acredita una ronda sin nuevas obras elegibles.

[Cruce de 55 citantes](cruce-55.csv) contra el inventario de 1.969, el registro congelado de 1.791 claves, el piloto de 581 filas y las 221 fuentes vigentes. Se identifican coincidencias por W y DOI exactos, no por título. Ninguna de estas 55 W coincide directamente con esas anclas; esta comprobación acotada no excluye variantes, alias, registros de otras rondas o equivalencias de edición. Las 55 permanecen como frontera por examinar; no se suman al universo histórico de 2.346 ni se les atribuye una nueva decisión. Las referencias impresas selectivas y la remisión NCI C41108 se concilian separadamente, sin inferir cobertura bibliográfica desde OpenAlex.

El piloto y las fuentes permanecen intactos: 564 decisiones históricas, 1.782 pendientes, 126 inclusiones globales. El registro permite reproducir los recibos y su cruce, no declarar cerrada la Fase 1.

Ejecutar `python registro-investigacion/replicacion/fase-1-roles/citas-propias-4i-20261224/verificar.py --raiz .` desde cualquier copia que conserve las anclas identificadas en el verificador.
